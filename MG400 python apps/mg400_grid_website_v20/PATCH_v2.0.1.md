# MG400 Studio v2.0.1 — calibration reference

Apply to an existing v2.0 installation. Stop server while stationary, back up the folder, extract into it, replace files, restart and hard refresh (Ctrl+F5). No JSON data is included or overwritten.

## Use the 1 × 1 calibration holder

1. In Layout, choose Calibration and click a free reference cell (A2, J2, A5, J5). Save layout. Place the physical calibration holder at that same cell. The fixture is centered, and no pickup/place is assigned.
2. Select the holder, click Open manual jog, then manually align the tool with the recess center using the smallest appropriate jog increment. Keep clearance, low speed and the physical emergency stop accessible.
3. Return to Layout and select the calibration holder if necessary. Capture calibration point records the idle feedback XY in the matching corner's fields and opens Calibration. It never commands motion or applies calibration automatically. The normal Capture XY buttons are also available.
4. Move the physical holder and its virtual counterpart to the next reference, save layout, and repeat. When all four points have been newly measured, preview and apply as usual. The capture fields are drafts until Apply calibration is clicked. Check the fit and verify physical alignment above the grid. Remove the virtual reference and the physical holder when finished, then save layout. In legacy mode, preexisting individual cell assignments become visible again when the reference is removed; check the real layout before running.

The calibration reference is a separate holder type, not a production template. It has a fixed center, no rotation or corrections, and does not change legacy mode by itself. Move above remains available for reachable cells; normal pickup/placement and transfers are disallowed on the reference. Existing production templates, saved holders, calibration, cells, speed and sequences retain their current data format. Reference holders may occupy any single free cell; the dedicated capture action is available only for the four supported grid references. The 3D view loads the supplied 41.5 × 41.5 × 7 mm STL (9136 triangles). The crosshair in the 2D icon is an annotation, not a feature of the physical part.

## Verification

48 offline Python tests (42 existing + 6 new) passed. JavaScript syntax checked. Chromium with mocked APIs verified adding, saving, moving, capture-to-corner fields, 3D rendering, legacy mode preservation, disabled pickup/place and no movement commands during editing/capture. Flask integration and physical robot testing were not performed. No motion/recovery modules were changed.
