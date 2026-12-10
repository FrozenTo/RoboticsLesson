# CAD assets and exact digital twin path

## Sources supplied

- `MG 400 rakis(1).f3z`: full Fusion assembly, referenced `mg400-solidworks_asm` model. The archive contains proprietary Fusion/OGS geometry streams and embedded preview images. We used the actual full-assembly preview, but did not decode the proprietary animated assembly or verify joint hierarchy/pivots.
- `MG 400 rakis(1).md`: rig description, 7×10 Gridfinity, 42 mm pitch; proposed model→robot XY mapping is explicitly unverified. The website continues using the real calibrated 5×10 workspace.
- `lab2_2x2_grid vol2Toomas.f3z`: holder archive with named `Lab2_Glass_Input_Holder` and `lab2_2x2_gridfinity aku ja atom` references. Embedded images are included; the exact current modified battery/Atom versions should be identified in Fusion before export.
- `lab2_2x2_grid volToomas2.stl`: binary STL, 1,716 triangles, extents 83.5 × 83.5 × 7 mm. Used as `static/models/atom.stl`; its model has a centered XY origin and Z minimum 0. Initial square recess spacing 41.75 mm is a geometric candidate, not an actual robot grasp datum.

## Export the complete rig for the static viewer

Open the F3Z in Fusion. In the Browser select the root component (or choose only the fixture if you want to inspect it separately). Use Fusion's mesh export / Save as Mesh command and export a binary STL in millimeters, with a moderate mesh refinement. Then open the website's 3D View → CAD STL reference and select the exported file. This viewer uses a separate fitted camera, so no frame alignment is assumed. The original source file stays on your computer. Use a smaller mesh export if the file exceeds 50 MB. For dense meshes the preview samples triangles; this is not a manufacturing or collision-check view.

## Export individual holder meshes

Export each actual physical holder as a separate STL in mm. Preserve the 83.5 mm footprint and orient it with the agreed unrotated top-side marker facing local +Y (robot-near side in the web layout). Use +X for local right. Keep the bottom on the XY plane. Save as `static/models/glass.stl` or `static/models/battery.stl`; to replace the Atom model use `static/models/atom.stl`. On reload the viewer will use the exported mesh automatically, centering its bounding box in XY and normalizing the minimum Z to zero. A footprint outside approximately 83.5 mm ±2 mm is rejected for visualization. The loader may sample dense meshes. Holder meshes are display only; actual motion always uses the calibrated template and instance offsets.

## For exact moving links in a later revision

Export the static nest and grid separately, then individual rigid robot links and parallel-linkage members (base, rotating body, upper/lower link members, wrist/flange, tool/camera mount). Export each as a separate component mesh; retain the Fusion component occurrence transform, units, joint pivot and axis, zero angle and sign. A static export alone cannot provide these. Supply a screenshot or measured table of joints at one known controller pose and another pose for verification. Register the static rig to the physical calibrated grid using reference points, then verify the CAD tool position against actual controller XYZ/R over several poses. Only after matching these data should we replace the schematic arm with real moving CAD meshes. Collision detection is a separate engineering task.
