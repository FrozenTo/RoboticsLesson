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
  - [ ] Add `.f3d` for the 1×1 calibration box (`41.2 × 41.2 × 20`); confirm XIAO mounting photo, source/STL/3MF correspondence and remaining measurements.
  - [x] Record 20/20 successful refit cycles on 06.12: 10 rounds × 2 glasses (only two available); [actual results](3d-printing/lab2/docs/refit_test.md).
  - [ ] Confirm teacher accepts 10 × 2 instead of original 5 × 4; four glasses per round were not tested.
  - [x] 42 mm moved-holder functional test: I2 → I3, H2/E2 unchanged; one successful cycle on 06.12 ([CSV](3d-printing/lab2/docs/moved_holder_test.csv)); calculated displacement is not a measured error.
  - [x] Independent XY verification after final eight-point calibration (08.12): 4/5 within 1 mm, mean 0.443 mm, H1 1.239 mm ([CSV](3d-printing/lab2/docs/grid_verification.csv)); every tile has a passing point. Guide funnels compensate small offsets, range unmeasured. Historical four-point E3 check retained.
  - [x] Grid-surface Z contact reference: −156.86 mm (08.12, current suction tool; no compression).
  - [ ] H1 exceeds 1 mm; overall accuracy target not fully met. Teacher cell-name mapping remains open.
  - [ ] Verify axis directions and a genuinely far independent cell (teacher E+3 mapping unresolved).
  - [x] Overhead webcam stability at 100% speed setting (08.12): peak image displacement 0.626 px, 927 frames; battery placement omitted for safety.
  - [x] Final test video uploaded and verified in `3d-printing/lab2/docs/videos/webcam_stability_100percent_2026-12-08.mp4`.
  - [x] Upload ten prepared L2 photographs to `3d-printing/lab2/docs/images/` (actual camera snapshots, mounts, workstation, holders and calibration holder).
  - [x] Logitech C920 installed height approximately 50 cm above grid surface (08.12; approximate, no long ruler).
  - [x] Added XIAO camera assembly weighed: 10.62 g (08.12).
  - [ ] Original and total installed tool mass remain unmeasured; full before/after payload verification not completed.
  - [ ] Verify actual physical holder layout and correspondence of teacher/app cell names; complete missing STL/3MF/Fusion exports for printed parts and confirm work/output/reject fixtures.

### 2. Smart Solutions (`Nutilahendused` L1 & L2) — Hardware / measurements still needed for maximum marks
- [x] Redraw L1 `First diagram.drawio` to show USB serial; add letter/channel/page and measurement-limit docs.
- [x] Re-flash AtomS3R with the updated firmware (`05.12.2026`, HTTP Basic Auth + real `drawPng`/`drawJpg` return check + no hardcoded AP password + Lab 3 hardware timers verified on `COM4`).
- [x] Document saved Full / Full sequence in station v1.9.4; explicitly refuse unvalidated remote motion and dry-run instead of false done.
- [x] Add source-level TTL, result, password and busy checks and run offline server tests (`5/5 OK`) + deploy reviewed `server.py` to `Narva-VPN3` (`postkontor.service` active).
- [ ] Validate L1 drawer and preset completion reporting locally with an operator before enabling remote motion.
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

