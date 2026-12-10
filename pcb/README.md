# PCBs

| Board | KiCad project | Factory assembly |
| --- | --- | --- |
| Controller | [controller/controller.kicad_pro](controller/controller.kicad_pro) | Top, 3 parts |
| Switchboard | [switchboard/switchboard.kicad_pro](switchboard/switchboard.kicad_pro) | Bottom, 9 parts |

Keep normal edits in these canonical files and use Git for history.
The active pair requires a **same-face (Type A) FFC** mapping controller pin N
to switchboard pin 11−N. Earlier manufactured boards differ. Check the
[interface table](../docs/DESIGN.md#board-interface) before connecting or ordering.

## Export

Save both projects, then run `task pcb:export` from the repository root:

- `build/jlcpcb/controller-gerbers.zip`
- `build/jlcpcb/switchboard-gerbers.zip`
- `build/jlcpcb/assembly/`: matching factory BOM and CPL files.

The exporter checks the active pinout and electrical/manufacturing files before
publishing. It does not upload or order. See [JLC settings](../docs/ORDERING.md).

## Libraries and assembly

Both project tables resolve `footprints/vibekbd.pretty/` as library `vibekbd`;
local component models are in `models/`. Preserve the enlarged socket annular
rings and controller U1's embedded battery-wire lands/access window. Do not
refresh U1 from the unmodified upstream footprint.

The XIAO and six Kailh sockets are hand soldered; pad 27 is optional because
side pad 13 supplies GND. Parts, assembly sequence and known limitations are in
[FABRICATION.md](../docs/FABRICATION.md). Model/setup dependencies are in
[WORKFLOW.md](../docs/WORKFLOW.md).
