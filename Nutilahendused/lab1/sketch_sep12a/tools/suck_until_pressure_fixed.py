r"""MG400 + AtomS3R: automatically stop suction at a measured pressure.

Works with the original sketch_sep12a pressure-text firmware at 115200 baud.
Not a 100 Hz logger or a hardware fail-safe. No robot motion commands.

Run (from RoboticsLesson root, after copying this into sketch_sep12a/tools):
    python .\Nutilahendused\lab1\sketch_sep12a\tools\suck_until_pressure_fixed.py --port COM5 --ip 192.168.1.6 --target -20

Only test with an EMPTY suction cup over a supported work surface. Turning
suction off can release anything held by the cup. Keep the E-stop accessible.
"""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
from pathlib import Path
import re
import socket
import sys
import time

try:
    import serial
except ImportError:
    raise SystemExit("Missing pyserial: run python -m pip install pyserial")

GAUGE_RE = re.compile(r"\bP_gauge\s*=\s*(-?\d+(?:\.\d+)?)\s*kPa")
ABS_RE = re.compile(r"\bP_abs\s*=\s*(-?\d+(?:\.\d+)?)\s*kPa")
VOLTAGE_RE = re.compile(r"\bVoltage\s*=\s*(\d+)\s*mV")


def open_atom(port_name: str, baud: int) -> serial.Serial:
    """Match the working log_serial_fixed.py: DTR/RTS set BEFORE open()."""
    connection = serial.Serial()
    connection.port = port_name
    connection.baudrate = baud
    connection.timeout = 0.4
    connection.write_timeout = 1
    connection.dsrdtr = False
    connection.rtscts = False
    connection.dtr = False
    connection.rts = False
    connection.open()
    return connection


def read_pressure(raw_line: bytes):
    line = raw_line.decode("utf-8", errors="replace").strip()
    m_gauge = GAUGE_RE.search(line)
    m_abs = ABS_RE.search(line)
    if not (m_gauge and m_abs):
        return None
    gauge = float(m_gauge.group(1))
    absolute = float(m_abs.group(1))
    voltage_match = VOLTAGE_RE.search(line)
    voltage = int(voltage_match.group(1)) if voltage_match else None
    if not (-250 <= gauge <= 250 and 0 <= absolute <= 700):
        raise ValueError(f"Sensor value outside plausible range: {line}")
    return gauge, absolute, voltage


def send_dashboard(ip: str, command: str) -> str:
    """Acknowledge success before treating a pump command as completed."""
    with socket.create_connection((ip, 29999), timeout=3.0) as sock:
        sock.settimeout(3.0)
        sock.sendall((command + "\n").encode("ascii"))
        reply = sock.recv(2048).decode("utf-8", errors="replace").strip()
    if not reply.startswith("0,"):
        raise RuntimeError(f"MG400 rejected {command}: {reply!r}")
    return reply


def pump(ip: str, mode: str, suction_do: int, blow_do: int) -> None:
    """Do not energize blow while using suction; OFF de-energizes both."""
    if mode == "suck":
        commands = [(blow_do, 0), (suction_do, 1)]
    elif mode == "off":
        commands = [(suction_do, 0), (blow_do, 0)]
    else:
        raise ValueError(f"Unsupported pump mode: {mode}")
    for channel, state in commands:
        command = f"DOExecute({channel},{state})"
        send_dashboard(ip, command)
        print(f"  MG400: {command} OK")


