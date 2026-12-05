# What's Left to Do — Failed Cube (`RoboticsLesson`)

*Updated: 2026-12-05 (after commit `e93cfdb`; all 6 L1/L2 tags currently at `e93cfdb`)*

---

## A. Remaining from Teacher Feedback (Lab 1 & Lab 2)

### 1. 3D Printing (L1 & L2)
- [ ] Create a 3D printing **development log** (currently missing for both L1 and L2).
- [ ] Add **photos** of printed parts and the pen/camera holder mounted on the MG400 robot.
- [ ] Add `bom.md` for L1 and L2 (or state explicitly if nothing was ordered).
- [ ] **L1:**
  - [ ] Clarify 0 mm vs 0.1 mm cube STLs (`kuub`, `Cube5x5`, `Cube5x52`); print or explain missing **0.2 mm cube**.
  - [ ] Fix `pastakahoidja2.f3d` / `.3mf` naming (currently contain v3 82 mm instead of v2 108 mm).
  - [ ] Update `PAINDLIKT.md`: mark 5/10/30 mm & 2 mm beam as plan, add measured numbers for the printed 1.5 mm beam.
  - [ ] Add L1 numbers: cube clearance (mm/side or diameter), flexible piece deflection/yield/break, pen-holder travel + proof it drew a letter on the robot.
- [ ] **L2:**
  - [ ] Fix glass holder model (`glass_width = 30 mm` / `30.6 mm` slot vs **24 mm** lab glass) and reprint, or explain.
  - [ ] Reconcile `layout.md` vs `config.json`/`cells.json` grid cells and Row 1 `X = 401.19` vs formula `391.5`.
  - [ ] Fix or explain camera tube `socketClearance = 0.2 mm` (0.1 mm/side fused in cube test).
  - [ ] Move `camera_upperholder_TEST_0.4n_0.2mm_PLA_COREONE_45m.bgcode` from repo root into `3d-printing/lab2/`.
  - [ ] Add `.f3d` for the 1×1 calibration box (`41.2 × 41.2 × 20`).
  - [ ] Document what is inside `lab2_models.f3z` (6 designs, 3 versions of 2×2 holder, `Kamera holder.stl`, direct models without history) and explain unprinted workstation/output/reject + missing XIAO tool-camera mount.
  - [ ] Measure or explain (3-line rule): `refit_test.csv` (5 rounds × 4 glasses), calibration cross + error/Z, tool weight before/after camera, webcam height & vibration in pixels.

### 2. Smart Solutions (`Nutilahendused` L1 & L2) — Hardware / Optional Measurements
- [ ] Redraw L1 `First diagram.drawio` to show USB serial instead of WiFi.
- [ ] Re-flash AtomS3R with the updated `Nutilahendused/lab2/firmware/src/main.cpp` (HTTP Basic Auth + real `drawPng`/`drawJpg` return check + no hardcoded AP password).
- [ ] Wire Lab 1 letter drawer (`MG400 python apps/atom_letter.py`) into `Nutilahendused/lab2/src/atom_bridge.py` and populate `data/sequences.json` for `preset` jobs.
- [ ] Measure L2 latency (30 messages at `1 s` and `5 s` polling, without and with cameras), camera delay/FPS/bandwidth, and run mid-job disconnect (3×) + Atom-unplugged tests.

### 3. Data Acquisition (`Data-Aq` L1 & L2)
- [ ] Archival/doc fixes completed in `cfcf6f3`. If re-running on hardware: capture real 100 Hz log (`30 + 30` pulses raw vs op-amp), SNR before/after, partial-grip detection time, and update gain constant (`1.37` → `~1.34`) in 100 Hz firmware.

### 4. Final L1/L2 Step
- [ ] After 3D printing pushes its fixes, move all 6 tags (`3d-print-lab1/2`, `data-acquisition-lab1/2`, `smart-solutions-lab1/2`) to the final commit and notify Kaspar.

---

## B. Remaining for Smart Solutions Lab 3 (`smart-solutions-lab3`)

- [ ] **48-hour tunnel log:** After `2026-12-07T09:05Z`, export `/home/daniel/tunnel_logger/tunnel_48h.csv` from `Narva-VPN3` to `Nutilahendused/lab3/data/tunnel_48h.csv` and record `summarize_tunnel.py` results (uptime %, outages, longest outage).
- [ ] **Router & `docs/routing.md`:** Deploy dedicated lab router (static DHCP leases, change default password), add `NK-009` `route print` + router routing table (1 sentence per row), and 3 `tracert` predictions vs actuals (robot, droplet, internet).
- [ ] **VPN tests:** Measure auto-reconnect time after router/`NK-009` reboot; break one route on purpose (prediction vs actual).
- [ ] **Remote metrics & safety:** Measure 30 LAN vs 30 VPN button-press latencies (CSV), measure both cameras over VPN (delay, FPS, bandwidth), and implement + test mid-move disconnect safety stop **3×** by toggling VPN off mid-move.
- [ ] **AtomS3R Lab 3 page (`firmware/` + `docs/atom_page.md`):** Add solenoid valve (pulse ms + single-pulse test) and UV LED (burn time + hard max limit + Atom-side auto-shutoff timer + in-room test button) to the unified Atom page.
- [ ] **Wrap-up:** Add `Nutilahendused/lab3/docs/bom.md`, update `AGENTS.md`, and create tag `smart-solutions-lab3`.
