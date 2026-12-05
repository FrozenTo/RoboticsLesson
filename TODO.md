# What's Left to Do — Failed Cube (`RoboticsLesson`)

*Updated: 2026-12-05 — L1/L2 archival and source review complete; hardware and deployment checks remain.*

---

## A. Remaining from Teacher Feedback (Lab 1 & Lab 2)

[Teacher feedback cross-reference and evidence](TEACHER_FEEDBACK.md).

### 1. 3D Printing (L1 & L2)
- [x] Create a 3D printing **development log** (`3d-printing/development-log.md`).
- [x] Add `bom.md` for L1 & L2 (`3d-printing/lab1/docs/bom.md`, `3d-printing/lab2/docs/bom.md`).
- [x] Rename `pastakahoidja2.f3d` / `.3mf` → `pastakahoidja3.f3d` / `.3mf` (`cce0d85`).
- [x] Reconcile glass size (`29.7 mm` measured glass vs `~30.4 mm` printed / `30.6 mm` CAD slot fits; `24 mm` was an outdated assumption), catalogue all L1/L2 CAD models, and add 3-line explanations (`models.md`, `pen_holder.md`, `camera_holder.md`, `grid_reconciliation.md`, `refit_test.md`, `PAINDLIKT.md`).
- [x] Record 4-point grid calibration (`0.58 mm` residuals, glass `Z = -151.1 mm`) and 10/10 pick-and-place transfers (`I3` ↔ `J3`) (`cccb2eb`).
- [x] Recover historical C920 bgcode into `3d-printing/lab2/models/` without changing bytes.
- [x] Archive the supplied 05.12 calibration screenshot and transcribed measurement JSON ([grid reconciliation](3d-printing/lab2/docs/grid_reconciliation.md)); screenshot re-encoded as WebP, same dimensions, no content edits.
- [ ] Add **photos** of printed parts and the pen/camera holder mounted on the MG400 robot; back up `NK-009`'s calibrated `config.json` (without passwords).
- [x] **L1 cube experiment:** team confirms completion; 0.2/0.3 mm retrospective observations in the development log. Exact CAD parameters and matching print files/photos still unverified.
- [ ] **L1 measurements (if needed):** confirm clearance file linkage; measure printed `1.5 mm` flexible piece deflection/yield/break; measure pen-holder Z-travel.
- [ ] **L2 (physical/CAD):**
  - [ ] Verify/increase camera tube `socketClearance` (currently `0.2 mm` diameter = `0.1 mm/side`).
  - [x] XIAO tool-camera mount physically made (team confirmation).
  - [ ] Add `.f3d` for the 1×1 calibration box (`41.2 × 41.2 × 20`); confirm XIAO mounting photo, source/STL/3MF correspondence, power and measurements.
  - [ ] Run remaining physical tests: 20-glass `refit_test.csv` (5 rounds × 4 glasses), **42 mm moved-holder test without re-teaching**, independent far-cell XY error + grid surface Z reference, tool weight before/after camera, webcam height & vibration in pixels.
  - [ ] Verify actual physical holder layout and correspondence of teacher/app cell names; complete missing STL/3MF/Fusion exports for printed parts and confirm work/output/reject fixtures.

### 2. Smart Solutions (`Nutilahendused` L1 & L2) — Hardware / measurements still needed for maximum marks
- [x] Redraw L1 `First diagram.drawio` to show USB serial; add letter/channel/page and measurement-limit docs.
- [ ] Re-flash AtomS3R with the updated `Nutilahendused/lab2/firmware/src/main.cpp` (HTTP Basic Auth + real `drawPng`/`drawJpg` return check + no hardcoded AP password).
- [x] Document saved Full / Full sequence in station v1.9.4; explicitly refuse unvalidated remote motion and dry-run instead of false done.
- [x] Add source-level TTL, result, password and busy checks and offline server tests (not run).
- [ ] Validate L1 drawer and preset completion reporting locally with an operator before enabling remote motion; run server tests, compile/flash firmware and deploy reviewed server changes.
- [x] Mobile-data (4G+, WiFi off, no VPN) HTTPS screenshot of `https://narva3.roboarena.org` + honest `ATOM SILENT / OFFLINE (>30s)` banner added (`Nutilahendused/lab2/docs/screenshots/phone_postkontor_mobile_data.jpg`).
- [ ] **L1:** captive portal, direct image upload and upload time, three demonstrated letters with measured dimensions, 30 button trials with three timestamps (common clock for cross-device differences); verify basic 10-transfer test speed and poses where possible.
- [ ] **L2:** Measure latency (30 messages at `1 s` and `5 s` polling, without and with cameras), camera delay/FPS/bandwidth, and run mid-job disconnect (3×) tests; verify invalid/expired work refusal, Atom unplug/silence and server rebuild time.

