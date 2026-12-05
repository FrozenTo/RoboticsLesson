"""Lab Station (NK-009) serial bridge between AtomS3R (COM4) and MG400 robot.

Listens for `JOB=<id>,<job>,<arg>` lines from AtomS3R over USB Serial,
checks that the MG400 local server (`http://127.0.0.1:8765`) is online & enabled,
executes the allowed job, and replies `JOB_RESULT=<id>,done` or
`JOB_RESULT=<id>,refused,<reason>`.
"""

import argparse
import sys
import time
import requests
import serial


def check_robot_ready(station_url: str) -> tuple[bool, str]:
    try:
        r = requests.get(f"{station_url}/api/state", timeout=2.0)
        r.raise_for_status()
        s = r.json()
        if not s.get("online"):
            return False, "robot offline"
        if not s.get("enabled"):
            return False, "robot not enabled"
        if s.get("runtime", {}).get("busy"):
            return False, "robot busy"
        return True, "ready"
    except Exception as exc:
        return False, f"station unreachable ({exc})"


def run_job(station_url: str, job: str, arg: str, dry_run: bool) -> tuple[str, str]:
    if dry_run:
        print(f"[DRY-RUN] Executing job={job} arg={arg}")
        time.sleep(1.0)
        return "done", "dry-run ok"

    ready, reason = check_robot_ready(station_url)
    if not ready:
        return "refused", reason

    if job == "preset":
        try:
            r = requests.post(
                f"{station_url}/api/sequences/run",
                json={"name": arg},
                timeout=5.0,
            )
            if not r.ok:
                return "refused", f"sequence error: {r.text[:120]}"
            # Wait for sequence to finish (up to 60s)
            deadline = time.monotonic() + 60.0
            while time.monotonic() < deadline:
                time.sleep(0.5)
                st = requests.get(f"{station_url}/api/state", timeout=2.0).json()
                rt = st.get("runtime", {})
                if not rt.get("busy"):
                    if rt.get("error"):
                        return "refused", rt["error"][:120]
                    return "done", f"preset {arg} finished"
            return "refused", "preset timed out"
        except Exception as exc:
            return "refused", str(exc)[:120]

    if job == "letter":
        # Lab 1 letter-drawing script (MG400 python apps/atom_letter.py) is not
        # wired into this bridge yet — refuse honestly instead of faking "done".
        return "refused", "letter drawer not integrated in bridge yet (no robot motion)"

    return "refused", f"unknown job {job}"


def main() -> int:
    parser = argparse.ArgumentParser(description="AtomS3R <-> MG400 station bridge")
    parser.add_argument("--port", default="COM4", help="AtomS3R serial port")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--station-url", default="http://127.0.0.1:8765")
    parser.add_argument("--dry-run", action="store_true", help="Simulate robot execution")
    args = parser.parse_args()

    print(f"Opening {args.port} @ {args.baud} (station={args.station_url}, dry_run={args.dry_run})")
    with serial.Serial(args.port, args.baud, timeout=0.5) as ser:
        last_state_push = 0.0
        while True:
            now = time.monotonic()
            if now - last_state_push >= 5.0:
                last_state_push = now
                if args.dry_run:
                    state = "ready"
                else:
                    ok, reason = check_robot_ready(args.station_url)
                    state = "ready" if ok else reason.replace(" ", "_")[:24]
                ser.write(f"ROBOT_STATE={state}\n".encode("utf-8"))

            raw = ser.readline()
            if not raw:
                continue
            line = raw.decode("utf-8", errors="replace").strip()
            if not line:
                continue
            print(f"[ATOM] {line}")

            if line.startswith("JOB="):
                parts = line[4:].split(",", 2)
                if len(parts) == 3:
                    msg_id, job, arg = parts
                    print(f"[BRIDGE] Running job #{msg_id}: {job}({arg})")
                    result, why = run_job(args.station_url, job, arg, args.dry_run)
                    reply = f"JOB_RESULT={msg_id},{result},{why}\n"
                    ser.write(reply.encode("utf-8"))
                    ser.flush()
                    print(f"[BRIDGE] Sent -> {reply.strip()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
