# Development workflow

## Tools

- KiCad 10; PCB export uses `kicad-cli` and KiCad's bundled Python/`pcbnew`.
- FreeCAD for the case; the exporter discovers its command-line executable.
- Docker with Compose, Task and host Python 3 for firmware/build helpers.
- Copperpour for optional KiCad MCP access; `freecad-mcp` plus the FreeCAD
  addon for live CAD. MCP is not required for either export command.

MCP installations are external to this repository. Inspect the machine's
configuration rather than copying personal paths into a fresh setup.
`KICAD_PYTHON` and `KICAD_CLI` override PCB export executables; defaults are the
macOS KiCad app bundle. `FREECAD_CMD` overrides case executable discovery.
Additional dependency installations need approval.

## Sources and edits

Use `pcb/controller/`, `pcb/switchboard/` and `case/case.FCStd` as canonical
sources; normal iterations use Git. Keep libraries/models in the shared PCB
folders. Save source files before exporting; exports read disk and do not
capture unsaved GUI edits. Never reload over an editor's unsaved changes.

For live PCB edits, inspect the open board and snapshot it before substantial
changes. Prefer MCP/IPC and grouped undo; reconcile any offline candidate with
live state before replacing files. Keep only a recent local recovery copy.
Keep controller V2 U1 assigned to the project-local socketed footprint and
symbol. Preserve antenna exclusion, ground connectivity and pin mappings.

## Models

Project-local battery/FFC/socket models are in `pcb/models/`; provenance is in
[SOURCES.txt](../pcb/models/SOURCES.txt). The controller's XIAO preview uses
`pcb/models/local/XIAO-nRF52840 v15.step`, which Git ignores. On a new machine,
extract that file from the [Seeed XIAO 3D archive](https://files.seeedstudio.com/wiki/XIAO-BLE/seeed-studio-xiao-nrf52840-3d-model.zip)
into that folder. It is an older nRF52840 reference model for visualization.
For the sockets, round pins and spring contact, place the
[Mill-Max socket STEP](https://gitlab.com/lpgalaxy/zaphod-ecbrox/-/blob/8ea4a1f1a7013afff93246b0122d871d2f3214b0/pcb/3dmodels/mill-max-315-13-107-41-003000.STEP)
in the same folder and run `scripts/make_controller_hardware_step.py` with
FreeCAD's Python. This creates the ignored controller connector assembly.
The switch model `SW_SPDT_CK_JS102011SAQN.step` still has a machine-specific
path. Resolve it before relying on populated 3D views.

For case modeling, import populated PCB **STEP** exports and place them in the
assembly deliberately; STEP preserves geometry better than a display mesh.
Use the [PCB coordinate reference](DESIGN.md#pcb-geometry-and-cad-reference).
Embedded case-model provenance and redistribution limitations are in
[case/SOURCES.md](../case/SOURCES.md).

## Build and export

```sh
task build          # One-off Docker firmware build; dependencies/output are cached
task flash          # Builds, then writes one identified XIAO UF2 bootloader
task pcb:export     # Validates saved boards; publishes build/jlcpcb/
task case:export    # Recomputes a copy; publishes build/case/
```

`task firmware:build`, `task firmware:flash` and `task hardware:export` are aliases.
PCB raw layers/reports stay in `.cache/jlcpcb/`; case meshes/checks in `build/case/`;
firmware artifacts in `firmware/.build/artifacts/`. These are generated, not source.
A failed case export preserves the previous package; PCB publication occurs only
after both boards validate. Compare source hashes before using older outputs.

After PCB edits, refill zones and check DRC, connectivity, schematic parity and
ERC using actual project settings. Keep existing exceptions documented in
[FABRICATION.md](FABRICATION.md); do not suppress new failures.

```sh
python3 -m unittest discover -s firmware/tests -v
python3 -m unittest discover -s scripts/tests -v
git diff --check
```

Review generated geometry and assembly placement in addition to automated
checks. Keep code/design changes in conventional commits, generated outputs
out of Git, and third-party attribution intact. Uploads/orders require an
explicit instruction; none of these commands releases hardware automatically.
