# Postkontor Server API (`docs/server_api.md`)

Base URL: `https://narva3.roboarena.org` (DNS A record `174.138.3.104`, Reserved IP `143.198.250.135`, proxied via `nginx` + Let's Encrypt HTTPS to `127.0.0.1:8765` on `Narva-VPN3`).

## Authentication

- **User endpoints (`/`, `/api/status`, `/api/jobs`, `/api/jobs/image`):** HTTP Basic Auth (`UI_USERNAME` / `UI_PASSWORD` from `.env`).
- **Atom endpoints (`/api/atom/*`):** Header `X-Atom-Key: <ATOM_API_KEY>` (or `Authorization: Bearer <ATOM_API_KEY>`). Key is stored only in `.env` on the server and in Atom settings — never in git.

## Allowed Jobs & Expiration

- `letter`: single ASCII letter `A–Z` (Lab 1 letter drawing).
- `preset`: named preset from `ALLOWED_PRESETS` (default: empty; exact names require local validation and operator approval).
- `image`: uploaded PNG/JPEG/BMP file, max `512 KB`, verified by file signature.
- Any other job type or invalid argument is rejected (`400`) and logged as `refused`.
- **Expiration (TTL):** Pending jobs expire after `JOB_TTL_SECONDS` (default `120` s) and are marked `expired` — Atom never receives expired jobs.
- **Atom silence detection:** If Atom has not polled within `ATOM_OFFLINE_AFTER_SECONDS` (default `30` s), `/api/status` reports `"online": false` with `last_seen` and `seconds_ago`.

---

## Endpoints

### 1. `GET /` (User)
Returns the mobile-friendly HTML control page.

### 2. `GET /api/status` (User)
Returns current Atom health (`online`, `device`, `robot`, `pressure`, `last_seen`, `seconds_ago`) and the 30 most recent jobs.

### 3. `POST /api/jobs` (User)
Queue a `letter` or `preset` job.

- **Request:**
  ```json
  {"job": "letter", "arg": "K"}
  ```
- **Response (`201`):**
  ```json
  {"ok": true, "msg": 17, "job": "letter", "arg": "K", "left": "2026-12-04T15:02:10Z", "expires_at": "2026-12-04T15:04:10Z"}
  ```
- **Rejected (`400`):**
  ```json
  {"ok": false, "msg": 18, "error": "Job 'move_raw' is not allowed. Allowed jobs: letter, preset, image"}
  ```

### 4. `POST /api/jobs/image` (User)
Queue an `image` job via `multipart/form-data` with field `file`. Returns `201` with generated safe filename in `arg`, or `400`/`413` on invalid type or oversized file.

### 5. `POST /api/atom/poll` (Atom)
Atom sends its heartbeat/status and checks for a pending job.

- **Request:**
  ```json
  {"device": "team-atom", "robot": "ready", "p": -52.3}
  ```
- **Response when a valid job is waiting (`200`):**
  ```json
  {"msg": 17, "job": "letter", "arg": "K", "left": "2026-12-04T15:02:10Z", "ttl_left": 95}
  ```
- **Response when no valid job is waiting (`200`):**
  ```json
  {"msg": null, "server_time": "2026-12-04T15:02:15Z"}
  ```

### 6. `POST /api/atom/result` (Atom)
Atom reports the outcome of a dispatched job (including after reconnecting from a mid-job network drop).

- **Request:**
  ```json
  {"msg": 17, "result": "done", "why": ""}
  ```
  or
  ```json
  {"msg": 17, "result": "refused", "why": "robot not enabled"}
  ```
- **Response (`200`):**
  ```json
  {"ok": true, "msg": 17, "result": "done"}
  ```

### 7. `GET /api/atom/image/<filename>` (Atom)
Downloads the uploaded image file referenced by an `image` job's `arg`.

## 05.12 lähtekoodi täpsustus (paigaldamata)
Server ei väljasta uut tööd, kui Atom teatab busy; Atom kontrollib ttl_left enne töö edastamist. Ainult dispatched tööle saab anda lõpptulemuse; sama lõpptulemuse kordussaatmine on idempotentne, erinev tulemus või väljastamata töö saab 409. JSON peab olema objekt. Vaikimisi preset-loend tühi; jaama sild keeldub hetkel kõigist kaugliikumistest, sest tähe/sequence lõpetamise füüsiline tõend puudub. `--dry-run` ei anna enam done. Pilte saab töödelda eraldi. Serveri testide ja paigalduse uuem seis on [TODO](../../../TODO.md); kohaliku liikumise piirang kehtib endiselt. Offline testide käsk: `python -m unittest discover -s server/tests -v` L2 kaustast pärast server/requirements.txt paigaldamist. Varasema kontrollkeskkonna Flaski puudumine puudutas 05.12 esialgset kontrolli.
