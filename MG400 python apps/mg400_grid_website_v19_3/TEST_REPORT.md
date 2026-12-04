# v1.9 offline verification

- Python compileall: passed.
- JavaScript syntax checks, all 7 ES modules: passed.
- Offline Python regression suite: 11/11 passed (original grid and cells, affine calibration, transfer/sequence preflight, binary frame parsing, busy rejection, cancellation, STOP error handling, observed arrival and rotation, disconnected motion rejection, atomic settings validation).
- Chromium 1366×768: mocked API, original HTML/CSS and frontend module bodies; main operation screen document height 768 px. STOP, grid, both camera panels, transfer/manual buttons and footer all visible. Source/destination automatic selection, blocked-cell handling, busy/recovery lockout, progress, unsaved settings, cell editor/preset, offline pose clearing verified; no JS exceptions in the test.
- Not tested: actual Flask integration (Flask not installed and package installation unavailable in this environment), real MG400 feedback, motion/STOP, output commands, USB/XIAO feeds, Windows batch launch, real LAN login, actual assembly. Verify per README before use.
