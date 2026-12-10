# What's Left to Do — Failed Cube

*Updated: 2026-12-10. L1/L2 submission review. Detailed measurements and explanations are linked rather than repeated.*

## A. Lab 1 & Lab 2

[Teacher feedback and current evidence](TEACHER_FEEDBACK.md) · [Lab 2 progress](LAB2_PROGRESS.md) · [Measurement plan](LAB12_MEASUREMENTS.md)

### 3D Printing

- [x] L1 model inventory, clearance observations, pen-holder v2/v3 correction, K/M drawing, BOM and development log.
- [x] Pen-holder mounting photographed on 10.12; see [description](3d-printing/lab1/docs/pen_holder.md).
- [x] Pen-holder photograph uploaded and verified.
- [ ] L1 flexible-piece and pen-holder deflection measurements, matching CAD/print files.
- [x] L2 glass/Atom/battery measurements; 20/20 refit cycles (10 × 2 glasses); one-cell relocation; final eight-point calibration and five independent checks; grid-surface Z.
- [x] L2 camera mounting, ten photographs, XIAO mass and USB-C power choice, C920 height and 100% speed stability video.
- [x] Station [v20 backup](MG400%20python%20apps/mg400_grid_website_v20/) includes final calibration, holders and sequences; [saved layout](3d-printing/lab2/docs/layout.md).
- [ ] Complete available CAD/STL/3MF exports and review the camera-tube clearance; [model inventory](3d-printing/lab2/docs/models.md).
- [ ] Confirm alternative refit protocol (10 × 2 instead of 5 × 4) at defence.

### Nutilahendused

- [x] Recover the 23 November [latency source and instructions](MG400%20python%20apps/Atom_MG400_Latency_Kit/README.md), with historical firmware archived separately and the application beside the existing writer; verify package checksums. No new hardware test.
- [x] L1 USB communication and two physical letters K/M; letter paths and channel documented; 10/10 glass transfers; 30 complete latency trials (22.682 ms average, 41.732 ms max). [Latency](Nutilahendused/lab1/docs/latency.md).
- [x] L2 HTTPS Postkontor, mobile-data screenshot, image display, both camera views, Atom firmware and server validation; current bridge refuses unvalidated remote motion.
- [ ] L1 third physical letter and measured dimensions, image upload timing.
- [ ] L2 controlled integration of the letter/preset bridge and actual remote operation; latency and camera network measurements, disconnect behaviour.

### Andmehõive

- [x] Recover [23 November preliminary suction-off evidence](Data-Aq/lab1/docs/pump_test_2026-11-23.md): two software-acknowledged off events, with CSV-derived intervals of 2.219 s and 0.922 s. These do not establish calibrated pressure thresholds or physical shutdown timing; remaining pump requirements below stay open.
- [x] L1 historical data analysis and sensor/pump documentation; new 100 Hz raw voltage recordings available in Lab 3.
- [x] L2 amplifier, Falstad, corrected theoretical gain, 05.12 oscilloscope measurements and six 100 Hz recordings (18 007 readings). [Actual data and analysis](Data-Aq/lab3/docs/session_2026-12-05.md).
- [ ] L1 multimeter/ADC comparison, pump benchmark, measured hysteresis/duty cycle and USB-loss shutdown.
- [ ] L2 calibrated 30 + 30 pulse comparison, pump/partial-grip detection and resolution consultation.

### Submission

- [x] L1/L2 documentation cleanup and links to current evidence.
- [ ] Update all six L1/L2 submission tags after the final review.
- [ ] Notify Kaspar of the updated tags.

---

## B. Smart Solutions Lab 3 (`smart-solutions-lab3`) — DONE

