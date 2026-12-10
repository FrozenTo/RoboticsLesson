# MG400 Studio v2.0.5 — Live operation viewer

Apply to an existing v2.0.4 installation. Stop server while stationary, back up folder, extract into existing app directory, restart, Ctrl+F5. No new dependencies; already-installed Three.js and CAD meshes are reused.

- The Operation tab now shows the live 3D workspace under Operation Progress. Expand opens the original 3D tab; both use a single viewer/canvas and existing telemetry polling. Operation always switches to live workspace rather than imported CAD reference. Controls, cameras, and STOP remain in their original locations. A smaller screen may require scrolling.
- The dark vertical tool extension starts at the estimated J4 flange and ends at the height of the measured blue TCP marker, preserving flange X/Y. If the measured height is not below the flange, or feedback/joint animation is unavailable, the extension is hidden. It is an illustration, not calibrated suction geometry; it cannot establish collision clearance or actual tool direction.
- The 2D grid selection is reflected in the viewer, and vice versa. Canvas fallback also works in Operation.
- No Python/backend, motion, holder, calibration, configuration, or data file changes.

Tests: all 60 existing Python regression tests passed; JS syntax checks passed; existing CAD pivot checks and added vertical-extension tests passed. Chromium browser test using mocked GET API responses and Canvas fallback verified live telemetry, one shared canvas, Expand/return, reset from CAD to live and other tabs, and no movement POSTs. Network navigation was restricted; Three.js library unavailable in the test environment, so actual WebGL rendering of the extension and embedded CAD view must be checked on the user's existing installation. No physical robot test.
