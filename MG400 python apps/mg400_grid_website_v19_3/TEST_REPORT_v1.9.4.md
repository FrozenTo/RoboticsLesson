# v1.9.4 verification

- 30 offline Python regression tests: pass (22 existing + 8 new).
- JavaScript syntax and Python compilation: pass.
- Simulated 1% movement taking >30 s: completed rather than original 20 s timeout.
- Simulated stalled movement: rejected; final pose captured.
- Speed caps, acknowledged speed persistence, failed reply, busy/recovery exclusion and partial cell edits: pass.
- Chromium mock API test: quick configuration/unassign, automatic load, draft restoration, partial multi-cell edit, automatic idle speed and deferred busy speed all passed. Dashboard scrollHeight at 1366×768: 768.
- Browser used bundled scripts and mocked fetch in a local document, not a live Flask server, because browser HTTP navigation was blocked. Flask not installed. No robot connected.
- Actual calibration/configuration and sequences on the operator's PC are not known after v1.9.3 testing; this patch intentionally excludes all saved JSON files.
