# vibekbd v1

A six-key Bluetooth and USB macropad, three keys wide and two tall, built around a Seeed Studio XIAO nRF52840 Plus and ZMK. Separate controller and switch PCBs keep the design reusable for larger keyboards. The KiCad projects are named `controller` and `switchboard` (outlined and electrically checked; assembly validation pending).

Status as of 2026-12-10: the controller has a **58 × 35 mm battery-support outline**, the selected battery reference and a matching Molex header. The final placement is routed and checked (0 configured DRC violations, 0 unconnected items, 0 schematic parity issues; ERC passes). The routed switchboard is 57.15 × 38.10 mm with zero configured DRC violations, unconnected items and parity issues. Both use the selected 10-contact 0.5 mm FFC connector. The controller now uses bottom solder lands and two short battery-contact wires instead of internal castellations. Both remain prototypes and have not been released for manufacture.

The only active PCB sources are `pcb/controller/` and `pcb/switchboard/`.
The current switchboard includes the **same-face (Type A) FFC correction**
previously developed as switchboard-v2. It expects controller pin N to connect
to switchboard pin 11−N. The originally manufactured switchboard used an
opposite-face cable; its local copy is archived as `pcb/archive/switchboard-v1/`
and is ignored by Git. Do not mix the two cable mappings. Verify continuity
before power; the corrected revision still needs physical assembly validation.

## Project files

- [Design decisions, BOM, progress and next steps](docs/DESIGN.md)
- [CAD handoff: PCB dimensions, mounting coordinates and STEP import](docs/DESIGN.md#cad-handoff-pcb-geometry-and-assembly-references)
- [KiCad and MCP workflow](docs/WORKFLOW.md)
- [ZMK firmware and Docker/Task build instructions](firmware/README.md)
- [Agent working instructions](AGENTS.md)
- [Fabrication and assembly notes](docs/FABRICATION.md)
- [Active PCB projects, cable mapping and export instructions](pcb/README.md)
- [KiCad project](pcb/controller/controller.kicad_pro), [schematic](pcb/controller/controller.kicad_sch), [controller PCB](pcb/controller/controller.kicad_pcb)
- [Switch-board project](pcb/switchboard/switchboard.kicad_pro), [schematic](pcb/switchboard/switchboard.kicad_sch), [PCB](pcb/switchboard/switchboard.kicad_pcb) — outlined and electrically checked; assembly validation pending
- [Printed enclosure](case/README.md), [FreeCAD source](case/case.FCStd) — the single active case design, descended from the former V5 PET-CF prototype. Older designs are archived locally and ignored; a future machined variant will be developed separately.
- Run `task case:export` for four validated STLs and `build/case/vibekbd-print-parts-stl.zip`. Generated packages stay out of Git.

## Current priorities

1. Validate the selected EEMB LP401730 150 mAh battery on its PCB support area (32 × 17.5 × 4.3 mm body; provisional 20 × 35 × 6.5 mm bay plus lead access).
2. Validate the antenna against the aluminum case, battery and upper switch PCB.
3. Trial the two short battery-contact wires through the ordinary unplated access window; carrier castellations were removed to avoid the surcharge.
4. Validate the switchboard’s case/cable/antenna fit and test ZMK on the Plus with the selected shift register.
5. Prototype assembly and measure current consumption and Bluetooth range.

The controller PCB now occupies 58 × 35 mm; the case must provide clearance around it, with walls/bosses outside the required envelopes. Battery fit and runtime remain estimates until mechanical layout and firmware measurements are complete.

## Repository layout

```text
pcb/controller/    Controller KiCad project, schematic and PCB
pcb/switchboard/   Current same-face-FFC switchboard KiCad project
pcb/footprints/    Shared project-local vibekbd.pretty library
pcb/models/        Component models actually referenced by the PCBs
pcb/archive/       Explicitly archived major revisions (ignored)
case/              Active printed enclosure source, instructions and attribution
scripts/           Project automation, including export_jlc.py
docs/              Design, workflow, fabrication, ordering and datasheets
firmware/          ZMK configuration and isolated Docker build scripts
build/             Generated case and JLCPCB packages/checks (ignored)
.cache/            Temporary recovery snapshots (ignored)
Taskfile.yml       Firmware build/flash and PCB export commands
```

Open `pcb/controller/controller.kicad_pro` or `pcb/switchboard/switchboard.kicad_pro` in the KiCad project manager. Keep future iterations in these same files and use Git for their history. Create a version-named local archive only when I explicitly request a major revision checkpoint. Each project has a small `fp-lib-table` pointing to the same `../footprints/vibekbd.pretty` library. Local component models resolve through `${KIPRJMOD}/../models/`. Keep each project's schematic, PCB and project file together.

Run `task pcb:export` to validate both saved boards and publish `controller-gerbers.zip` and `switchboard-gerbers.zip` directly under `build/jlcpcb/`. Factory BOM/CPL files are in its `assembly/` folder; individual layers, drawings and reports stay in `.cache/jlcpcb/`. `task hardware:export` remains an alias. See [ordering instructions](docs/ORDERING.md) and [fabrication notes](docs/FABRICATION.md).

Generated outputs, recovery snapshots and KiCad editor state are ignored by Git. Keep only a recent recovery snapshot; prune old local history after accepting the current state. MCP installations live outside this repository under `/Users/sousa/workspace/andrei/MCPs`: Copperpour for KiCad and `freecad-mcp` for FreeCAD. PCB exports use KiCad’s bundled Python directly; no MCP environment is required. KiCad 10 standard libraries and the controller's personal 3D models are external dependencies documented in [the workflow](docs/WORKFLOW.md).

The enclosure has one active source, `case/case.FCStd`. Earlier versions and CNC quotations are retained locally under ignored `case/archive/`; reference downloads stay in ignored `case/reference/`. Save the source before exporting. A machining-specific design is deferred.

The repository is local; no remote, upload or manufacturing release is implied. Commit hardware source and documentation together when a design decision changes.

## Firmware build

The six-key ZMK prototype builds successfully with the pinned Docker toolchain:

```sh
task build
```

The firmware is written to `firmware/.build/artifacts/vibekbd-v1.uf2`. Downloads and build outputs are ignored by Git. See [firmware instructions](firmware/README.md) for the test keymap, pin mapping and hardware validation still needed.

To flash, connect the XIAO with a USB data cable, double-press its reset button to open the UF2 bootloader drive, then run `task flash`. See the [flashing instructions](firmware/README.md#flashing-the-xiao) for target checks and first-use validation.