- [x] **AtomS3R Lab 3 firmware & docs (`Nutilahendused/lab3/firmware/` + `docs/atom_page.md`):** Solenoid valve (`VALVE_PIN=2`) + UV LED (`UV_LED_PIN=1`) with ESP32 `esp_timer` hardware auto-shutoff timers + JSON serial commands + Basic Auth — flashed to AtomS3R and verified live on `COM4` (`05.12.2026`). *(Oscilloscope pin/coil test pending physical relay/LED wiring.)*
- [x] **Disconnect safety watchdog, measurement scripts, address plan, topology PNG, 2/3 traceroutes & `CHECKLIST.md`:** Added & unit-tested (`4/4 OK` in `test_lab3_tools.py`).
- [x] **Lab Router & WireGuard (`ASUS RT-BE58U`, 06.12.2026):** Configured LAN `192.168.1.1/24`, DHCP `100–200`, AtomS3R reservation `.20`, Firewall ON, changed admin password, moved `10.66.66.2` WireGuard peer onto router (`ping 10.66.66.2` & `192.168.1.1` = `28.3 ms`), and measured reboot auto-reconnect = **`100 s`**.
- [ ] **48-hour tunnel log:** Clean 24/7 ASUS router log started `2026-12-06T07:57:06Z` (`ok=1`, `27.5 ms`). After `2026-12-08T07:57Z`, export `/home/daniel/tunnel_logger/tunnel_48h.csv` from `Narva-VPN3` to `Nutilahendused/lab3/data/tunnel_48h.csv` and record `summarize_tunnel.py` results.
- [ ] **Connect lab devices to ASUS RT-BE58U & finish `docs/routing.md`:** Plug `NK-009` (`.10`), MG400 (`.6`), AtomS3R (`.20`), XIAO (`.21`) into ASUS RT-BE58U; add `NK-009` `route print` + router routing table + `tracert 192.168.1.6`; break 1 route on purpose.
- [ ] **Run physical remote tests on `NK-009`:** Run `measure_latency.py` (30 LAN + 30 VPN CSVs), `measure_cameras.py` (LAN + VPN), and test `disconnect_watchdog.py` **3×** by toggling VPN off mid-move (with someone at E-stop).
- [ ] **Tag:** Create `smart-solutions-lab3` once measurements & 48 h CSV are added.

---

## C. Remaining for 3D Printing Lab 3 (`3d-print-lab3`) — Tool: Suction Cup, Syringe & UV Lamp

### 1. Measure & Plan (`docs/tool_layout.md`)
- [ ] Caliper-measure and weigh all parts and model them as bodies in Fusion: 3/2 solenoid valve + mount, 10 cc Metcal 910-B syringe + tips, 405 nm UV LED on heatsink, suction cup, XIAO tool camera.
- [ ] Draw pneumatic routing schematic (with pressure sensor position & hose lengths) and build worst-case weight budget (< **500 g** total with tool + full syringe + glass simultaneously).
- [ ] Decide and justify whether the solenoid valve lives on the robot arm or on the table.

### 2. Valve Mount
- [ ] Print and assemble `Solenoidklapi kinnitus.f3z` (bolts compressing layers, hose locked with toothpick + sealed with silicone, no kinks).
- [ ] Mount to system (Gridfinity table holder or tool head) and measure valve coil temperature after 10 minutes powered on.

### 3. Combined Tool Head (`docs/tool_offsets.md`)
- [ ] Design parametric tool mount in Fusion holding suction cup, syringe, UV LED, and camera together; run joint motion study across all workstations/holders.
- [ ] Verify total mass **< 500 g** under worst-case load (full syringe + glass on suction cup).
- [ ] One-hand, tool-free syringe swap: test **20 swaps in a row** (clip intact, tip returns to same position).
- [ ] Verify UV LED light cone hits the glue spot and misses the syringe nozzle (in Fusion + white paper on table); add black light shield so UV does not leak out (verify with white paper; wear 405 nm glasses).
- [ ] Measure and document all 4 tool offsets relative to flange in `docs/tool_offsets.md`.

### 4. Pressurized Syringe Head & Leak Test (`docs/leak_test.csv`)
- [ ] Finish `Süstla päis poolik.f3z` with calculated O-ring groove (O-ring from kit); verify printer clearance and withstands full pump pressure.
- [ ] Run **5-minute pressure hold & soap-water leak test** on every joint before and after 100 valve cycles → save `docs/leak_test.csv`.

### 5. Grid Additions & Dry Cycle Test (`docs/cycle_test.csv`)
- [ ] Print Gridfinity **purge/waste cup** holder and **nozzle parking station**.
- [ ] Run **20 dry cycles** (dispense pose → pick glass → cure pose → place glass, no resin) without snagging, plus verify offsets after removing & remounting tool → save `docs/cycle_test.csv`.

