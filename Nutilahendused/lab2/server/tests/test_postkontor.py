"""Offline HTTP tests: isolated copy, temporary DB, no robot/network."""
import base64
import importlib.util
import io
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image

class PostkontorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        p = Path(self.temp.name) / "server.py"
        shutil.copyfile(Path(__file__).resolve().parents[1] / "server.py", p)
        env = patch.dict(os.environ, {"UI_USERNAME":"test", "UI_PASSWORD":"offline-test", "ATOM_API_KEY":"offline-test-key", "JOB_TTL_SECONDS":"120", "ATOM_OFFLINE_AFTER_SECONDS":"30", "ALLOWED_PRESETS":""})
        env.start()
        self.addCleanup(env.stop)
        spec = importlib.util.spec_from_file_location("postkontor_test", p)
        self.s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.s)
        self.c = self.s.app.test_client()
        self.ui = {"Authorization":"Basic " + base64.b64encode(b"test:offline-test").decode()}
        self.atom = {"X-Atom-Key":"offline-test-key"}

    def queue(self):
        r = self.c.post("/api/jobs", json={"job":"letter", "arg":"K"}, headers=self.ui)
        self.assertEqual(r.status_code, 201)
        return r.json["msg"]

    def poll(self, state="ready"):
        return self.c.post("/api/atom/poll", json={"device":"test", "robot":state}, headers=self.atom)

    def test_auth(self):
        self.assertEqual(self.c.get("/api/status").status_code, 401)
        self.assertEqual(self.c.post("/api/atom/poll", json={}).status_code, 401)

    def test_bad_jobs(self):
        for body in [{"job":"move_raw","arg":"1"}, {"job":"letter","arg":"AB"}, {"job":"preset","arg":"Full"}, ["letter"]]:
            self.assertEqual(self.c.post("/api/jobs", json=body, headers=self.ui).status_code, 400)

    def test_busy_and_result_retry(self):
        n = self.queue()
        body = {"msg":n,"result":"done"}
        self.assertEqual(self.c.post("/api/atom/result", json=body, headers=self.atom).status_code, 409)
        self.assertIsNone(self.poll("busy").json["msg"])
        self.assertEqual(self.poll().json["msg"], n)
        self.assertIsNone(self.poll().json["msg"])
        self.assertEqual(self.c.post("/api/atom/result", json=body, headers=self.atom).status_code, 200)
        self.assertTrue(self.c.post("/api/atom/result", json=body, headers=self.atom).json["duplicate"])
        self.assertEqual(self.c.post("/api/atom/result", json={"msg":n,"result":"refused"}, headers=self.atom).status_code, 409)

    def test_expiry(self):
        n = self.queue()
        with self.s.db_conn() as db:
            db.execute("UPDATE jobs SET expires_at=0 WHERE id=?", (n,))
        self.assertIsNone(self.poll().json["msg"])
        jobs = self.c.get("/api/status", headers=self.ui).json["jobs"]
        self.assertEqual(next(j for j in jobs if j["id"]==n)["status"], "expired")

    def test_image_conversion(self):
        buf = io.BytesIO()
        Image.new("RGB",(32,64),"red").save(buf,format="PNG")
        buf.seek(0)
        r = self.c.post("/api/jobs/image", data={"file":(buf,"test.png")}, headers=self.ui)
        self.assertEqual(r.status_code, 201)
        img = self.c.get("/api/atom/image/"+r.json["arg"], headers=self.atom)
        self.assertEqual(img.status_code, 200)
        with Image.open(io.BytesIO(img.data)) as decoded:
            self.assertEqual(decoded.size,(128,128))
            self.assertEqual(decoded.format,"JPEG")
            self.assertFalse(decoded.info.get("progressive", False))

if __name__ == "__main__":
    unittest.main()
