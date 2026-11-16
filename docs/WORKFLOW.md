# KiCad and MCP workflow

## Local environment

The design currently runs in KiCad 10.0.8 on macOS Apple Silicon. The board editor has live IPC enabled. Prefer MCP for edits; guide me through UI work.

| Item | Location |
| --- | --- |
| Project root | `/Users/sousa/workspace/andrei/kbd` |
| Controller project | `/Users/sousa/workspace/andrei/kbd/pcb/controller` |
| Switchboard project | `/Users/sousa/workspace/andrei/kbd/pcb/switchboard` |
| Shared footprint library | `/Users/sousa/workspace/andrei/kbd/pcb/footprints/vibekbd.pretty` |
| Local PCB models | `/Users/sousa/workspace/andrei/kbd/pcb/models` |
| MCP server checkout | `/Users/sousa/workspace/andrei/kbd/KiCAD-MCP-Server` |
| Bun | `/opt/homebrew/bin/bun` |
| Existing Python environment | `/Users/sousa/workspace/andrei/kbd/KiCAD-MCP-Server/.venv/bin/python` |
| KiCad CLI | `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` |
| Personal 3D models | `/Users/sousa/Library/KiCAD/3dmodels` |

The MCP environment was created using `uv` with KiCad's bundled Python/system packages. It includes `kipy`, `pcbnew`, `sexpdata`, PyMuPDF and Pillow. Reuse it; do not install globally. Additional dependencies need my approval.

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

For offline `pcbnew` work, avoid removing tracks with the problematic SWIG `board.Remove()` path observed in this environment. Filtering selected PCB expressions with `sexpdata` into a temporary candidate and then loading that candidate worked. Never use such a candidate to replace my current changes without comparing live state first.

## Validation command

### JLCPCB package export

Run `task pcb:export` from the repository root after saving the hardware
projects. It uses the existing `KiCAD-MCP-Server/.venv` with KiCad's `pcbnew`
module and the installed KiCad CLI; no dependencies are installed. The script
is [scripts/export_jlc.py](../scripts/export_jlc.py), with exact reviewed
factory part mappings and explicit manual-install exclusions. A changed
population, footprint, board size or failed electrical check stops the export.

Each run publishes only two fabrication ZIPs directly in `build/jlcpcb/`:
`controller-gerbers.zip` and `switchboard-gerbers.zip`. The four assembly
BOM/CPL CSVs are in `build/jlcpcb/assembly/`; JLC needs these for component
placement, but a bare-PCB order only needs the two ZIPs. The previous public
package is replaced after both exports pass validation.

Raw Gerbers/drills, assembly drawings, logs, reports and the source/output
hash manifest remain in `.cache/jlcpcb/<timestamp>/`. Only the latest cache
is kept. Order settings and pending placement/engineering review are in
`docs/ORDERING.md`; do not upload the cache directory as a fabrication ZIP.

Source PCB/schematic/project files are not modified. Temporary export copies
use the bottom-left outline corner as the shared Gerber/drill/CPL origin and
omit stencil paste on manually installed footprints. Native KiCad CPL rotations
and footprint origins are retained; inspect alignment, polarity and any pickup
offsets in JLC's assembly preview. No upload, panelization, order or fabrication
approval is automated.

Run from the project root using an output path outside the fabrication inputs:

```sh
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb drc \
  --format json --schematic-parity --refill-zones \
  --output /private/tmp/kbd-drc.json \
  /Users/sousa/workspace/andrei/kbd/pcb/controller/controller.kicad_pcb
```

Inspect `violations`, `unconnected_items`, and `schematic_parity` in the JSON. Avoid `--save-board` for a read-only CLI check. Preserve project rule settings and inspect exclusions; a clean configured report does not establish mechanical or fabrication acceptance.

Generated DRC/ERC JSON, measurements and validation images are local outputs;
`build/checks/legacy/` is ignored by Git. Keep reviewed results and design decisions
in DESIGN.md and FABRICATION.md rather than versioning generated reports.
Version the editable KiCad/FreeCAD files and models actually referenced by them.
Downloaded CAD originals and regenerated PCB STEP exports stay local under
the ignored `case/reference/` directory; imported reference shapes are embedded
in `case/v1/case-v1.FCStd`.

