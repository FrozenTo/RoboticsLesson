#!/usr/bin/env python3
"""Lab 3 48-hour WireGuard tunnel ping logger (runs on Narva-VPN3 droplet).

Pings TARGET (default 10.66.66.2, the lab router/station WireGuard IP)
every INTERVAL seconds (default 10s) and appends to tunnel_48h.csv.
"""

import csv
import os
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

TARGET = os.environ.get("TUNNEL_TARGET", "10.66.66.2")
INTERVAL = float(os.environ.get("PING_INTERVAL_SEC", "10"))
OUT_CSV = Path(os.environ.get("TUNNEL_CSV", "/home/daniel/tunnel_logger/tunnel_48h.csv"))

RTT_RE = re.compile(r"time=([0-9.]+)\s*ms")


def ping_once(target: str) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["ping", "-c", "1", "-W", "2", target],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if proc.returncode == 0:
            m = RTT_RE.search(proc.stdout)
            return 1, (m.group(1) if m else "")
        return 0, ""
    except Exception:
        return 0, ""


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    need_header = not OUT_CSV.exists() or OUT_CSV.stat().st_size == 0
    with OUT_CSV.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if need_header:
            writer.writerow(["timestamp_utc", "target", "ok", "rtt_ms"])
            f.flush()

        while True:
            t0 = time.monotonic()
            ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            ok, rtt = ping_once(TARGET)
            writer.writerow([ts, TARGET, ok, rtt])
            f.flush()
            elapsed = time.monotonic() - t0
            sleep_for = max(0.5, INTERVAL - elapsed)
            time.sleep(sleep_for)


if __name__ == "__main__":
    main()
