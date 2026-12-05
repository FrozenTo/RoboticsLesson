#!/usr/bin/env python3
"""Lab 3 Mid-Move Disconnect Safety Watchdog (runs on NK-009 alongside MG400 Studio).

Monitors the remote WireGuard peer (default 10.66.66.3, phone) while checking
MG400 Studio (/api/state). If the remote peer becomes unreachable for longer
than --timeout-ms while the robot is busy/moving (or whenever --always-stop is set),
immediately sends POST /api/robot/stop and logs the reaction time.
"""

import argparse
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
import requests


def ping_peer(host: str, timeout_ms: int = 400) -> bool:
    is_win = platform.system().lower() == "windows"
    cmd = ["ping", "-n", "1", "-w", str(timeout_ms), host] if is_win else ["ping", "-c", "1", "-W", "1", host]
    try:
        r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=1.5)
        return r.returncode == 0
    except Exception:
        return False


def robot_is_busy(station_url: str) -> bool:
    try:
        s = requests.get(f"{station_url}/api/state", timeout=0.6).json()
        return bool(s.get("runtime", {}).get("busy"))
    except Exception:
        return False


def trigger_stop(station_url: str) -> tuple[bool, str]:
    for endpoint in ("/api/robot/stop", "/api/stop"):
        try:
            r = requests.post(f"{station_url}{endpoint}", json={}, timeout=1.5)
            if r.ok:
                return True, f"HTTP {r.status_code} ({endpoint})"
        except Exception as exc:
            last_err = str(exc)
    return False, locals().get("last_err", "stop failed")


def main() -> int:
    ap = argparse.ArgumentParser(description="MG400 VPN mid-move disconnect safety watchdog")
    ap.add_argument("--peer", default="10.66.66.3", help="Remote WireGuard client IP (phone)")
    ap.add_argument("--station-url", default="http://127.0.0.1:8765")
    ap.add_argument("--timeout-ms", type=int, default=1000, help="Disconnect threshold before STOP")
    ap.add_argument("--always-stop", action="store_true", help="Send STOP on disconnect even if robot reports idle")
    args = ap.parse_args()

    print(f"Watchdog active: peer={args.peer}, station={args.station_url}, timeout={args.timeout_ms} ms")
    peer_was_up = False
    down_since: float | None = None
    stopped_for_outage = False

    while True:
        t0 = time.monotonic()
        alive = ping_peer(args.peer, timeout_ms=350)
        now = time.monotonic()
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

        if alive:
            if not peer_was_up or down_since is not None:
                print(f"[{ts}] Peer {args.peer} ONLINE")
            peer_was_up = True
            down_since = None
            stopped_for_outage = False
        elif peer_was_up:
            if down_since is None:
                down_since = now
                print(f"[{ts}] Peer {args.peer} LOST — monitoring...")
            lost_ms = (now - down_since) * 1000.0
            if not stopped_for_outage and lost_ms >= args.timeout_ms:
                busy = robot_is_busy(args.station_url)
                if busy or args.always_stop:
                    ok, detail = trigger_stop(args.station_url)
                    react_ms = (time.monotonic() - down_since) * 1000.0
                    print(f"[{ts}] SAFETY STOP triggered (busy={busy}, reaction={react_ms:.0f} ms) -> ok={ok} {detail}")
                    stopped_for_outage = True

        time.sleep(max(0.05, 0.25 - (time.monotonic() - t0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
