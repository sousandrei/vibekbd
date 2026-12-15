# Printed case

[case.FCStd](case.FCStd) is the active PET-CF enclosure source. Normal edits
stay in this file and use Git history. A machining design is not currently active.

## Export

Save the model, then run `task case:export` from the repository root.
The installed FreeCAD command-line interpreter opens a temporary copy,
recomputes native features and validates each part without saving the source.
Set `FREECAD_CMD` if the executable is not discovered automatically.

Generated files are in `build/case/`:

| File | Starting print orientation |
| --- | --- |
| `top-case.stl` | Broad exterior face down |
| `bottom-case.stl` | Floor down |
| `switch-plate.stl` | Switch seating face down |
| `power-button.stl` | Exterior face down |
| `vibekbd-print-parts-stl.zip` | Those four STLs, in millimetres |
| `export-checks.json` | Source/output hashes and validation |

A successful export requires valid single solids and reimported closed meshes.
Failure preserves the previous package; compare source hashes before using it.
Unexpected files in the managed output directory stop replacement. Source/output
overrides are available with `python3 scripts/export_case.py --help`.

Mesh deflection is 0.02 mm linear / 0.12 rad angular. Inspect supports/bridges in
the slicer; resolve the plate's 0.1 mm clip-rim relief with a suitable layer profile.

## Fit and parts

The 4° upper shell slides over four gasket supports on the lower chassis.
Each body uses a MultiTransform for the gasket seats. Edit the native features
in the bodies. The dimensions sheet records reference values.

Print the chassis floor down. The four screw seats share a single counterbore
feature. Check the slicer preview at 1.6 mm above the bed, where each Ø4.6 mm
head recess narrows to a Ø2.6 mm through-hole. The flat shoulder can sag.
Test one corner with the actual screw and check for 2 mm of protrusion above
the seat before a full print.

Use seven M2×4 screws, seven CNC Kitchen M2×3 inserts, four feet and eight
8 × 6 × 2 mm foam pads at 1.5 mm modeled installed thickness. See the
[parts list](../docs/FABRICATION.md#other-purchases) and
[design dimensions](../docs/DESIGN.md#printed-case).

**Pending:** foam references overhang the plate tabs by 0.25 mm: case support
is 48 mm² per pad, but plate contact is 46 mm². Physical print/assembly fit,
foam feel, wire/cable access and driver engagement remain to test.

The embedded controller and USB guide use the earlier module height. Check
the [controller V2 fit requirements](../docs/DESIGN.md#pcb-geometry-and-cad-reference)
before printing for the socketed board.

References are embedded in the FreeCAD document; downloaded originals are not
needed to open it. Model provenance and redistribution limitations are in
[SOURCES.md](SOURCES.md) and [LICENSES.txt](LICENSES.txt). Reference geometry
is not a dimensional guarantee. Generated downloads stay out of Git.
