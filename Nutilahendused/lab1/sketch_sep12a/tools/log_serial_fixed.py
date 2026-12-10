"""Log AtomS3/AtomS3R pressure messages over USB serial.

Configure DTR/RTS *before* opening the serial port to avoid additional
control-signal toggles on an already-open ESP32-S3 USB CDC connection.
"""

import argparse
from datetime import datetime
from pathlib import Path
import sys
import time

import serial
from serial import SerialException


DEFAULT_PORT = "COM5"
DEFAULT_BAUD = 115200


def default_output_path() -> Path:
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    project_dir = Path(__file__).resolve().parents[1]
    # If this script is in sketch_sep12a/tools, logs is the sibling of tools.
    return project_dir / "logs" / f"pressure-{timestamp}.log"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Log AtomS3 pressure readings from the serial port."
    )
    parser.add_argument("--port", default=DEFAULT_PORT, help="Serial port, e.g. COM5.")
    parser.add_argument("--baud", type=int, default=DEFAULT_BAUD, help="Serial baud rate.")
    parser.add_argument(
        "--output",
        type=Path,
        default=default_output_path(),
        help="Output log path. By default, logs/pressure-YYYYMMDD-HHMMSS.log.",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=0,
        help="Seconds to log; 0 means until Ctrl+C.",
    )
    parser.add_argument("--append", action="store_true", help="Append to the output file.")
    return parser.parse_args()


def open_serial_without_late_signal_changes(port_name: str, baud: int) -> serial.Serial:
    """Set modem control line states before open rather than after open."""
    port = serial.Serial()  # Do not open yet.
    port.port = port_name
    port.baudrate = baud
    port.timeout = 1
    port.dsrdtr = False
    port.rtscts = False
    port.dtr = False
    port.rts = False
    port.open()
    return port


def main() -> int:
    args = parse_args()
    output_path = args.output.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if args.append else "w"
    print(f"Logging {args.port} at {args.baud} baud")
    print(f"Writing to {output_path}")
    print("Press Ctrl+C to stop.")
    lines = 0
    pressure_lines = 0
    try:
        with open_serial_without_late_signal_changes(args.port, args.baud) as port:
            # Start timing after the port has opened; the board might emit boot lines.
            started_at = time.monotonic()
            with output_path.open(mode, encoding="utf-8", newline="\n") as log_file:
                if mode == "w":
                    log_file.write("# timestamp\tserial_output\n")
                while args.duration <= 0 or time.monotonic() - started_at < args.duration:
                    raw_line = port.readline()
                    if not raw_line:
                        continue
                    line = raw_line.decode("utf-8", errors="replace").rstrip()
                    timestamp = datetime.now().isoformat(timespec="milliseconds")
                    print(f"{timestamp}\t{line}")
                    log_file.write(f"{timestamp}\t{line}\n")
                    log_file.flush()
                    lines += 1
                    if "P_gauge=" in line and "P_abs=" in line:
                        pressure_lines += 1
    except KeyboardInterrupt:
        print("\nStopped.")
    except (SerialException, OSError) as error:
        print(f"Serial connection failed on {args.port}: {error}", file=sys.stderr)
        print(
            "Close other COM-port users. If the board prints only boot lines and "
            "then disconnects, check firmware startup/USB stability next.",
            file=sys.stderr,
        )
        return 1
    print(f"Saved {lines} serial lines, including {pressure_lines} pressure readings.")
    if not pressure_lines:
        print(
            "No pressure readings seen. The device might be rebooting or the "
            "firmware may not be outputting pressure data.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