def parse_args():
    parser = argparse.ArgumentParser(description="Stop MG400 suction when AtomS3R reaches a gauge-pressure target")
    parser.add_argument("--port", default="COM5", help="AtomS3R COM port")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--ip", default="192.168.1.6", help="Actual MG400 LAN1 IP")
    parser.add_argument("--target", type=float, default=-20.0, help="Suction cut-off P_gauge in kPa (negative)")
    parser.add_argument("--timeout", type=float, default=20.0, help="Maximum seconds pump may run")
    parser.add_argument("--stale", type=float, default=3.0, help="Maximum seconds without a fresh pressure line (old firmware sends ~0.7 s)")
    parser.add_argument("--suck-do", type=int, default=2)
    parser.add_argument("--blow-do", type=int, default=1)
    parser.add_argument("--output", type=Path, default=None, help="Optional CSV path")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (-120.0 <= args.target <= -1.0):
        print("For suction, use a negative target between -120 and -1 kPa.", file=sys.stderr)
        return 2
    if args.timeout <= 0 or args.stale < 1.5 or args.suck_do == args.blow_do:
        print("Invalid timeout/stale/DO configuration.", file=sys.stderr)
        return 2

    default_output = Path(__file__).resolve().parents[1] / "logs" / f"auto-suction-{datetime.now():%Y%m%d-%H%M%S}.csv"
    output_path = args.output or default_output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists():
        print(f"Output already exists; refusing to overwrite: {output_path}", file=sys.stderr)
        return 2

    print(f"AtomS3R: {args.port} at {args.baud} baud | MG400: {args.ip}:29999")
    print(f"Suction: DO{args.suck_do} | Blow: DO{args.blow_do} | Cut-off: {args.target:.1f} kPa")
    print("WARNING: REAL MG400 PUMP CONTROL. No robot motion is commanded.")
    print("WARNING: Use an EMPTY suction cup against a supported surface; do not hold a suspended object.")
    print("WARNING: A PC or network crash is NOT covered by the software shutdown logic.")
    print(f"CSV log: {output_path}")

    on_attempted = False
    start_time = time.monotonic()
    try:
        with open_atom(args.port, args.baud) as atom, output_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["timestamp_local", "elapsed_s", "p_gauge_kpa", "p_abs_kpa", "voltage_mv", "pump_state", "event"])

            def write_row(measurement=None, state="off", event=""):
                gauge, absolute, voltage = measurement if measurement else ("", "", "")
                writer.writerow([datetime.now().isoformat(timespec="milliseconds"), round(time.monotonic() - start_time, 3), gauge, absolute, voltage, state, event])
                csv_file.flush()

            # Start only after real pressure messages prove the firmware and sensor are alive.
            print("Waiting for three real pressure samples with the pump OFF...")
            valid = []
            until = time.monotonic() + 10.0
            while len(valid) < 3 and time.monotonic() < until:
                result = read_pressure(atom.readline())
                if result is None:
                    continue
                gauge, absolute, voltage = result
                print(f"  Baseline: P_gauge={gauge:+.1f} kPa, P_abs={absolute:.1f} kPa, V={voltage} mV")
                write_row(result, "off", "baseline")
                valid.append(result)
            if len(valid) != 3:
                raise RuntimeError("No stable pressure stream; pump NOT started.")
            if any(abs(p[0]) > 8 or not (80 <= p[1] <= 110) for p in valid):
                raise RuntimeError("Baseline not near atmospheric pressure; check the sensor and calibration. Pump NOT started.")

            confirmation = input("If cup is EMPTY and secured, type START to run suction test: ").strip()
            if confirmation != "START":
                print("Cancelled. Pump not started.")
                return 0

            # Flush any old messages accumulated while the user confirmed START.
            atom.reset_input_buffer()

            # Switch off blow first; then energize suction. The attempt flag makes
            # finally try switching OFF even if energizing a DO partly succeeds.
            on_attempted = True
            pump(args.ip, "suck", args.suck_do, args.blow_do)
            write_row(valid[-1], "suck", "pump_on")
            start_pump = time.monotonic()
            last_pressure = start_pump
            print("Suction ON. Waiting for target pressure...")
            while True:
                now = time.monotonic()
                if now - start_pump >= args.timeout:
                    raise TimeoutError(f"Pump run time exceeded {args.timeout:.1f}s without reaching target")
                if now - last_pressure > args.stale:
                    raise TimeoutError(f"Pressure stream missing for {args.stale:.1f}s. Switching pump OFF")
                result = read_pressure(atom.readline())
                if result is None:
                    continue
                last_pressure = time.monotonic()
                gauge = result[0]
                print(f"P_gauge={gauge:+.1f} kPa    target={args.target:+.1f} kPa")
                write_row(result, "suck", "measurement")
                if gauge <= args.target:
                    print(f"TARGET REACHED ({gauge:+.1f} kPa). Turning suction OFF now...")
                    pump(args.ip, "off", args.suck_do, args.blow_do)
                    on_attempted = False
                    write_row(result, "off", "target_reached_pump_off")
                    print("Test complete. Pump OFF (software command acknowledged).")
                    return 0
    except KeyboardInterrupt:
        print("\nInterrupted; attempting to switch pump OFF.", file=sys.stderr)
        return 130
    except (OSError, ValueError, TimeoutError, RuntimeError, serial.SerialException) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        return 1
    finally:
        if on_attempted:
            try:
                print("Attempting shutdown of BOTH pump outputs...")
                pump(args.ip, "off", args.suck_do, args.blow_do)
                print("Pump OFF command acknowledged.")
            except Exception as exc:
                print(f"WARNING: Failed to confirm pump OFF: {exc}. Use the robot's control interface to disable the pump.", file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())
