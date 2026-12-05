import hmac
import os
import re
import sqlite3
import time
import uuid
from datetime import datetime, timezone
from functools import wraps
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from flask import (
    Flask,
    Response,
    jsonify,
    render_template_string,
    request,
    send_from_directory,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "postkontor.db"

DATA_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


load_dotenv(BASE_DIR / ".env")

UI_USERNAME = os.environ.get("UI_USERNAME", "team")
UI_PASSWORD = os.environ.get("UI_PASSWORD", "")
ATOM_API_KEY = os.environ.get("ATOM_API_KEY", "")
JOB_TTL_SECONDS = int(os.environ.get("JOB_TTL_SECONDS", "120"))
ATOM_OFFLINE_AFTER_SECONDS = int(os.environ.get("ATOM_OFFLINE_AFTER_SECONDS", "30"))
MAX_IMAGE_BYTES = int(os.environ.get("MAX_IMAGE_BYTES", str(512 * 1024)))
ALLOWED_PRESETS = [
    p.strip()
    for p in os.environ.get("ALLOWED_PRESETS", "").split(",")
    if p.strip()
]

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_IMAGE_BYTES + 64 * 1024


def utc_iso(ts: float | None = None) -> str:
    if ts is None:
        ts = time.time()
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def db_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with db_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                job TEXT NOT NULL,
                arg TEXT NOT NULL,
                status TEXT NOT NULL,
                why TEXT NOT NULL DEFAULT '',
                created_at REAL NOT NULL,
                expires_at REAL NOT NULL,
                dispatched_at REAL,
                completed_at REAL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS atom_status (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                device TEXT NOT NULL DEFAULT '',
                robot TEXT NOT NULL DEFAULT 'unknown',
                pressure REAL,
                last_seen REAL,
                poll_count INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        conn.execute("INSERT OR IGNORE INTO atom_status (id) VALUES (1)")


init_db()


def expire_old_jobs(conn: sqlite3.Connection, now: float) -> None:
    conn.execute(
        """
        UPDATE jobs
        SET status = 'expired',
            why = 'Message expired before Atom polled',
            completed_at = ?
        WHERE status = 'pending' AND expires_at <= ?
        """,
        (now, now),
    )


def require_ui_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not UI_PASSWORD:
            return Response("Server misconfigured: UI_PASSWORD not set", status=500)
        auth = request.authorization
        if (
            auth
            and hmac.compare_digest(auth.username or "", UI_USERNAME)
            and hmac.compare_digest(auth.password or "", UI_PASSWORD)
        ):
            return fn(*args, **kwargs)
        return Response(
            "Authentication required",
            status=401,
            headers={"WWW-Authenticate": 'Basic realm="MG400 Postkontor"'},
        )

    return wrapper


def require_atom_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not ATOM_API_KEY:
            return jsonify(ok=False, error="Server misconfigured: ATOM_API_KEY not set"), 500
        key = request.headers.get("X-Atom-Key", "").strip()
        if not key:
            auth = request.headers.get("Authorization", "")
            if auth.lower().startswith("bearer "):
                key = auth[7:].strip()
        if not key or not hmac.compare_digest(key, ATOM_API_KEY):
            return jsonify(ok=False, error="Invalid or missing Atom API key"), 401
        return fn(*args, **kwargs)

    return wrapper


def detect_image_ext(data: bytes) -> str | None:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith(b"BM"):
        return ".bmp"
    return None


def validate_job(job: str, arg: str) -> tuple[bool, str, str]:
    job = (job or "").strip().lower()
    arg = (arg or "").strip()

    if job == "letter":
        if not re.fullmatch(r"[A-Za-z]", arg):
            return False, "", "Job 'letter' requires exactly one A-Z letter"
        return True, arg.upper(), ""

    if job == "preset":
        if arg not in ALLOWED_PRESETS:
            return (
                False,
                "",
                f"Preset '{arg}' is not in allowlist: {', '.join(ALLOWED_PRESETS)}",
            )
        return True, arg, ""

    return (
        False,
        "",
        f"Job '{job}' is not allowed. Allowed jobs: letter, preset, image",
    )


def build_status_payload() -> dict:
    now = time.time()
    with db_conn() as conn:
        expire_old_jobs(conn, now)
        atom = dict(conn.execute("SELECT * FROM atom_status WHERE id = 1").fetchone())
        rows = [
            dict(r)
            for r in conn.execute(
                "SELECT * FROM jobs ORDER BY id DESC LIMIT 30"
            ).fetchall()
        ]

    last_seen = atom.get("last_seen")
    if last_seen is None:
        atom_online = False
        seconds_ago = None
        last_seen_iso = None
    else:
        seconds_ago = round(max(0.0, now - last_seen), 1)
        atom_online = seconds_ago <= ATOM_OFFLINE_AFTER_SECONDS
        last_seen_iso = utc_iso(last_seen)

    for r in rows:
        r["created_iso"] = utc_iso(r["created_at"])
        r["expires_iso"] = utc_iso(r["expires_at"])
        r["ttl_left"] = max(0, int(r["expires_at"] - now)) if r["status"] == "pending" else 0
        r["completed_iso"] = utc_iso(r["completed_at"]) if r["completed_at"] else None

    return {
        "server_time": utc_iso(now),
        "job_ttl_seconds": JOB_TTL_SECONDS,
        "atom_offline_after_seconds": ATOM_OFFLINE_AFTER_SECONDS,
        "allowed_presets": ALLOWED_PRESETS,
        "atom": {
            "online": atom_online,
            "device": atom.get("device") or "unknown",
            "robot": atom.get("robot") or "unknown",
            "pressure": atom.get("pressure"),
            "last_seen": last_seen_iso,
            "seconds_ago": seconds_ago,
            "poll_count": atom.get("poll_count", 0),
        },
        "jobs": rows,
    }


HTML_PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MG400 Postkontor (Lab 2)</title>
  <style>
    :root { --bg:#0f172a; --card:#1e293b; --text:#f1f5f9; --muted:#94a3b8; --ok:#22c55e; --warn:#f59e0b; --err:#ef4444; --accent:#38bdf8; }
    * { box-sizing: border-box; }
    body { margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--text); padding:16px; }
    .wrap { max-width:760px; margin:0 auto; display:grid; gap:16px; }
    .card { background:var(--card); border-radius:12px; padding:16px; border:1px solid #334155; }
    h1 { margin:0 0 4px; font-size:1.35rem; }
    h2 { margin:0 0 12px; font-size:1.05rem; color:var(--accent); }
    .muted { color:var(--muted); font-size:0.9rem; }
    .banner { padding:12px 14px; border-radius:10px; font-weight:600; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; }
    .banner.online { background:#052e16; border:1px solid var(--ok); color:#bbf7d0; }
    .banner.offline { background:#450a0a; border:1px solid var(--err); color:#fecaca; }
    form { display:grid; gap:10px; }
    .row { display:flex; gap:8px; flex-wrap:wrap; }
    input, select, button { font:inherit; padding:10px 12px; border-radius:8px; border:1px solid #475569; background:#0f172a; color:var(--text); }
    input, select { flex:1; min-width:140px; }
    button { background:var(--accent); color:#0f172a; font-weight:700; border:none; cursor:pointer; }
    button:hover { filter:brightness(1.08); }
    button.secondary { background:#334155; color:var(--text); }
    table { width:100%; border-collapse:collapse; font-size:0.88rem; }
    th, td { text-align:left; padding:8px 6px; border-bottom:1px solid #334155; vertical-align:top; }
    .pill { display:inline-block; padding:2px 8px; border-radius:999px; font-size:0.78rem; font-weight:700; text-transform:uppercase; }
    .s-pending { background:#422006; color:#fde047; }
    .s-dispatched { background:#0c4a6e; color:#7dd3fc; }
    .s-done { background:#052e16; color:#86efac; }
    .s-refused, .s-expired { background:#450a0a; color:#fca5a5; }
    #feedback { min-height:20px; font-size:0.9rem; }
  </style>
</head>
<body>
<div class="wrap">
  <div class="card">
    <h1>MG400 Postkontor</h1>
    <div class="muted">Lab 2 remote job queue &mdash; Atom polls this server over HTTPS. Messages expire after <span id="ttlVal"></span>s.</div>
    <div id="atomBanner" class="banner offline" style="margin-top:12px;">Checking Atom status...</div>
  </div>

  <div class="card">
    <h2>Leave a Message (Allowed Jobs)</h2>
    <form id="jobForm">
      <div class="row">
        <select id="jobType">
          <option value="letter">letter (A-Z)</option>
          <option value="preset">preset (allowlist)</option>
          <option value="image">image (PNG/JPG/BMP, max 512 KB)</option>
          <option value="custom_test">unlisted job (test rejection)</option>
        </select>
        <input id="jobArg" placeholder="Letter (e.g. K)" maxlength="32">
        <input id="jobFile" type="file" accept="image/png,image/jpeg,image/bmp" style="display:none;">
      </div>
      <div class="row">
        <button type="submit">Send Job</button>
      </div>
      <div id="feedback" class="muted"></div>
    </form>
  </div>

  <div class="card">
    <h2>Message Log</h2>
    <div style="overflow-x:auto;">
      <table>
        <thead>
          <tr><th>#</th><th>Job</th><th>Arg</th><th>Status</th><th>Detail / Result</th><th>Time (UTC)</th></tr>
        </thead>
        <tbody id="jobsBody"><tr><td colspan="6" class="muted">Loading...</td></tr></tbody>
      </table>
    </div>
  </div>
</div>

<script>
const jobType = document.getElementById('jobType');
const jobArg = document.getElementById('jobArg');
const jobFile = document.getElementById('jobFile');
const feedback = document.getElementById('feedback');
let allowedPresets = [];

function updateInputs() {
  const t = jobType.value;
  if (t === 'image') {
    jobArg.style.display = 'none';
    jobFile.style.display = 'block';
  } else {
    jobArg.style.display = 'block';
    jobFile.style.display = 'none';
    if (t === 'letter') jobArg.placeholder = 'Single letter A-Z (e.g. K)';
    else if (t === 'preset') jobArg.placeholder = 'Preset: ' + allowedPresets.join(', ');
    else jobArg.placeholder = 'e.g. move_xy 10 20 (will be refused)';
  }
}
jobType.addEventListener('change', updateInputs);

document.getElementById('jobForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  feedback.textContent = 'Sending...';
  try {
    let res;
    if (jobType.value === 'image') {
      const fd = new FormData();
      if (!jobFile.files.length) { feedback.textContent = 'Choose an image file first.'; return; }
      fd.append('file', jobFile.files[0]);
      res = await fetch('/api/jobs/image', { method: 'POST', body: fd });
    } else {
      const job = jobType.value === 'custom_test' ? 'move_raw' : jobType.value;
      res = await fetch('/api/jobs', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ job, arg: jobArg.value })
      });
    }
    const data = await res.json();
    if (res.ok) {
      feedback.textContent = `Queued message #${data.msg} (${data.job}: ${data.arg})`;
      jobArg.value = '';
      jobFile.value = '';
    } else {
      feedback.textContent = `Rejected: ${data.error || res.status}`;
    }
    refresh();
  } catch (err) {
    feedback.textContent = 'Network error: ' + err;
  }
});

async function refresh() {
  try {
    const res = await fetch('/api/status', { cache: 'no-store' });
    if (!res.ok) return;
    const d = await res.json();
    allowedPresets = d.allowed_presets || [];
    document.getElementById('ttlVal').textContent = d.job_ttl_seconds;
    const banner = document.getElementById('atomBanner');
    const a = d.atom;
    if (a.online) {
      banner.className = 'banner online';
      const pTxt = a.pressure !== null && a.pressure !== undefined ? ` | p=${a.pressure}` : '';
      banner.innerHTML = `<span>ATOM ONLINE (${a.device}, robot: ${a.robot}${pTxt})</span><span>Last poll: ${a.seconds_ago}s ago</span>`;
    } else {
      banner.className = 'banner offline';
      const last = a.last_seen ? `Last seen ${a.seconds_ago}s ago (${a.last_seen})` : 'Atom has never checked in';
      banner.innerHTML = `<span>ATOM SILENT / OFFLINE (&gt;${d.atom_offline_after_seconds}s)</span><span>${last}</span>`;
    }
    const tbody = document.getElementById('jobsBody');
    if (!d.jobs.length) {
      tbody.innerHTML = '<tr><td colspan="6" class="muted">No messages yet.</td></tr>';
    } else {
      tbody.innerHTML = d.jobs.map(j => {
        const extra = j.status === 'pending' ? `TTL ${j.ttl_left}s` : (j.why || '');
        return `<tr>
          <td>#${j.id}</td>
          <td>${j.job}</td>
          <td>${j.arg}</td>
          <td><span class="pill s-${j.status}">${j.status}</span></td>
          <td>${extra}</td>
          <td class="muted">${j.created_iso.slice(11,19)}</td>
        </tr>`;
      }).join('');
    }
  } catch (e) {}
}

updateInputs();
refresh();
setInterval(refresh, 2000);
</script>
</body>
</html>
"""


@app.get("/")
@require_ui_auth
def index():
    return render_template_string(HTML_PAGE)


@app.get("/api/status")
@require_ui_auth
def api_status():
    return jsonify(build_status_payload())


@app.post("/api/jobs")
@require_ui_auth
def create_job():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(ok=False, error="Expected JSON object"), 400
    job = str(data.get("job", "")).strip()
    arg = str(data.get("arg", "")).strip()
    now = time.time()

    ok, clean_arg, err = validate_job(job, arg)
    if not ok:
        with db_conn() as conn:
            cur = conn.execute(
                """
                INSERT INTO jobs (job, arg, status, why, created_at, expires_at, completed_at)
                VALUES (?, ?, 'refused', ?, ?, ?, ?)
                """,
                (job[:32] or "(empty)", arg[:64], err, now, now, now),
            )
            msg_id = cur.lastrowid
        return jsonify(ok=False, msg=msg_id, error=err), 400

    expires_at = now + JOB_TTL_SECONDS
    with db_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO jobs (job, arg, status, created_at, expires_at)
            VALUES (?, ?, 'pending', ?, ?)
            """,
            (job.lower(), clean_arg, now, expires_at),
        )
        msg_id = cur.lastrowid

    return jsonify(
        ok=True,
        msg=msg_id,
        job=job.lower(),
        arg=clean_arg,
        left=utc_iso(now),
        expires_at=utc_iso(expires_at),
    ), 201


@app.post("/api/jobs/image")
@require_ui_auth
def create_image_job():
    now = time.time()
    f = request.files.get("file")
    if not f:
        return jsonify(ok=False, error="Missing 'file' upload"), 400
    raw = f.read(MAX_IMAGE_BYTES + 1)
    if len(raw) > MAX_IMAGE_BYTES:
        err = f"Image exceeds maximum size ({MAX_IMAGE_BYTES} bytes)"
        with db_conn() as conn:
            conn.execute(
                """
                INSERT INTO jobs (job, arg, status, why, created_at, expires_at, completed_at)
                VALUES ('image', '(too large)', 'refused', ?, ?, ?, ?)
                """,
                (err, now, now, now),
            )
        return jsonify(ok=False, error=err), 413

    ext = detect_image_ext(raw)
    if not ext:
        err = "Uploaded file is not a valid PNG, JPEG, or BMP image"
        with db_conn() as conn:
            conn.execute(
                """
                INSERT INTO jobs (job, arg, status, why, created_at, expires_at, completed_at)
                VALUES ('image', '(invalid)', 'refused', ?, ?, ?, ?)
                """,
                (err, now, now, now),
            )
        return jsonify(ok=False, error=err), 400

    try:
        img = Image.open(BytesIO(raw))
        img = ImageOps.exif_transpose(img).convert("RGB")
        img.thumbnail((128, 128), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (128, 128), (0, 0, 0))
        x = (128 - img.width) // 2
        y = (128 - img.height) // 2
        canvas.paste(img, (x, y))
        out_buf = BytesIO()
        canvas.save(out_buf, format="JPEG", quality=85, progressive=False, optimize=False)
        out_bytes = out_buf.getvalue()
    except Exception:
        err = "Could not decode image file"
        with db_conn() as conn:
            conn.execute(
                """
                INSERT INTO jobs (job, arg, status, why, created_at, expires_at, completed_at)
                VALUES ('image', '(corrupt)', 'refused', ?, ?, ?, ?)
                """,
                (err, now, now, now),
            )
        return jsonify(ok=False, error=err), 400

    filename = f"{uuid.uuid4().hex}.jpg"
    (UPLOAD_DIR / filename).write_bytes(out_bytes)
    expires_at = now + JOB_TTL_SECONDS
    with db_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO jobs (job, arg, status, created_at, expires_at)
            VALUES ('image', ?, 'pending', ?, ?)
            """,
            (filename, now, expires_at),
        )
        msg_id = cur.lastrowid

    return jsonify(
        ok=True,
        msg=msg_id,
        job="image",
        arg=filename,
        left=utc_iso(now),
        expires_at=utc_iso(expires_at),
    ), 201


@app.post("/api/atom/poll")
@require_atom_auth
def atom_poll():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(ok=False, error="Expected JSON object"), 400
    device = str(data.get("device", "atom"))[:64]
    robot = str(data.get("robot", "unknown"))[:32]
    pressure = data.get("p")
    try:
        pressure = float(pressure) if pressure is not None else None
    except (TypeError, ValueError):
        pressure = None

    now = time.time()
    with db_conn() as conn:
        conn.execute(
            """
            UPDATE atom_status
            SET device = ?, robot = ?, pressure = ?, last_seen = ?, poll_count = poll_count + 1
            WHERE id = 1
            """,
            (device, robot, pressure, now),
        )
        expire_old_jobs(conn, now)
        if robot.lower() == 'busy':
            return jsonify(msg=None, server_time=utc_iso(now))
        row = conn.execute(
            """
            SELECT * FROM jobs
            WHERE status = 'pending' AND expires_at > ?
            ORDER BY id ASC
            LIMIT 1
            """,
            (now,),
        ).fetchone()
        if not row:
            return jsonify(msg=None, server_time=utc_iso(now))

        conn.execute(
            "UPDATE jobs SET status = 'dispatched', dispatched_at = ? WHERE id = ?",
            (now, row["id"]),
        )
        return jsonify(
            msg=row["id"],
            job=row["job"],
            arg=row["arg"],
            left=utc_iso(row["created_at"]),
            ttl_left=max(0, int(row["expires_at"] - now)),
        )


@app.post("/api/atom/result")
@require_atom_auth
def atom_result():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(ok=False, error="Expected JSON object"), 400
    msg_id = data.get("msg")
    result = str(data.get("result", "")).strip().lower()
    why = str(data.get("why", "")).strip()[:200]
    if type(msg_id) is not int or result not in ("done", "refused"):
        return jsonify(ok=False, error="Requires integer 'msg' and result 'done' or 'refused'"), 400

    now = time.time()
    with db_conn() as conn:
        conn.execute("UPDATE atom_status SET last_seen = ? WHERE id = 1", (now,))
        cur = conn.execute(
            """
            UPDATE jobs
            SET status = ?, why = ?, completed_at = ?
            WHERE id = ? AND status = 'dispatched'
            """,
            (result, why, now, msg_id),
        )
        if cur.rowcount == 0:
            old = conn.execute("SELECT status FROM jobs WHERE id = ?", (msg_id,)).fetchone()
            if old is not None and old["status"] == result:
                return jsonify(ok=True, msg=msg_id, result=result, duplicate=True)
            return jsonify(ok=False, error="Job not dispatched or already finalized differently"), 409

    return jsonify(ok=True, msg=msg_id, result=result)


@app.get("/api/atom/image/<filename>")
@require_atom_auth
def atom_get_image(filename: str):
    if not re.fullmatch(r"[0-9a-f]{32}\.(png|jpg|bmp)", filename):
        return jsonify(ok=False, error="Invalid filename"), 400
    return send_from_directory(UPLOAD_DIR, filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8765, debug=False)
