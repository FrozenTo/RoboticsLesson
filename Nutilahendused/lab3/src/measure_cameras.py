#!/usr/bin/env python3
"""Measure MJPEG camera stream FPS and bandwidth (kbps) over LAN or VPN."""

import argparse
import time
import requests


def measure_stream(url: str, duration: float, auth: tuple[str, str] | None = None) -> None:
    print(f"Measuring {url} for {duration:.0f} s...")
    t_start = time.monotonic()
    total_bytes = 0
    frames = 0
    buf = b""
    with requests.get(url, stream=True, auth=auth, timeout=(5, 15)) as r:
        r.raise_for_status()
        for chunk in r.iter_content(chunk_size=4096):
            if not chunk:
                continue
            total_bytes += len(chunk)
            buf += chunk
            # Count JPEG SOI markers (0xFFD8)
            while True:
                idx = buf.find(b"\xff\xd8")
                if idx == -1:
                    buf = buf[-1:]
                    break
                frames += 1
                buf = buf[idx + 2:]
            if time.monotonic() - t_start >= duration:
                break

    elapsed = max(0.001, time.monotonic() - t_start)
    fps = frames / elapsed
    kbps = (total_bytes * 8.0) / (elapsed * 1000.0)
    print(f"Elapsed:   {elapsed:.2f} s")
    print(f"Frames:    {frames} ({fps:.2f} FPS)")
    print(f"Data:      {total_bytes / 1024:.1f} KiB ({kbps:.1f} kbps / {kbps/1000:.2f} Mbps)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Measure MJPEG stream FPS & bandwidth")
    ap.add_argument("--url", default="http://10.66.66.2:8765/camera/usb/stream")
    ap.add_argument("--duration", type=float, default=15.0)
    ap.add_argument("--user", default="", help="Optional HTTP Basic Auth username")
    ap.add_argument("--password", default="", help="Optional HTTP Basic Auth password")
    args = ap.parse_args()
    auth = (args.user, args.password) if args.user else None
    measure_stream(args.url, args.duration, auth=auth)


if __name__ == "__main__":
    main()
