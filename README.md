# vibekbd v1

A six-key Bluetooth and USB macropad, three keys wide and two tall, built around a Seeed Studio XIAO nRF52840 Plus and ZMK. Separate controller and switch PCBs keep the design reusable for larger keyboards. The KiCad projects are named `controller` and `switchboard` (outlined and electrically checked; assembly validation pending).

Status as of 2026-11-15: the controller has a **58 × 35 mm battery-support outline**, the selected battery reference and a matching Molex header. The final user placement is routed and checked (0 configured DRC violations, 0 unconnected items, 0 schematic parity issues; ERC passes). The routed switchboard is 57.15 × 38.10 mm with zero configured DRC violations, unconnected items and parity issues. Both use the selected 10-contact 0.5 mm FFC connector. Both remain prototypes and have not been released for manufacture.

## Project files

- [Design decisions, BOM, progress and next steps](docs/DESIGN.md)
- [CAD handoff: PCB dimensions, mounting coordinates and STEP import](docs/DESIGN.md#cad-handoff-pcb-geometry-and-assembly-references)
- [KiCad and MCP workflow](docs/WORKFLOW.md)
- [ZMK firmware and Docker/Task build instructions](firmware/README.md)
- [Agent working instructions](AGENTS.md)
- [Fabrication and assembly notes](hardware/FABRICATION_NOTES.txt)
- [KiCad project](hardware/controller.kicad_pro), [schematic](hardware/controller.kicad_sch), [controller PCB](hardware/controller.kicad_pcb)
- [Switch-board project](hardware/switchboard.kicad_pro), [schematic](hardware/switchboard.kicad_sch), [PCB](hardware/switchboard.kicad_pcb) — outlined and electrically checked; assembly validation pending
- [Case v1](case/v1/case-v1.FCStd): preserved printing candidate.
- [Case v2](case/v2/case-v2.FCStd): machined shells with a flat isolated joint.
- [Case v3](case/v3/case-v3.FCStd): overlapping skirt concealing the internal gasket joint.
- [Case v4](case/v4/case-v4.FCStd): angled body and exterior styling study, with the same feet.
- `KiCAD-MCP-Server/`: local tooling checkout, separate from the keyboard design.

## Current priorities

1. Validate the selected EEMB LP401730 150 mAh battery on its PCB support area (32 × 17.5 × 4.3 mm body; provisional 20 × 35 × 6.5 mm bay plus lead access).
2. Validate the antenna against the aluminum case, battery and upper switch PCB.
3. Resolve JLCPCB support for the internal castellated battery window before ordering.
4. Validate the switchboard’s case/cable/antenna fit and test ZMK on the Plus with the selected shift register.
5. Prototype assembly and measure current consumption and Bluetooth range.

The controller PCB now occupies 58 × 35 mm; the case must provide clearance around it, with walls/bosses outside the required envelopes. Battery fit and runtime remain estimates until mechanical layout and firmware measurements are complete.

## Repository layout

```text
hardware/          Controller and switchboard KiCad projects, local footprints/models
docs/              Design decisions, workflow, datasheets and validation evidence
firmware/          ZMK configuration and isolated Docker build scripts
Taskfile.yml       Firmware setup/build commands
```

Open `hardware/controller.kicad_pro` or `hardware/switchboard.kicad_pro` in the KiCad project manager. Keep each project's schematic, PCB and project file together. The shared footprint table uses `${KIPRJMOD}`, so it continues to work after moving this repository.

Generated fabrication review exports are not tracked; regenerate them from the current PCB before manufacturing review. Local snapshots in `hardware/backups/`, KiCad editor preferences/lock files, and the separate `KiCAD-MCP-Server/` checkout are ignored by Git. The old backup and `.history` snapshots were deleted after Git initialization; future safety snapshots remain ignored. KiCad 10 standard libraries and the controller's personal 3D models are external dependencies documented in [the workflow](docs/WORKFLOW.md); a fresh clone needs those dependencies for the same library checks and 3D views.

The repository is local; no remote, upload or manufacturing release is implied. Commit hardware source and documentation together when a design decision changes.

## Firmware build

The six-key ZMK prototype builds successfully with the pinned Docker toolchain:

```sh
task build
```

The firmware is written to `firmware/.build/artifacts/vibekbd-v1.uf2`. Downloads and build outputs are ignored by Git. See [firmware instructions](firmware/README.md) for the test keymap, pin mapping and hardware validation still needed.

To flash, connect the XIAO with a USB data cable, double-press its reset button to open the UF2 bootloader drive, then run `task flash`. See the [flashing instructions](firmware/README.md#flashing-the-xiao) for target checks and first-use validation.
