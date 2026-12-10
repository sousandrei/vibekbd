# Printed enclosure

[case.FCStd](case.FCStd) is the only active enclosure source. It descends from
the former V5 printed design; future edits use Git revisions rather than new
version folders. PET-CF printing is the current target. A machining variant
will be developed separately when needed.

## Export

Save the FreeCAD document, then run from the repository root:

```sh
task case:export
# Equivalent:
python3 scripts/export_case.py
```

The command uses the installed FreeCAD command-line interpreter. It opens a
temporary copy of the saved source, recomputes the native history and validates
each part. It does not save the model, use an MCP session, or capture unsaved GUI
edits. No additional Python packages are needed. Set `FREECAD_CMD` if FreeCAD's
command-line executable is not discovered automatically.

Output is generated under ignored `build/case/`:

| File | Starting print orientation |
| --- | --- |
| `top-case.stl` | Broad exterior face down |
| `bottom-case.stl` | Floor down |
| `switch-plate.stl` | Switch seating face down |
| `power-button.stl` | Exterior face down |
| `vibekbd-print-parts-stl.zip` | Exactly those four STLs, in millimetres |
| `export-checks.json` | Source/output hashes, FreeCAD version and validation |

All parts must be valid single solids and reimport as closed STL meshes.
The exporter checks mesh volumes and ZIP contents before replacing the output
directory. A failed export leaves the preceding package intact and returns an
error; do not treat that older package as a new export. Unexpected user files
in the output directory stop replacement. `--source` and `--output` overrides
are available via `python3 scripts/export_case.py --help`.

The mesh settings are 0.02 mm linear and 0.12 rad angular deflection. Printing
orientation is a starting point: inspect bridges/supports in the slicer, and
resolve the plate's 0.1 mm clip-rim relief with a suitable layer profile.
FreeCAD can vary triangle ordering between runs; matching source hashes identify
the CAD revision, while output hashes identify the exact generated files. Exports
are checked geometrically rather than required to be byte-identical.

## Current prototype

- Four-degree deck, upright walls and an overlapping case joint.
- One gasket ledge/seat seed per shell, repeated by a native MultiTransform.
- Eight 8 × 6 × 2 mm nominal foam pieces, modelled at 1.5 mm installed height.
- Seven M2×4 screws and seven CNC Kitchen M2×3 heat-set inserts; four feet.
- Integrated rear port area and a separate printed power button.

Physical print/assembly fit remains to validate. The last section review found
a **0.25 mm foam-reference overhang beyond the plate tabs**: case support is
48 mm² per pad, but plate contact is 46 mm². That reference-position correction
is still pending; this repository reorganization does not change geometry.
See [design notes](../docs/DESIGN.md) and
[assembly notes](../docs/FABRICATION.md) for the recorded dimensions and BOM.

## Reference images and models

[Assembly section](../docs/images/case/assembly-section.png) ·
[Gasket section](../docs/images/case/gasket-section.png) ·
[Screw section](../docs/images/case/screw-section.png) ·
[Case joint](../docs/images/case/joint-section.png)

Reference geometry is embedded in the FreeCAD document. Original downloads
and regenerated PCB STEP imports remain local in ignored `case/reference/`.
Attribution and provenance are in [SOURCES.md](SOURCES.md) and
[LICENSES.txt](LICENSES.txt).

Older designs and quotations are retained locally under ignored `case/archive/`.
They are not active machining alternatives and are not part of a fresh clone.
Generated STLs/ZIPs also stay out of Git; reviewed downloads can be attached to
a GitHub Release when explicitly selected for sharing. No upload is automated.
