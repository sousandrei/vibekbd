# vibekbd v1

A six-key USB/Bluetooth macropad built around a Seeed Studio XIAO nRF52840
Plus, ZMK, two PCBs and a printed PET-CF case.

The prototype has been flashed and produced keypresses; USB enumeration and
Studio communication have been checked. The current switchboard includes a
same-face FFC correction that still needs a physical assembly/functional trial.
Battery charging, runtime, radio range and complete case fit remain to validate.

## Project

| Source | Guide |
| --- | --- |
| [Controller](pcb/controller/controller.kicad_pro) and [switchboard](pcb/switchboard/switchboard.kicad_pro) | [PCB guide](pcb/README.md) |
| [Printed case](case/case.FCStd) | [Case guide](case/README.md) |
| [ZMK firmware](firmware/) | [Build, flash and use](firmware/README.md) |

Use the canonical source files for normal edits; Git carries revision history.
The current board pair requires a **same-face (Type A) FFC** connecting
controller pin N to switchboard pin 11−N. Earlier manufactured switchboards
have a different mapping; see the [interface table](docs/DESIGN.md#board-interface).

## Commands

```sh
task build          # Build firmware in Docker
task flash          # Build and flash one connected XIAO bootloader
task pcb:export     # Validate PCBs and generate JLCPCB ZIPs/BOM/CPL
task case:export    # Export four checked printable STLs and their ZIP
```

Generated files are in ignored `build/` and `firmware/.build/artifacts/`.
Commands do not upload designs or place orders.

[Design specifications](docs/DESIGN.md) ·
[Parts and assembly](docs/FABRICATION.md) ·
[JLCPCB ordering](docs/ORDERING.md) ·
[Development setup](docs/WORKFLOW.md)
