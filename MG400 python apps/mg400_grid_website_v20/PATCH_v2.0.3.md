# MG400 Studio v2.0.3 — independent tile calibration

Apply to v2.0.2 with the server stopped. Back up the folder first. This ZIP does not replace config.json, data/cells.json, data/holders.json or data/sequences.json. Start normally and refresh the browser (Ctrl+F5).

## Quick start for the current rig

1. Calibration → Load recent 7 measurements. This fills the draft only, selecting Four tiles. The values come from the Dec 6 measurement discussion; E3 is the rounded average of the seven readings. Reuse them only if the physical setup and measurement tool have not changed.
2. Manually measure F4 with the centered 1×1 calibration holder, using the same measurement height and orientation as the other points. Capture XY in the F4 row. No assumed F4 coordinate is provided. If F4 already contains an older reading, replace it unless it was measured in this same setup.
3. Preview fit; inspect the pitch and rotation for each tile. Apply calibration activates the fit and saves it to config.json. Verify independent cells at low speed with tool clearance and an accessible physical E-stop before lowering onto components. Test saved reference points moves above the saved eight points, not the draft. It does not check physical centering automatically.
4. Test D3, G3, E2 and a point in the near-right tile not used for fitting. New holder targets can be checked separately. Two-point fits match their reference points exactly by construction; zero fitting error is not proof of accurate physical positioning.

## Coordinate model

Assumed physical mapping: E/F and rows 3/4 are tile seams. Confirm it against the real rig before using this mode. Website row 1 is farthest from the robot.

- Near-left white: A5, E4
- Near-right black: J5, F4
- Far-left black: A2, E3
- Far-right white: J2, F3

Each tile uses a two-point similarity transformation (translation, rotation, uniform scale). It cannot correct independent axis scaling, skew, warp or within-tile errors. Row 1 is extrapolated from rows 2/3. Existing blocked cells remain blocked.

The global four-point fit remains a separate saved configuration. To switch back, choose Global, Load saved points, Preview, Apply. Applying tile mode preserves the global fit and vice versa. The ideal-grid reset retains its previous behavior of clearing the global fit; the saved tile fit is retained. The currently active calibration does not change until Apply or reset.

A rigid 2×2 holder uses the mean of its four nominal foot locations and a best-fit orthonormal orientation in tile mode, including across seams. It is not independently stretched per pocket. Existing template/instance corrections remain in place. A spanning holder may seat differently from the best fit; a note is displayed in the coordinate preview. Verify actual placement alignment at low speed.

The mandatory verification checkbox and striped pending status are removed. A saved holder template's valid pickup and placement heights are active immediately, including layouts saved in older versions. The old verified JSON field is retained for compatibility but ignored as a gate. Saved layouts, overlap checks, blocked cells, missing heights, speed limits, task cancellation, recovery and movement completion are otherwise unchanged. The shared cell/holder editor is retained. Uncovered legacy assignments are still inactive by default in production holder mode, unless explicitly enabled. The calibration holder remains non-production.

## Offline test results

60/60 unit tests passed (52 previous, including 3 updated expectations for removal of the verification gate, and 8 new tile tests). Python and JavaScript syntax checks passed. Mocked browser checks exercised prefill, missing-reference validation, applying tile and global calibration, loading saved points, shared holder editor and automatic saved assignments; no robot movement POSTs were made. Full Flask HTTP integration (Flask unavailable here) and physical testing remain unverified. F4 was synthetic in offline tests only; it is not included in the shipped measurements. Further per-cell grid calibration, optional third reference points and graphical error maps are not implemented in this patch.
