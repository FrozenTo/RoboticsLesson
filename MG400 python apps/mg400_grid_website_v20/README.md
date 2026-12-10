# MG400 Studio v2.0 — holder workspace + 3D preview

## Upgrade from your working v1.9.4

1. With the robot stationary, stop the old Python server. Copy the complete working v1.9.4 directory to a new directory (for example `mg400_grid_website_v20`).
2. Extract this upgrade ZIP **into the copied directory**, replacing files. The archive intentionally contains no `config.json`, `data/cells.json`, `data/sequences.json`, or `data/holders.json`. Keep the copies of your existing data. The ZIP is not a standalone fresh install without your config/data.
3. Run `START_WEBSITE.bat` and hard refresh the browser (Ctrl+F5). Version should read v2.0. No extra Python dependencies are required. The existing LAN/VPN authentication is unchanged; viewer/operator separation is deferred.
4. First verify ordinary Move above and previous settings using a clear workspace at low speed. Hardware emergency stop must be accessible. Software STOP is not a certified safety stop.

## Layout

- Before adding any holders, your individual-cell workflow remains unchanged. The first new holder switches to holder-only mode: previous cell data is preserved, but uncovered cells no longer inherit old pick/place assignments. The checkbox **Use legacy individual-cell assignments outside holders** enables mixed mode if you deliberately want it. Removing a holder does not silently re-enable old assignments in holder-only mode.
- Pick a library type and click the **lower-left** cell of its 2×2 footprint; alternatively drag the library item onto that anchor. Select an existing holder to move, rotate, duplicate, or remove it. Dragging an existing holder retains the grab offset. The blocked cells remain blocked even if a holder physically covers one. Out-of-grid placement and overlapping holders are rejected.
- Editing is a draft. Save layout to commit, discard to revert. During unsaved changes the browser disables normal motion controls; the current saved server layout is unchanged. Editing a layout sends no robot movement. Saving is rejected during an active operation. Layout data is saved in `data/holders.json`, with a revision check for concurrent edits.
- **Extraction slots** on opposite sides of Atom and Battery holders rotate with the holder. The small triangle identifies the application's reference orientation; mark the same side on the real holder if necessary. The slots are schematic, not exact measured geometry. Pocket IDs TL/TR/BL/BR identify the unrotated holder; when rotated they move with it. The top of the website grid is the robot-near side (larger number).
- The 10×5 operational grid and existing four-point XY calibration remain the source of truth. No CAD coordinate is used directly to move the physical arm.

## Set up the three templates once

Defaults are *candidates*, not physically verified targets. Atom pocket centers start at ±20.875 mm from the holder center (from the supplied 83.5 × 83.5 mm modified STL). Glass and Battery initially use nominal ±21 mm; exact pocket centers and heights must be checked on the actual holders. Atom and Battery's visible extraction slots follow the user's description, not verified CAD cuts. The supplied combined-holder archive preview may be a different variant.

| Template | Candidate pickup | Candidate placement |
|---|---|---|
| Glass | Glass | Glass |
| Atom | Atom + glass | Glass |
| Battery | Full AtomS3R pickup | Full AtomS3R press placement |

These named presets resolve dynamically from the saved Settings values (including your new glass Z). Set a custom height or Not assigned if appropriate. Battery has the existing slow press approach enabled by default; operation speed ceilings from v1.9.4 still apply. The actual glass-on-Atom and Atom-on-battery receiving heights must be verified separately; do not assume storage and assembly heights match.

1. Place a physical holder and its matching virtual holder with the same orientation. Save layout. Initially its template is unverified, so pickup/placement is unavailable. Above movement uses the nominal cell center until the template is verified.
2. Go to Calibration, jog at low speed to the real pickup/placement point (or use DobotStudio). Return to Layout and select the corresponding holder. Expand **Local pocket centers**. Choose the unrotated pocket ID and Pickup or Placement, then click **Capture current XY**. The app converts measured robot XY into holder-local coordinates using your fitted grid axes and holder rotation. Capture as template to update all holders of that type, or as instance to adjust only this one. For Z, choose a named preset or capture current Z as a custom value. Save drafts before jogging via the app again. Repeat as needed. If pickup and placement centers are identical, copy pickup XY to placement XY with the dedicated button.
3. Verify all four pocket centers and receiving heights physically, at low speed with clear clearance. Check the template verification box and save. This is a one-time operator confirmation, not a sensor measurement or guarantee of safety. Any template coordinate/preset edits clear it. If you change a global height later, the template uses the updated setting; recheck it physically. Moving or rotating a holder recalculates its points; confirm real and virtual placement match before running.
4. Fine corrections can be added per holder and per pocket. Existing per-cell legacy corrections are retained but are not applied to holder-managed targets. Grid calibration still uses nominal cell centers, not holder pockets.
5. The Operation grid now selects individual holder pockets. Both manual operations and sequences use the action-specific resolved pickup or placement XY, not just nominal cell centers. The existing movement routing, feedback, STOP and recovery modules are unchanged. The grid-alignment test uses nominal reference centers.

## Assembly editor

Copy icon duplicates one transfer below it. Select multiple lines with the checkboxes, then Duplicate selected. Drag the handle or use up/down buttons to reorder; reverse swaps source and destination; Duplicate on a saved sequence copies it to the editor under a new name. Existing 50-transfer limit is unchanged. Sequences remain **cell-addressed**: after moving physical holders, review all saved sequences, especially when another holder is placed at an existing address. Invalid or unconfigured cells are rejected before execution.

## 3D View

- Orbit, zoom, top view, reset; click a pocket/cell to select it in Operation. This does not start a motion. The 3D workspace uses saved holder layout, fitted XY, and actual XYZ/R feedback. Joint angles are displayed numerically. The blue TCP marker is based on measured feedback; its vertical display datum is adjustable and visual-only. The robot links/fixture are schematic rather than an exact animated CAD model. It is not a collision simulator.
- The supplied modified Atom STL is actually rendered. Glass and Battery use schematic solids until matching mesh exports are available. The included reference images are taken from the provided CAD archives and Atom STL. See `CAD_EXPORT.md` for exact model export and drop-in instructions.
- **CAD STL reference** mode can open a local binary or ASCII STL (up to 50 MB) for independent inspection, with orbit/zoom. Large models use a sampled triangle preview. The static model is not registered to live coordinates and does not influence movement. No file is uploaded to the server.
- The full F3Z archive has 7×10 physical CAD geometry and a different numbering/frame convention from the current 5×10 live grid. Exact articulated link animation requires verified mesh exports, pivots, joint offsets and transforms. Do not equate the schematic arm with its actual physical envelope.

## Test status

42 offline Python tests (30 existing + 12 holder tests) passed. Browser checks ran with injected mocked API responses and real frontend modules, not a live robot or Flask HTTP server. Full live Flask integration and physical MG400 tests are still required. See `TEST_REPORT_v2.md`. For older controls/settings, see `README_v19_4.md`.
