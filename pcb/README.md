# PCBs

There is one active KiCad project for each board:

| Board | Project | Factory assembly side |
| --- | --- | --- |
| Controller | [controller/controller.kicad_pro](controller/controller.kicad_pro) | Top |
| Switchboard | [switchboard/switchboard.kicad_pro](switchboard/switchboard.kicad_pro) | Bottom |

The current switchboard contains the same-face FFC correction formerly called
switchboard-v2. Keep normal edits in these canonical files and use Git history.
Only create a version-named archive when I explicitly request a major revision
checkpoint. The original manufactured switchboard is retained locally as
`archive/switchboard-v1/`, ignored by Git and absent from a fresh clone.
Its committed source remains available in the main Git history.

## Cable compatibility

The active controller and switchboard use a 10-conductor, 0.5 mm-pitch,
same-face (Type A) FFC cable. In the intended installed arrangement, the
measured cable connection is **controller pin N to switchboard pin 11−N**.
The provisional purchase length is 50 mm; actual bend/access fit needs checking.

| Signal | Controller J1 | Current switchboard J1 |
| --- | ---: | ---: |
| GND | 1 | 10 |
| SR_LATCH | 2 | 9 |
| SR_CLK | 3 | 8 |
| SR_DATA | 4 | 7 |
| ROW3, unused on switchboard | 5 | 6 |
| ROW2, unused on switchboard | 6 | 5 |
| ROW1 | 7 | 4 |
| ROW0 | 8 | 3 |
| 3V3 | 9 | 2 |
| GND | 10 | 1 |

The archived original switchboard expects an opposite-face (Type B) cable
giving pin N to pin N. Do not mix that original pinout with the current cable
arrangement. With USB and battery disconnected, check end-to-end continuity,
especially 3V3 and GND, before applying power. The current corrected board
still needs a physical assembly and functional trial.

## Export

Save both projects, then run `task pcb:export` from the repository root.
`task hardware:export` remains an alias. The command uses installed KiCad and
its bundled Python; it does not depend on MCP or install packages.

It checks DRC, schematic parity, connectivity, ERC, selected footprint identities,
the expected J1 nets, manufacturing file sets, drill/profile geometry and ZIP
integrity before publishing:

- `build/jlcpcb/controller-gerbers.zip`
- `build/jlcpcb/switchboard-gerbers.zip`
- `build/jlcpcb/assembly/`: matching factory BOM and CPL CSVs.

Individual layers, drawings, logs and hash manifests stay under
`.cache/jlcpcb/`. Generated files and archives are ignored by Git. No upload or
order is automated. See [ordering](../docs/ORDERING.md) and
[fabrication notes](../docs/FABRICATION.md) before submitting an order.

## Libraries and assembly

Both projects resolve the shared `vibekbd` library from
`footprints/vibekbd.pretty/` and local models from `models/`. Preserve the
enlarged hot-swap socket annular rings. U1 on the controller contains custom
battery wire lands and an unplated access window; do not refresh it from the
unmodified upstream XIAO footprint.

JLC places 3 controller parts and 9 switchboard parts per keyboard. The XIAO
and six genuine Kailh sockets are hand soldered. Underside XIAO ground pad 27
can remain unsoldered; accessible side pad 13 supplies ground. The two short
battery wires and case clearance still require a physical assembly check.

Standard KiCad libraries and some controller model files are external
dependencies, recorded in [the workflow](../docs/WORKFLOW.md). Existing DRC
exceptions and prototype limitations are documented rather than suppressed.
