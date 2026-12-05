#!/usr/bin/env python3
"""Summarize tunnel_48h.csv: uptime %, outage count, longest outage (seconds)."""

import csv
import sys
from datetime import datetime
from pathlib import Path


def parse_ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/daniel/tunnel_logger/tunnel_48h.csv")
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    if not rows:
        print("No rows yet.")
        return

    total = len(rows)
    up = sum(1 for r in rows if r["ok"] == "1")
    rtts = [float(r["rtt_ms"]) for r in rows if r["ok"] == "1" and r["rtt_ms"]]

    outages = []
    cur_start = None
    for i, r in enumerate(rows):
        is_up = r["ok"] == "1"
        ts = parse_ts(r["timestamp_utc"])
        if not is_up and cur_start is None:
            cur_start = ts
        elif is_up and cur_start is not None:
            outages.append((cur_start, ts, (ts - cur_start).total_seconds()))
            cur_start = None
    if cur_start is not None:
        end_ts = parse_ts(rows[-1]["timestamp_utc"])
        outages.append((cur_start, end_ts, max(10.0, (end_ts - cur_start).total_seconds())))

    span_h = (parse_ts(rows[-1]["timestamp_utc"]) - parse_ts(rows[0]["timestamp_utc"])).total_seconds() / 3600.0
    longest = max((o[2] for o in outages), default=0.0)

    print(f"File:           {path}")
    print(f"Samples:        {total} ({span_h:.2f} hours)")
    print(f"Uptime:         {up}/{total} ({100.0 * up / total:.2f}%)")
    if rtts:
        print(f"RTT (ms):       min={min(rtts):.1f} avg={sum(rtts)/len(rtts):.1f} max={max(rtts):.1f}")
    print(f"Outage count:   {len(outages)}")
    print(f"Longest outage: {longest:.0f} s")


if __name__ == "__main__":
    main()
