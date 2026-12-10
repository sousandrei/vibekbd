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

The case has a 4° deck, upright walls, an overlapping joint, integrated rear
ports and a separate power button. Native features remain editable; each shell
uses one ledge/seat seed repeated with a MultiTransform.

Use seven M2×4 screws, seven CNC Kitchen M2×3 inserts, four feet and eight
8 × 6 × 2 mm foam pads at 1.5 mm modeled installed thickness. See the
[parts list](../docs/FABRICATION.md#other-purchases) and
[design dimensions](../docs/DESIGN.md#printed-case).

**Pending:** foam references overhang the plate tabs by 0.25 mm: case support
is 48 mm² per pad, but plate contact is 46 mm². Physical print/assembly fit,
foam feel, wire/cable access and driver engagement remain to test.

[Assembly section](../docs/images/case/assembly-section.png) ·
[Gasket section](../docs/images/case/gasket-section.png) ·
[Screw section](../docs/images/case/screw-section.png) ·
[Case joint](../docs/images/case/joint-section.png)

References are embedded in the FreeCAD document; downloaded originals are not
needed to open it. Model provenance and redistribution limitations are in
[SOURCES.md](SOURCES.md) and [LICENSES.txt](LICENSES.txt). Reference geometry
is not a dimensional guarantee. Generated downloads stay out of Git.