CLI SVG exports and 3D renders can check the layout without UI control. Export/render temporary candidates separately. Keep my `.kicad_pcb` as the final saved board, not a plot or model preview file.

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

## FreeCAD key assembly preview — 2026-11-15

The live `case/v1/case-v1.FCStd` includes six switch references and six uniform
DSA 1u keycap references under `Reference Parts` → `Switches` and `Keycaps`.
The editable enclosure has separate `Switch Plate`, `Bezel`, `Frame`, and
`Bottom Plate` parts; its current dimensions and checks are in
[DESIGN.md](DESIGN.md#current-petg-enclosure-cad--2026-11-15).
The physical switch/keycap purchase, cap fit and full moving assembly remain
unvalidated. The steps below describe populating the assembly references.

Keycap source: [anhthang/dsa-keycap](https://github.com/anhthang/dsa-keycap),
commit `efc08d0a025057ede925347e8b07d85971778f2b`, file `DSA 1u.step`.
The keycap geometry is embedded in `case/v1/case-v1.FCStd`; its attribution is retained
in `case/LICENSES.txt`. Downloaded STEP originals and source metadata under
`case/reference/keycaps/` are local, ignored files used only for re-importing.
It is a community reference model, not a dimensional guarantee for a purchased cap.

The switch reference is Gateron's G Pro 3.0 KS-9E10B055NN-Y51 model from its
[official CAD downloads](https://www.gateron.com/pages/3d). Its geometry is also
embedded in the FreeCAD document; the original download stays local.

Reproduce in the UI:

1. Import `case/reference/keycaps/DSA 1u.step` with File → Import. Keep the complete
   cap assembly together if imported as multiple objects. Its height axis is Y.
2. Set the cap assembly's absolute Placement rotation to 90° about X, mapping Y
   upward to Z. Set Position to `(9.525, -9.524999, 26.8601421952)` mm.
   These coordinates apply to this exact source model and current switch placement.
3. The existing Gateron switch reference remains at absolute Position
   `(167.5250590634, 9.9192917681, 29.5751870890)` mm, rotation 180° about Z.
   Its source geometry has a large internal origin offset; this Position is not
   the switch center. Do not replace it with the key-grid center coordinates.
4. Select the source switch and use Make Link in the Structure toolbar (under
   Link Actions). Create five independent links to the source. Retain its rotation
   and add each offset below to the source Position. Repeat for the source cap.
   A Link references the source geometry instead of duplicating it.

| Instance | X offset from source | Y offset from source | Z offset |
| --- | ---: | ---: | ---: |
| MX1, original | 0 | 0 | 0 |
| MX2 | 19.05 | 0 | 0 |
| MX3 | 38.10 | 0 | 0 |
| MX4 | 0 | -19.05 | 0 |
| MX5 | 19.05 | -19.05 | 0 |
| MX6 | 38.10 | -19.05 | 0 |

In this session, native MCP/Python created the source cap as a `Part::Feature`
containing the complete STEP shape, then used `App::Link` for the ten copies.
Two ordinary Groups organize switches and caps; they do not transform geometry.
The cap source is warm off-white `(0.88, 0.86, 0.81)`; links inherit its appearance.

Cap seating was derived from the modeled switch stem tip at Z = 31.5601421952 mm
and the cap's cross-socket ceiling at source Y = 4.7 mm: subtracting 4.7 gives
the cap Position Z = 26.8601421952 mm. This is nominal model-to-model seating,
not a measured interference fit. Verified all six translations against the
19.05 mm grid, valid source geometry and zero cap/bezel intersection at rest.
The initial reference import preserved the existing enclosure geometry and
created a timestamped live-document snapshot in `.cache/backups/` first.
Subsequent enclosure work added the separate frame/bottom, mounting features
and descriptive tree labels; the current CAD state is documented in DESIGN.md.
FreeCAD internal object IDs were retained when labels were simplified.

## Repository organization and recovery — 2026-11-16

Editable PCB sources are in `pcb/controller/` and `pcb/switchboard/`.
Each project has a small `fp-lib-table` resolving the shared `vibekbd` library
at `${KIPRJMOD}/../footprints/vibekbd.pretty`; local model paths use
`${KIPRJMOD}/../models/`. Geometry, routing, pin assignments and rule settings
are unchanged by this reorganization. The unreferenced old JST-GH footprint
was removed; its historical source remains in Git.

The exporter is `scripts/export_jlc.py`; `task pcb:export` is the primary
command and `task hardware:export` remains an alias. Generated JLC packages
live in `build/jlcpcb/`. Fabrication and order instructions are
`docs/FABRICATION.md` and `docs/ORDERING.md`. Keep generated checks/exports
out of editable source folders and out of Git.

I accepted the current design and requested pruning of old recovery data.
The loose old backups and nested `.history` repository were first archived
and byte-verified, then their archive was removed as part of that cleanup.
Only one small verified current-PCB snapshot remains under `.cache/backups/`.
Old snapshot/check paths mentioned in historical sections are provenance,
not retained recovery copies. Use the main repository for committed history;
prune obsolete local snapshots after accepting the current state.

`case/` and all its files, including references, versions, automatic backups
and quotation packages, were left untouched for separate enclosure cleanup.
The installed `KiCAD-MCP-Server/` and `freecad-mcp/` checkouts remain at their
configured paths, ignored by Git, so active MCP connections keep working.
Firmware source and its dependency/build cache are unchanged.

After the move, both boards passed configured DRC, connectivity, schematic
parity and ERC with zero issues. Factory exports validate with the new project
paths and shared library. No design upload, order or manufacturing release
is implied by this directory cleanup.

## Enclosure versions — 2026-11-16

`case/v1/case-v1.FCStd` is the preserved v1 printing candidate. The independent v2
work document is `case/v2/case-v2.FCStd` (FreeCAD label `Case v2`). It was
copied from the current saved v1, including embedded references and editable
history. Work on v2 without saving over v1.

V2's active `Bottom Case Body` is `MachinedBottomBody`; its current tip is
`FootEdgeBreak`. New `MachinedTopBody` has tip `ShellTapDrills`.
The printed `RearInsertBody` has tip `InsertFaceEdgeBreak`.
`Case dimensions` is the independent parameter sheet.
The obsolete `V1 construction` group and its 121 unused objects have been
removed from v2; active geometry is unchanged by that cleanup. The existing
plate and electronics retain their positions.

`case/v3/case-v3.FCStd` is the independent overlapping-joint iteration,
document label `Case v3`, copied from cleaned v2. Its bottom tip is
`InsetRearEdgeBreak`, top tip `SkirtEdgeBreak`. New shoulder/skirt dimensions
are in `Case dimensions`. There are no external document links. Keep v2 as
the flat-joint checkpoint; do not save v3 over v2 or v1. See DESIGN.md for
current clearances, completed stages and remaining validation.

V1 was moved byte-for-byte from the former `case/case.FCStd` location to
`case/v1/case-v1.FCStd`; all three enclosure versions now have their own
folders. The shared `case/LICENSES.txt` still covers embedded reference models.

V4 study: `case/v4/case-v4.FCStd`, label `Case v4`. Root `KeyboardAssembly`
is now level/identity. `AngledDeck` carries the 4-degree plate/switchboard,
switches/keycaps and gasket/spacer groups; controller/insert/button stay level.
Bottom tip `AngledBottomFinish` is labelled Upright bottom case, top tip is
`UprightTopFinish`, insert tip `InsertFaceEdgeBreak`. The former global tilt,
underside wedge and tapered-insert feature are superseded. Shell finishes
are stored BREP results and require coordinated regeneration with deck pose
when angle/upstream geometry changes. See DESIGN.md for current datums,
vertical screw seats, manufacturing limitations and validation.

### V4 CNC estimate exports

Local generated package: `case/v4/quote/` (ignored). Export only
`AngledBottomFinish` and `UprightTopFinish` as separate STEP solids,
with same-named PDF thread-location sheets. The full assembly, printed
insert/button and plate are outside this CNC quote scope. Current sheets
request five bottom and four top M2x0.4 threads, with provisional full-thread
depths explicitly subject to shop review. STEP re-import checks validate
single-solid topology and envelopes; they do not validate tool/fixture access.
Upload each part separately for a quantity-one 6061 estimate; compare finish
options before making a purchasing decision. No external upload is automated.