### 3. Data Acquisition (`Data-Aq` L1 & L2)
- [x] Archival/doc fixes completed in `cfcf6f3` + updated 100 Hz firmware gain constant (`1.37` → `~1.341`, accounting for ~8.5 kΩ pot wiper) in `Data-Aq/lab2/src/atom_pressure_100hz/src/main.cpp`.
- [x] Execute archive notebook analyses and save outputs (1257 historical rows; no fabricated comparison spectra).
- [ ] **L1:** 10 s raw 100 Hz capture (1000 ± 5 samples), simultaneous multimeter/ADC comparison in three conditions (2% criterion), pump OFF/ON noise and identified spectra (verify at least two sources), Falstad noise comparison.
- [ ] **L1:** Factory smart-box 5-minute benchmark: ON/OFF pressures, ON/OFF time, starts/min. Own pump hysteresis, min OFF time, three hold conditions, pressure/DO duty cycle during ten pickups and 500 ms USB-loss response.
- [ ] **L2:** Same physical pulse in both channels, 30 paired raw/opamp pulses at 100 Hz, spectra and measured SNR; same-time three-point gain check and revised pump control / partial-grip detection time.
- [ ] **Resolution consultation:** 3 levels × 10 repetitions, stable five-second windows, between-repeat ADC standard deviation and measured/reference-based Pa per code; verify safe electrical/pneumatic range first.

### 4. Final L1/L2 Step
- [x] Move all 6 tags (`3d-print-lab1/2`, `data-acquisition-lab1/2`, `smart-solutions-lab1/2`) to the latest reviewed `main` commit.
- [ ] Recheck all six submission tags after subsequent fixes; do not silently move them during an audit.
- [ ] Notify Kaspar about the updated tags.

- [x] Prepare measurement CSV templates and offline calculation utility; 7 synthetic tests passed (no hardware evidence).

**Ready-to-fill records:** [LAB12_MEASUREMENTS.md](LAB12_MEASUREMENTS.md), including the calibration archive, measurement templates and safety/evidence rules. Empty CSVs are preparation only. A written explanation of a missing measurement addresses the feedback format, not completion of the physical experiment.

---

## B. Remaining for Smart Solutions Lab 3 (`smart-solutions-lab3`)

- [x] **AtomS3R Lab 3 firmware & docs (`Nutilahendused/lab3/firmware/` + `docs/atom_page.md`):** Solenoid valve (`VALVE_PIN=2`) + UV LED (`UV_LED_PIN=1`) with ESP32 `esp_timer` hardware auto-shutoff timers + JSON serial commands + Basic Auth — compile-verified with PlatformIO. *(Still needs flashing & wiring test once valve + UV LED are connected.)*
- [x] **Disconnect safety watchdog & measurement scripts (`Nutilahendused/lab3/src/`):** Added `disconnect_watchdog.py`, `measure_latency.py`, `measure_cameras.py`, `docs/bom.md`, and updated `Nutilahendused/AGENTS.md`.
- [ ] **48-hour tunnel log:** Running cleanly (`331/331 = 100.00%` uptime at 0.92 h, `0` outages). After `2026-12-07T09:05Z`, export `/home/daniel/tunnel_logger/tunnel_48h.csv` from `Narva-VPN3` to `Nutilahendused/lab3/data/tunnel_48h.csv` and record `summarize_tunnel.py` results.
- [ ] **Router & `docs/routing.md`:** Deploy dedicated lab router (static DHCP leases, change default password), add `NK-009` `route print` + router routing table (1 sentence per row), and 3 `tracert` predictions vs actuals (robot, droplet, internet).
- [ ] **VPN tests:** Measure auto-reconnect time after router/`NK-009` reboot; break one route on purpose (prediction vs actual).
- [ ] **Run physical remote tests on `NK-009`:** Run `measure_latency.py` (30 LAN + 30 VPN CSVs), `measure_cameras.py` (LAN + VPN), and test `disconnect_watchdog.py` **3×** by toggling VPN off mid-move (with someone at E-stop).
- [ ] **Tag:** Create `smart-solutions-lab3` once measurements & 48 h CSV are added.

### CAD files received 2026-12-05
- [x] Six Fusion archives received from team; correct repository paths and exact blob hashes recorded in [received_models_2026-12-05.md](3d-printing/received_models_2026-12-05.md).
- [ ] Copy six binary files from prepared archive into repo, commit and verify hashes; do not overwrite existing versions.
