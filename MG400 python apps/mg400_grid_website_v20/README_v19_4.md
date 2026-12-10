# MG400 Studio v1.9.4

A live, local Flask control website for the MG400/Gridfinity AtomS3R assembly station. This replaces v1.8 with a compact operation dashboard and separate calibration, assembly, settings and logs screens. The original v1.8 documentation is kept in `README_v18.md`.

## Start on Windows

1. Extract the entire ZIP into a **new folder**, keeping v1.8 as a backup. Do not copy just `server.py` over the old version.
2. Close the previous website and any other robot control program. Set the MG400 to TCP/IP secondary development mode. Use the same Ethernet setup that worked in v1.8.
3. Double-click `START_WEBSITE.bat`, or run `py -m pip install -r requirements.txt` then `py server.py`. Python 3.10+ recommended. Open http://localhost:8765 if the browser did not open automatically.
4. Check the robot status at the top. Port 30004 must provide fresh, valid feedback before motion is allowed. No automatic movement or enabling occurs on startup. If needed, use Settings → Test robot to diagnose ports 29999, 30003 and 30004.
5. The program **always operates the actual robot**. There is no simulation setting. The offline unit tests use mocks only.

### LAN access (optional)

By default, the server listens only on `127.0.0.1`. To allow a second computer on a trusted isolated lab network, start from Command Prompt using `set "MG400_LAN_PASSWORD=YOUR_CHOSEN_PASSWORD"` then `py server.py`. Open `http://HOST_PC_IP:8765` on the second PC; browser login is `operator` and your chosen password. Do not expose this service to the internet. Basic authentication is not encrypted over HTTP; use only a trusted isolated network or an HTTPS proxy. This is shared operator access, not per-user control ownership. The single-task backend rejects overlapping commands from all clients.

## First physical test (important)

This is a new controller architecture tested offline, not a hardware-validated release. Keep a working physical emergency stop accessible, clear the fixture, remove parts and use a low speed for the first tests. The saved speed is **79%** from v1.8; lower it with the footer slider before the first move (e.g. 10%) and wait for the new speed to be acknowledged. Test STOP with a small unobstructed motion before doing an assembly transfer. STOP cancels the software task and sends a controller stop request; it is **not a safety-rated hardware emergency stop**. A lost connection can prevent a stop command reaching the robot; use the physical emergency stop if required. The stop request can wait for an in-flight command/reply (socket timeout). Do not rely on Ctrl+C, browser closing or network loss for safety.

- Confirm pose XYZ/R and J1–J4 agree with DobotStudio, and robot mode correctly reflects enabled/disabled. A different firmware's feedback format may require adjustment. Motion is intentionally not allowed when feedback is stale or incompatible.
- Move above one known accessible cell. Check the saved safe Z, XY, orientation and movement completion. This version uses **linear** cross-grid travel at or above safe Z, rather than joint-interpolated travel; verify your workspace path and stop if a path is unsuitable. No collision/IK solver is implemented.
- Jog a small amount in each axis, including R. Check movement completion and the STOP/recovery workflow. Recovery must be explicit; do not resume a partly completed transfer blindly. Suction is preserved on STOP to avoid deliberately dropping a part; inspect the actual part before continuing.
- Test suction and blow without a part and verify DO feedback. The four-axis SDK documents immediate `DOExecute`; if unsupported by your firmware, report the error instead of assuming successful I/O.
- Test a single pickup and placement before using transfer/sequence mode. F2 retains its measured -125.52 mm placement and is newly flagged for slow press approach (20% default, adjustable). This is position-based pressing, not force control.
- Test both camera feeds. USB snapshots and concurrent streams share one capture worker. XIAO remains an upstream MJPEG proxy; its hardware may have a one-stream limit. Pause feeds if snapshot testing competes with the XIAO stream.

The controller uses `ResetRobot()` as the default stop command from Dobot's four-axis SDK. If your firmware uses `Stop()` instead, Settings exposes the alternative. Verify actual standstill and command response; a successful reply is not proof of a physical stop.

## Operation

Grid convention from the operator facing the robot: columns A–J left to right, row 1 farthest, row 5 nearest. Cell colors indicate pickup, placement, both, unconfigured or blocked. F/T marks source/destination; a blue dot shows the nearest cell to live XY when sufficiently close (not a precise in-cell tracking measurement).

Click a configured pickup cell, then a configured placement cell. The selector advances automatically; click either FROM or TO field to change it. Click Execute transfer. The server validates both cells, heights, configured block flags and current robot readiness before accepting a task. It does not guarantee geometric reachability or collision clearance. No confirmation pop-ups. Selecting an unconfigured or blocked cell is allowed for inspection, not movement to blocked cells. Move above, Pick, Place and tool buttons remain separate manual actions.

A transfer has eight stages, shown using live task progress. Each motion waits for fresh feedback with matching XYZ/R and controller mode 5 (enabled / idle) for 0.2 s. Acknowledgment alone is not enough. This is an observed arrival criterion, not a manufacturer-certified completion guarantee. A speed-scaled timeout, prolonged lack of progress toward the target, feedback loss or error cancels the sequence, attempts to stop, and requires recovery. No new operations are queued while busy. Settings are frozen during operations. A footer speed change while busy remains pending in that browser until the robot is ready; it does not change an active transfer. The controller must acknowledge SpeedFactor before the new value is saved. Speed presets and the slider both use this path. All operation-specific speed ceilings are bounded by the main speed. Ordinary pickup and placement ceilings default to 100% to preserve v1.9.3 behavior. The browser does not cancel an active task just because you switch tabs or close the page.