- [x] **AtomS3R Lab 3 firmware & docs (`Nutilahendused/lab3/firmware/` + `docs/atom_page.md`):** Solenoid valve (`VALVE_PIN=2`) + UV LED (`UV_LED_PIN=1`) with ESP32 `esp_timer` hardware auto-shutoff timers + JSON serial commands + Basic Auth — flashed to AtomS3R and verified live on `COM4` (`05.12.2026`) and ASUS LAN `http://192.168.1.20` (`06.12.2026`).
- [x] **Disconnect safety watchdog, measurement scripts, address plan, topology PNG & `CHECKLIST.md`:** Added & unit-tested (`4/4 OK` in `test_lab3_tools.py`).
- [x] **Lab Router & WireGuard (`ASUS RT-BE58U`, 06–10.12.2026):** Configured LAN `192.168.1.1/24`, DHCP `100–200`, AtomS3R reservation `.20`, MG400 (`.6`) on LAN1, Firewall ON, changed admin password, WireGuard hub (`10.66.66.1`) ↔ ASUS router (`10.66.66.2`) ↔ phone (`10.66.66.3`) ↔ station PC (`10.66.66.4`), reboot auto-reconnect = **`100 s`**.
- [x] **48-hour tunnel log (`Nutilahendused/lab3/data/tunnel_48h.csv`):** Exported `35,482` samples (`98.56 h` total); first 48 h (`2026-12-06T07:57Z` → `2026-12-08T07:57Z`) = **`98.28%` uptime**, RTT `min=27.0 / avg=29.1 / max=114.0 ms`, `36` outages (longest `42.8 min`, auto-recovered).
- [x] **Lab devices on ASUS RT-BE58U & `docs/routing.md`:** Station `route print -4`, ASUS RT-BE58U routing table, Droplet `ip route`, all 3/3 `tracert` tests (including MG400 `192.168.1.6` = 1 hop `2 ms`), and intentional broken-route test (`narva3-wg` OFF/ON) documented.
- [x] **Physical remote tests (`10.12.2026`):** `latency_lan.csv` (`30/30`, avg `10.5 ms`) vs `latency_vpn.csv` (`30/30`, avg `113.9 ms`); **both cameras** over LAN vs VPN — USB webcam `1280×720` (`6.54 FPS / 4,879 kbps` LAN vs `6.47 FPS / 4,846 kbps` VPN, delay `145.6 ms`) and XIAO WiFi `320×240` (`27.66 FPS / 1,264 kbps` LAN vs `27.09 FPS / 1,618 kbps` VPN, delay `99.2 ms`); and `disconnect_watchdog.py` verified **3/3** mid-move (`busy=True` → `HTTP 200 /api/robot/stop`: `1,343 ms`, `1,906 ms`, `1,860 ms`).
- [x] **Tag:** `smart-solutions-lab3` created and pushed (`10.12.2026`).

---

## C. Remaining for 3D Printing Lab 3 (`3d-print-lab3`) — Tool: Suction Cup, Syringe & UV Lamp

### 1. Measure & Plan (`docs/tool_layout.md`)
- [ ] Caliper-measure and weigh all parts and model them as bodies in Fusion: 3/2 solenoid valve + mount, 10 cc Metcal 910-B syringe + tips, 405 nm UV LED on heatsink, suction cup, XIAO tool camera.
- [ ] Draw pneumatic routing schematic (with pressure sensor position & hose lengths) and build worst-case weight budget (< **500 g** total with tool + full syringe + glass simultaneously).
- [ ] Decide and justify whether the solenoid valve lives on the robot arm or on the table.

