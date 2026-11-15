# KiCad and MCP workflow

## Local environment

The design currently runs in KiCad 10.0.8 on macOS Apple Silicon. The board editor has live IPC enabled. Prefer MCP for edits; guide the user for UI work.

| Item | Location |
| --- | --- |
| Project root | `/Users/sousa/workspace/andrei/kbd` |
| Hardware project | `/Users/sousa/workspace/andrei/kbd/hardware` |
| MCP server checkout | `/Users/sousa/workspace/andrei/kbd/KiCAD-MCP-Server` |
| Bun | `/opt/homebrew/bin/bun` |
| Existing Python environment | `/Users/sousa/workspace/andrei/kbd/KiCAD-MCP-Server/.venv/bin/python` |
| KiCad CLI | `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` |
| Personal 3D models | `/Users/sousa/Library/KiCAD/3dmodels` |

The MCP environment was created using `uv` with KiCad's bundled Python/system packages. It includes `kipy`, `pcbnew`, `sexpdata`, PyMuPDF and Pillow. Reuse it; do not install globally. Additional dependencies need user approval.

The registered local server uses Bun with `dist/index.js`, working directory at the server checkout, and these environment values:

```text
KICAD_PYTHON=/Users/sousa/workspace/andrei/kbd/KiCAD-MCP-Server/.venv/bin/python
PYTHONPATH=/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/lib/python3.9/site-packages
KICAD_AUTO_LAUNCH=false
KICAD_MCP_TOOLBOXES=core
LOG_LEVEL=warn
```

The server was initially configured for the desktop client and successfully used after restart. Treat client configuration as machine-specific; inspect it rather than replacing it wholesale.

## Editing the active board

1. Get live board information and component positions through MCP. An MCP project-info response saying no project is loaded does not necessarily mean the live IPC board is unavailable.
2. Capture the full live board, including unsaved edits, before substantial work. Copy the relevant `.kicad_pro` and `.kicad_sch` too.
3. Prepare a routing candidate when useful and validate it separately. Check that the live board has not changed before applying it.
4. Apply changes through MCP. If a needed operation is missing, use KiCad's IPC API and explain the fallback. No UI clicking is needed for routine routing.
5. Refill copper zones, save the live board, and validate the saved result. Do not overwrite externally changed files blindly.

Some server toolboxes are loaded dynamically. The client may not expose their newly loaded tools until reconnecting. An MCP SDK client using the existing local Bun installation has been used to call those tools. This is still MCP; do not install another server to work around tool visibility.

Direct IPC is available from the existing environment:

```python
from kipy import KiCad
board = KiCad().get_board()
live_pcb_text = board.get_as_string()
# Inspect first; make targeted edits with undo commits where possible.
# board.refill_zones()
# board.save()
```

A local socket permission failure may require execution permission from the host. Do not interpret a permission failure as a reason to change KiCad settings or discard the live board.

For offline `pcbnew` work, avoid removing tracks with the problematic SWIG `board.Remove()` path observed in this environment. Filtering selected PCB expressions with `sexpdata` into a temporary candidate and then loading that candidate worked. Never use such a candidate to replace current user changes without comparing live state first.

## Validation command

Run from the project root using an output path outside the fabrication inputs:

```sh
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb drc \
  --format json --schematic-parity --refill-zones \
  --output /private/tmp/kbd-drc.json \
  /Users/sousa/workspace/andrei/kbd/hardware/controller.kicad_pcb
```

Inspect `violations`, `unconnected_items`, and `schematic_parity` in the JSON. Avoid `--save-board` for a read-only CLI check. Preserve project rule settings and inspect exclusions; a clean configured report does not establish mechanical or fabrication acceptance.

Generated DRC/ERC JSON, measurements and validation images are local outputs;
`docs/validation/` is ignored by Git. Keep reviewed results and design decisions
in DESIGN.md and FABRICATION_NOTES.txt rather than versioning generated reports.
Version the editable KiCad/FreeCAD files and models actually referenced by them.
Downloaded CAD originals and regenerated PCB STEP exports stay local under
the ignored `case/reference/` directory; imported reference shapes are embedded
in `case/case.FCStd`.

CLI SVG exports and 3D renders can check the layout without UI control. Export/render temporary candidates separately. Keep the user's `.kicad_pcb` as the final saved board, not a plot or model preview file.

## Reading KiCad views

- Red normally represents front copper (`F.Cu`); blue represents back copper (`B.Cu`). Both can be visible at once without the board view being flipped.
- A large blue area can be the bottom GND plane. Hatched boundaries can indicate a zone or keepout, depending on the layer/display settings.
- Courtyards and other graphics may appear pink/purple. They are editor layers, not physical PCB colors.
- `Edge.Cuts` defines manufactured board edges and cutouts. Silkscreen is printed ink; fabrication drawings are documentation geometry.
- Moving a symbol or its labels in the schematic does not directly move the PCB component. Updating the PCB transfers connectivity and assigned footprints; check the change preview carefully for the customized U1.
- Reference fields identify components (`U1`, `J1`, `SW1`); descriptive names belong in Value fields. Using `BATTERY_PLUG` as a reference previously caused annotation errors.

## Models

The selected switch model is:

```text
/Users/sousa/Library/KiCAD/3dmodels/SW_SPDT_CK_JS102011SAQN.step
```

It is normalized for scale 1, zero rotation and zero offset. The WRL alternative and conversion metadata are stored beside it. Conversion used an approved temporary `uv` environment with CadQuery's OpenCascade bindings; this is not a permanent project dependency.

The legacy XIAO model is:

```text
/Users/sousa/Library/KiCAD/3dmodels/XIAO-nRF52840 v15.step
```

Its existing alignment uses offset `(-1.778, -6.096, 0.381)` mm and rotation `(-90, 0, 0)` degrees. Preserve the board's actual settings if they change. Only the intended module variant should be visible; overlapping alternative models can make the viewer misleading.

Do not propagate board-specific pad/window changes back to global libraries. If a future reusable library is wanted, create it deliberately as a separate task. Package models project-locally before sharing if portability is needed.

## Git repository

The root repository tracks `hardware/` and `docs/`. The former inner `kbd/` directory was renamed to `hardware/`; both KiCad projects and their shared assets moved together without changing hardware file contents. Historical validation reports retain the original paths as evidence of the checked revision.

The old `hardware/.history/` repository and `hardware/backups/` snapshots were deleted at the user's request after Git initialization. Git tracks the current design and future commits; earlier uncommitted design stages are no longer retained. Future safety snapshots and the separate `KiCAD-MCP-Server/` checkout remain ignored. Do not add them as embedded repositories or submodules. Generated fabrication review exports are ignored and were removed from the working tree; regenerate them for final review and deliberately archive approved manufacturing releases.

After the directory move, both boards passed CLI DRC with zone refill and schematic parity: zero configured violations, unconnected items and parity issues. Reports: controller (local report) and switchboard (local report). All 213 files in the hardware directory were verified byte-for-byte unchanged by the move; the fabrication output hashes matched their manifest at that check, before the generated exports were removed during cleanup.
