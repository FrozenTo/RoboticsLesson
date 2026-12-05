#!/usr/bin/env python3
"""Offline unit tests for Lab 3 Python tools (no robot or live VPN required)."""

import http.server
import io
import socketserver
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import disconnect_watchdog
import measure_cameras
import summarize_tunnel


class TestSummarizeTunnel(unittest.TestCase):
    def test_uptime_and_outage_calculation(self):
        csv_text = (
            "timestamp_utc,target,ok,rtt_ms\n"
            "2026-12-05T09:00:00Z,10.66.66.2,1,28.0\n"
            "2026-12-05T09:00:10Z,10.66.66.2,0,\n"
            "2026-12-05T09:00:20Z,10.66.66.2,0,\n"
            "2026-12-05T09:00:30Z,10.66.66.2,1,32.0\n"
        )
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "tunnel.csv"
            p.write_text(csv_text, encoding="utf-8")
            buf = io.StringIO()
            with mock.patch("sys.argv", ["summarize_tunnel.py", str(p)]), redirect_stdout(buf):
                summarize_tunnel.main()
            out = buf.getvalue()
            self.assertIn("Uptime:         2/4 (50.00%)", out)
            self.assertIn("Outage count:   1", out)
            self.assertIn("Longest outage: 20 s", out)
            self.assertIn("min=28.0 avg=30.0 max=32.0", out)


class TestDisconnectWatchdog(unittest.TestCase):
    def test_trigger_stop_calls_robot_stop_endpoint(self):
        fake_resp = mock.Mock(ok=True, status_code=200)
        with mock.patch("disconnect_watchdog.requests.post", return_value=fake_resp) as m_post:
            ok, detail = disconnect_watchdog.trigger_stop("http://127.0.0.1:8765")
            self.assertTrue(ok)
            self.assertIn("200", detail)
            m_post.assert_called_once()
            self.assertIn("/api/robot/stop", m_post.call_args[0][0])

    def test_robot_is_busy_parses_state(self):
        fake_resp = mock.Mock()
        fake_resp.json.return_value = {"runtime": {"busy": True}}
        with mock.patch("disconnect_watchdog.requests.get", return_value=fake_resp):
            self.assertTrue(disconnect_watchdog.robot_is_busy("http://127.0.0.1:8765"))


class _MockMjpegHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.end_headers()
        frame = b"--frame\r\nContent-Type: image/jpeg\r\n\r\n\xff\xd8" + b"\x00" * 500 + b"\xff\xd9\r\n"
        for _ in range(5):
            try:
                self.wfile.write(frame)
                self.wfile.flush()
            except OSError:
                break

    def log_message(self, format, *args):
        pass


class TestMeasureCameras(unittest.TestCase):
    def test_counts_mjpeg_frames(self):
        httpd = socketserver.TCPServer(("127.0.0.1", 0), _MockMjpegHandler)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                measure_cameras.measure_stream(f"http://127.0.0.1:{port}/stream", duration=2.0)
            out = buf.getvalue()
            self.assertIn("Frames:    5", out)
            self.assertIn("kbps", out)
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
