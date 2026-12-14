# PCBs

| Board | KiCad project | Factory assembly |
| --- | --- | --- |
| Controller V2 | [controller/controller.kicad_pro](controller/controller.kicad_pro) | Top, 3 parts |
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
local component models are in `models/`. The controller also uses the local
socketed U1 symbol in `symbols/vibekbd.kicad_sym`. Preserve the enlarged MX
socket annular rings, the controller's U1 socket pitch and spring-contact position.

The controller sockets, spring contact, XIAO pins and six Kailh sockets are
hand soldered. The XIAO plugs in and receives ground at side pin 13.
Parts, assembly sequence and known limitations are in
[FABRICATION.md](../docs/FABRICATION.md). Model/setup dependencies are in
[WORKFLOW.md](../docs/WORKFLOW.md).