### 6. Deliverables & Tag
- [ ] Export every Fusion design as `.f3d` / `.f3z` + `.stl` + `.3mf` (with pause heights in `.3mf`), add photos, `docs/bom.md` (with Mouser part numbers for UV LED & driver), `README.md`, development log, update `AGENTS.md`, and create tag `3d-print-lab3`.

---

## D. Remaining for Data Acquisition Lab 3 (`data-acquisition-lab3`) — Drop & IRQ

### 1. Valve & Hardware-Timer Pulse
- [ ] Wire 3/2 solenoid valve via M5Stack Mini 3A Relay Unit with **flyback diode** across coil; measure & verify unpowered state vents syringe to air and disconnects pump.
- [ ] Capture oscilloscope plots of coil turn-off spike **without vs with flyback diode** (10× probe).
- [ ] Verify hardware-timer pulse on Atom (`esp_timer`): compare commanded vs oscilloscope-measured pulse width on GPIO pin and valve coil across **5 pulse lengths**; measure relay on/off delay, bounce, and calculate contact lifetime in days from datasheet.
- [ ] Verify UV LED switches on Atom command and **always turns off automatically** via hardware timer (test on oscilloscope pin if LED hasn't arrived yet).
- [ ] Choose and justify pressure sensor placement in the pneumatic line.

### 2. Drop Size & Recipe (`data/drops.csv`, `data/placement.csv`, `docs/recipe.md`)
- [ ] Print light-colored PLA drop plate with scale grid + glass spacers; dispense **≥ 5 pulse lengths × 10 drops each** (keep pulses > 100 ms), cure, photograph with tool camera, measure area/volume from pixels, and save each drop's 100 Hz pressure curve → `data/drops.csv`.
- [ ] Test a **second variable** (second nozzle size OR second pressure) across 3 pulse lengths.
- [ ] Print AtomS3 screen-side dummy models, dispense drop + place glass, measure spot size and offset from screen center with tool camera → `data/placement.csv`.
- [ ] Document final **recipe** in `docs/recipe.md` (nozzle, pressure, pulse ms, cure time, tested with glass).

### 3. Filter & Pressure Derivative (`dP/dt`)
- [ ] In `notebooks/`, compute raw vs filtered `dP/dt` (`kPa/s`) and FFT spectra on saved curves; compare **≥ 2 filters** (noise vs delay) and pick one with numbers.
- [ ] Apply the chosen `dP/dt` filter to Lab 2 partial-grip logs and compare 3 dispensing curves side by side (normal drop, clogged nozzle, empty syringe) to choose the IRQ trigger feature.

### 4. Hardware Comparator & IRQ (`docs/latency.csv`)
- [ ] Simulate comparator with hysteresis in **Falstad** (triggers on clogged nozzle, ignores normal drop & noise) and export circuit file + screenshot.
- [ ] Build comparator on breadboard using the second half of **LM358N** → wire output to Atom IRQ pin; ISR immediately closes valve, latches alarm, and emits event (next dispense blocked until `{"cmd":"clear"}`).
- [ ] Measure reaction time on oscilloscope **10× with IRQ vs 10× without IRQ** → save `docs/latency.csv`.
- [ ] Fault detection test: **10× clogged nozzle** (intentionally cured tip), **10× empty syringe**, **30× normal drop** (record hit rate & false alarms).

### 5. Deliverables & Tag
- [ ] Add `src/` firmware/logger, `docs/` (breadboard photo, scope screenshots, Falstad export, `recipe.md`, `latency.csv`, updated `pump_control.md`, `bom.md`), filled `README.md` + development log, update `AGENTS.md`, and create tag `data-acquisition-lab3`.

### CAD files received 2026-12-05
- [x] Six Fusion archives received from team; correct repository paths and exact blob hashes recorded in [received_models_2026-12-05.md](3d-printing/received_models_2026-12-05.md).
- [ ] Copy six binary files from prepared archive into repo, commit and verify hashes; do not overwrite existing versions.


- [x] XIAO camera power selected and in use: USB-C to USB-C from workstation monitor (08.12); rationale documented.
- [ ] Verify XIAO cable routing, strain relief and clearance throughout intended motion.