### 2. Valve Mount
- [x] Solenoid valve mount v4 (mount, washers, combined assembly) and 42 mm Gridfinity holder STL + G-code files uploaded to [`3d-printing/lab3/models/`](3d-printing/lab3/models/).
- [ ] Assemble & seal valve mount (`Solenoidklapi kinnitus.f3z`, bolts compressing layers, hose locked + silicone-sealed, no kinks), export `.f3d`/`.f3z` + `.3mf`, and measure valve coil temperature after 10 minutes powered on.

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
- [x] **Electrical dry test (`06.12.2026`):** Crouzet 81519 (`24 V / 1 W`, `37 mA` pulse, `0 mA` idle, flyback diode soldered) + M5Stack Mini 3A Relay Unit (`COM–NC` closed / `COM–NO` open unpowered) switched from AtomS3R `GPIO2` ([`Data-Aq/lab3/docs/session_2026-12-06.md`](Data-Aq/lab3/docs/session_2026-12-06.md)).
- [x] **Hardware-timer pulse & relay timing (`06.12.2026`):** `50, 60, 70, 80, 100 ms × 10` (`50/50` nominal on FNIRSI-1013D scope), relay on/off delay **`2.6 ms / 2.6 ms`**, contact bounce **`508 µs`** ([`Data-Aq/lab3/docs/relay_pulse_test_2026-12-06.md`](Data-Aq/lab3/docs/relay_pulse_test_2026-12-06.md), [`relay_pulse_summary_2026-12-06.csv`](Data-Aq/lab3/data/relay_pulse_summary_2026-12-06.csv)).
- [ ] Verify pneumatic 3/2 unpowered safe state (vents syringe to air, disconnects pump) and confirm pressure drop when valve closes; choose & justify pressure sensor placement.
- [ ] Record individual oscilloscope pulse readings (mean & std), calculate relay contact lifetime from datasheet, and capture coil turn-off spike **without vs with flyback diode** (10× probe).
- [ ] Verify UV LED driver switching & automatic hardware-timer shutoff (with eye protection & light shield).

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

---

## E. Remaining for Smart Solutions Lab 4 (`smart-solutions-lab4`) — Shared DB, Workflow Recorder & Read-Only MCP

Full checklist: [`Nutilahendused/lab4/CHECKLIST.md`](Nutilahendused/lab4/CHECKLIST.md)

- [x] **Safety agreement updated (`10.12.2026`):** Extended Lab 3 safety rules for remote workflow playback, operator lock, UV LED in-room rule, and read-only MCP door ([`Nutilahendused/lab4/docs/safety_agreement.md`](Nutilahendused/lab4/docs/safety_agreement.md)).
- [ ] **1. Record schema (`docs/record.md`):** Agree with Data Acquisition L4 & other teams on locked JSON record format (fields, units, origins, tag vs field, curve/image storage, lock date & sign-off).
- [ ] **2. MQTT → Database on `Narva-VPN3` (`server/`):** MQTT broker + DB listener bound **only** to WireGuard `10.66.66.1`, per-team credentials/topic ACL, QoS justification, `draw.io` diagram, and **500-record count test** (0 lost, 0 duplicates).
- [ ] **3. Offline buffering (`src/` + `firmware/`):** Station queue until droplet ACK + DB dedup by `cycle` + AtomS3R flash buffer before send; pass **10-min VPN outage** test and **mid-cycle Atom power-cut** test (0 lost, 0 duplicates).
- [ ] **4. Workflow recorder (`src/` + `workflows/` + `docs/workflow.md`):** Save poses + actions (`move`, `suction_on/off`, `dispense`, `cure`, `blow`, `wait`) to JSON, pre-flight reach & safety-limit validation, first play at 20% speed, and **20× repeat test**.
- [ ] **5. Operator lock & 5-min acceptance test:** Single-operator lock ("Take control" / "Release" + idle timeout) + unassisted **< 5 min** pick-and-place workflow test by another team.
- [ ] **6. Read-only MCP door (`src/` + `docs/mcp.md`):** Single Flask JSON-RPC route (`guide`, `status`, `look`, allowlisted `api`), closed by default, rotating secret link (VPN-only), auto-close, call log, plain-language replies on closed/forbidden calls, and **3-question agent test**.
- [ ] **Deliverables & Tag:** `docs/bom.md`, `README.md` + development log, updated `Nutilahendused/AGENTS.md`, and Git tag `smart-solutions-lab4`.