## Calibration

The existing ideal 42 mm pitch formula remains active until you explicitly apply corner calibration. No existing height or offset is changed by calibration itself.

1. Select Calibration. Move the suction/tool center to the physical center of A2, J2, A5 and J5, one at a time, using known-safe manual movements and small jog increments. Do not drag a lowered tool across obstacles. Capture XY for each. You can also enter measured values manually.
2. Preview fit displays residuals in mm and measured pitches. If the geometry is inconsistent, correct reference labels/measurements. The fit is an affine least-squares mapping from column/row indices to XY, allowing small translation, rotation and skew. It does not fit Z; existing height presets remain unchanged.
3. Apply calibration when satisfied, then verify using Test saved grid (above corners). Use safe clearance. Choose Use ideal grid to discard the calibration transform; original formula values are preserved.
4. Select a cell to edit label, station role, pickup/placement heights, XY offsets and optional R. Right-click a grid cell in Operation, or click Configure, to open a quick editor with named pickup and placement presets. Select Not assigned to remove a height; Custom height displays the numeric field. Open advanced configuration for offsets and roles. The Calibration editor loads each selection automatically and retains unsaved edits in browser-session drafts; Reload saved discards the current draft. Capture current Z or XY/R only from idle fresh feedback. Set preset R only when intentionally changing the cell orientation; the old stored assembly R is not automatically forced on all cells.
5. Ctrl-click in the calibration grid for batch edits. Only explicitly changed fields are saved; mixed values remain unchanged. Copy/Paste intentionally stages the entire copied configuration, including offsets; inspect before saving. Press approach is a per-cell placement option; the Full AtomS3R placement preset sets it automatically.

## Assembly sequences

Add named sequences consisting of one or more source/destination pairs, using configured cells. Edit, save, run or delete them in the Assembly tab. All pairs are prevalidated before the first transfer. No real assembly sequence is preinstalled: actual station order and part supply must be confirmed by the operator. Sequence steps execute serially and stop on error. No sensor-based part verification or automatic inventory is implemented. Operation history is held in memory for the current server session.

## Preserved values

Robot IP 192.168.1.6; speed 79%; safe Z -50; grid pitch 42; ideal grid X row 1 = 401.19125; Y column A = -191.1925. DO2 suction, DO1 blow, 0.5 s pulse. USB index 1. XIAO address http://192.168.4.1. Assembly Z glass -150.21, Atom + glass -140.59, full pickup -122.92, full place -125.52, assembly R -50.18. Original blocked cells A1/B1/I1/J1 and H2/F2/I2/I3/I4 configurations are retained; F2 gains only the new press flag. New jog speed 10%, press speed 20%, R tolerance 2°, stop command ResetRobot(), feedback port 30004.

## Structure for editing / Codex

| Path | Responsibility |
|---|---|
| `server.py` | Flask routes, access, API orchestration |
| `robot/connection.py` | Strict TCP command/reply handling |
| `robot/feedback.py` | 1440-byte feedback packet and freshness |
| `robot/tasks.py` | Single active task, cancellation, recovery, history |
| `robot/motion.py` | Safe travel, movement completion, jogging |
| `robot/tools.py` | Suction and blow, DO confirmation |
| `workspace/store.py` | Persistent JSON and validation |
| `workspace/grid.py` | Cell coordinates, calibration, cell settings |
| `workspace/assembly.py` | Transfer and sequence planning |
| `cameras/usb.py`, `cameras/wifi.py` | Camera capture/proxy helpers |
| `static/js/` | Separate grid, calibration, camera, assembly, settings, shared state and main UI modules |
| `templates/index.html`, `static/style.css` | UI layout and appearance |
| `config.json`, `data/cells.json`, `data/sequences.json` | Saved operator settings; back these up |

## Offline tests

Run `py -m unittest discover -s tests -v`. These tests use mock feedback/commands, not hardware. v1.9.4 passed 30 offline regression tests on the original v1.9.3 fixture data, Python compilation and JavaScript syntax checks. Chromium tests used inlined HTML/CSS and bundled JavaScript with intercepted/mock fetch responses because local HTTP navigation is blocked in the build environment. The 1366×768 dashboard fit the viewport. Flask is not installed here, so real Flask HTTP integration, physical motion, camera feeds and Windows startup were not tested. The baseline grid tests assume the original saved cell configuration and may fail if run with your customized data.

Feedback layout, mode IDs, ResetRobot, DOExecute and motion completion guidance are based on the official Dobot 4-axis SDK: https://github.com/Dobot-Arm/TCP-IP-4Axis-Python (see `dobot_api.py`, `ui.py`, and README). The controller does not use or require the six-axis V3 SDK.

v2.0 is intentionally not included: the future 3D digital twin can consume `/api/state` (joints, pose, target, progress) and `/api/grid` (calibrated positions). The Fusion archive is not modified or bundled.
