#!/usr/bin/env python3
"""Measure 30 control round-trip latencies (LAN vs WireGuard VPN) and save CSV."""

import argparse
import csv
import statistics
import time
from datetime import datetime, timezone
from pathlib import Path
import requests


def main() -> None:
    ap = argparse.ArgumentParser(description="Measure 30 request latencies to MG400 Studio")
    ap.add_argument("--url", default="http://10.66.66.2:8765/api/state", help="Endpoint URL")
    ap.add_argument("--count", type=int, default=30)
    ap.add_argument("--interval", type=float, default=0.5)
    ap.add_argument("--label", default="vpn", help="lan or vpn")
    ap.add_argument("--output", default="latency_vpn.csv")
    ap.add_argument("--user", default="", help="Optional HTTP Basic Auth username")
    ap.add_argument("--password", default="", help="Optional HTTP Basic Auth password")
    args = ap.parse_args()
    auth = (args.user, args.password) if args.user else None

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    rtts = []
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["seq", "timestamp_utc", "label", "http_status", "rtt_ms"])
        for i in range(1, args.count + 1):
            ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
            t0 = time.perf_counter()
            try:
                r = requests.get(args.url, auth=auth, timeout=5.0)
                dt = (time.perf_counter() - t0) * 1000.0
                w.writerow([i, ts, args.label, r.status_code, f"{dt:.2f}"])
                if r.ok:
                    rtts.append(dt)
                print(f"#{i:02d} HTTP {r.status_code} {dt:.1f} ms")
            except Exception as exc:
                dt = (time.perf_counter() - t0) * 1000.0
                w.writerow([i, ts, args.label, f"ERR:{exc}", f"{dt:.2f}"])
                print(f"#{i:02d} ERROR {exc}")
            time.sleep(args.interval)

    if rtts:
        print(f"\nSummary ({args.label}, n={len(rtts)}/{args.count}): "
              f"min={min(rtts):.1f} ms | avg={statistics.mean(rtts):.1f} ms | max={max(rtts):.1f} ms")


if __name__ == "__main__":
    main()
