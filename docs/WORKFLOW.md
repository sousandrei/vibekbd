# KiCad and MCP workflow

## Printed-case export

The active source is [case/case.FCStd](../case/case.FCStd). Save it in FreeCAD,
then run `task case:export` (or `python3 scripts/export_case.py`). The exporter
uses installed FreeCAD's command-line interpreter; set `FREECAD_CMD` for another
installation. No MCP session or additional Python environment is required.
It works from a temporary copy, recomputes all four native bodies, validates
solids/closed mesh readbacks and checks ZIP membership/CRC. It records source
and output SHA-256 hashes, detects source changes during export and only then
replaces the managed output directory. Output: ignored `build/case/`, with four
STLs, `vibekbd-print-parts-stl.zip`, and `export-checks.json`. The ZIP contains
only the four STLs, in millimetres and the recorded starting print orientations.
A failed export returns an error and preserves the previous package. It does
not save CAD, use unsaved GUI edits, upload files or release for manufacture.
User/system FreeCAD preferences are isolated in the temporary export job.

GitHub preparation on 2026-12-10 removed the obsolete enclosure CAD blobs from
`main` history while retaining all 24 commits and their non-CAD source content.
The current printed model is introduced at the canonical path above. Ignored
local recovery bundles and application-owned checkpoint refs are retained for
recovery; those are not the public branch history. Publish the selected branch,
not an all-refs mirror. No remote or upload was configured by the cleanup.

Older designs/quotes are ignored under `case/archive/`; raw reference imports
remain ignored under `case/reference/`. A few selected review images are in
`docs/images/case/`. Dated case/export paths in the log below are historical.
Run `python3 -m unittest discover -s scripts/tests` for publication-safety tests;
run the real export for FreeCAD/mesh validation.


## Local environment

The design currently runs in KiCad 10.0.8 on macOS Apple Silicon. The board editor has live IPC enabled. Prefer MCP for edits; guide me through UI work.

| Item | Location |
| --- | --- |
| Project root | `/Users/sousa/workspace/andrei/kbd` |
| Controller project | `/Users/sousa/workspace/andrei/kbd/pcb/controller` |
| Switchboard project | `/Users/sousa/workspace/andrei/kbd/pcb/switchboard` |
| Shared footprint library | `/Users/sousa/workspace/andrei/kbd/pcb/footprints/vibekbd.pretty` |
| Local PCB models | `/Users/sousa/workspace/andrei/kbd/pcb/models` |
| Shared MCP root | `/Users/sousa/workspace/andrei/MCPs` |
| KiCad MCP binary | `/Users/sousa/workspace/andrei/MCPs/copperpour/copperpour` |
| FreeCAD MCP checkout | `/Users/sousa/workspace/andrei/MCPs/freecad-mcp` |
| KiCad bundled Python | `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3` |
| KiCad CLI | `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` |
| Personal 3D models | `/Users/sousa/Library/KiCAD/3dmodels` |

The desktop MCP configuration is machine-specific and lives in
`/Users/sousa/.codex/config.toml`. Inspect it rather than replacing it wholesale.
The `kicad` entry now launches [Copperpour](https://github.com/Copperpour/Copperpour)
v0.16.1, using the official Apple Silicon standalone binary with `--client codex`.
It discovers KiCad's CLI and live IPC socket automatically. No KiCad plugin UI
installation or additional Python environment is required for this MCP server.
Restart the desktop app after changing MCP configuration.

The `freecad` entry uses `/opt/homebrew/bin/uv --directory
/Users/sousa/workspace/andrei/MCPs/freecad-mcp run --no-sync freecad-mcp
--host 127.0.0.1`. Its existing isolated environment moved with the checkout;
entry-point and editable-install paths were updated without installing packages.
The FreeCAD addon remains separately installed in FreeCAD's user data directory.
Open FreeCAD and start its MCP addon RPC server for live tools.

The former `KiCAD-MCP-Server` checkout and its virtual environment were removed.
PCB exports use only the standard library and KiCad's bundled `pcbnew` module.
Do not install dependencies globally; additional installations need approval.

## Editing the active board

1. Get live board information and component positions through MCP. An MCP project-info response saying no project is loaded does not necessarily mean the live IPC board is unavailable.
2. Capture the full live board, including unsaved edits, before substantial work. Copy the relevant `.kicad_pro` and `.kicad_sch` too.
3. Prepare a routing candidate when useful and validate it separately. Check that the live board has not changed before applying it.
4. Apply changes through MCP. If a needed operation is missing, use KiCad's IPC API and explain the fallback. No UI clicking is needed for routine routing.
5. Refill copper zones, save the live board, and validate the saved result. Do not overwrite externally changed files blindly.

Copperpour loads toolsets dynamically using `list_toolboxes` and `load_toolset`.
The client may need to reconnect before newly loaded tools become available.
Prefer its live IPC operations, with KiCad running and its API enabled. A missing
IPC socket is not permission to edit the saved file over unsaved live changes.

For a missing operation, prefer KiCad's official IPC API. The removed server's
`kipy` environment is no longer available; do not assume its old Python examples
or paths work. KiCad's bundled `pcbnew` is available for validated offline
exports, but it does not connect to the live editor.

A local socket permission failure may require execution permission from the host. Do not interpret a permission failure as a reason to change KiCad settings or discard the live board.

For offline `pcbnew` work, avoid removing tracks with the problematic SWIG `board.Remove()` path observed in this environment. Filtering selected PCB expressions with `sexpdata` into a temporary candidate and then loading that candidate worked. Never use such a candidate to replace my current changes without comparing live state first.

## Validation command

### JLCPCB package export

Run `task pcb:export` from the repository root after saving the hardware
projects. It uses KiCad's bundled Python with its `pcbnew` module and the
installed KiCad CLI; no MCP checkout, virtual environment or dependency
installation is needed. The default interpreter is
`/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3`.
For another installation, set `KICAD_PYTHON` to a Python interpreter that can
import the matching KiCad `pcbnew` module; `KICAD_CLI` can override the CLI path. The script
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

## PCB revision policy and history review — 2026-12-10

Use one active project each at `pcb/controller/` and `pcb/switchboard/`.
The current switchboard is the same-face FFC revision formerly called v2;
its original counterpart is in ignored `pcb/archive/switchboard-v1/`.
Archive names record deliberate major checkpoints; do not generate numbered
copies for ordinary edits. Update canonical files and commit normally.
`task pcb:export` never selects archives and verifies the expected J1 nets.

Before the new cleanup commits, all 25 commits on `main` had conventional
subjects. The reachable history contained no generated firmware, editor history,
backup directories or tooling checkouts. Its largest PCB asset was the genuine
Kailh STEP (552,289 bytes); historical PCB text files were below 300 KB. The
largest overall blob was the current, intentional FreeCAD source (4,420,373
bytes). No additional PCB history rewrite was warranted. Local Codex checkpoint
refs/objects are not part of a normal push of `main`; their size must not be
confused with the public branch history. Nothing was pushed.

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
At that point the MCP checkouts remained in the repository. They were later
moved/replaced as described above: FreeCAD MCP now lives in the shared MCP root,
Copperpour replaces the old KiCad server, and neither needs a project ignore
entry. The old KiCad environment was removed after migrating PCB exports to
KiCad's bundled Python.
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

V4: `case/v4/case-v4.FCStd`, label `Case v4`. Root `KeyboardAssembly`
is level/identity. As of 2026-11-19 its tree contains Reference Parts,
Switch Plate, Top Case, Bottom Case, Rear Insert and Power Button. The
former shared `AngledDeck` container and overlapping logical groups were
removed. Reference Parts is an identity App::Part containing both PCBs,
Switches, Keycaps, FFC, Plate Gaskets, Case Joint Pads and Spacers,
Fasteners and Feet. Every reference has one physical parent.

The switchboard and Switch Plate retain their world poses directly;
Switches, Keycaps and the two gasket/spacer containers retain the previous
4-degree deck transform. Controller, fasteners, feet and FFC remain level
or world-positioned as before. All 45 affected placements were unchanged
by the cleanup. Each reference can now be toggled without a hidden shared
angled parent suppressing it. Switch Plate remains a designed component.

Bottom tip is `ShortScrewSeats` (M2x4 screw seats), based on
`AngledBottomFinish`; top tip is `UprightTopFinish`, insert tip
`InsertFaceEdgeBreak`. Stored BREP finishes require coordinated regeneration
with the plate/reference poses when angle/upstream geometry changes. See
DESIGN.md for datums, screw seats and manufacturing/validation limits.

### V4 CNC estimate exports

Local generated package: `case/v4/quote/` (ignored). Export only
`ShortScrewSeats` (finished bottom) and `UprightTopFinish` as separate STEP solids,
with same-named PDF thread-location sheets. The full assembly, printed
insert/button and plate are outside this CNC quote scope. Current sheets
request five bottom and four top M2x0.4 threads, with provisional full-thread
depths explicitly subject to shop review. STEP re-import checks validate
single-solid topology and envelopes; they do not validate tool/fixture access.
Upload each part separately for a quantity-one 6061 estimate; compare finish
options before making a purchasing decision. No external upload is automated.

### Initial V5 printed case (superseded by the fit corrections below)

`case/v5/case-v5.FCStd` is an independent PET-CF candidate using purchased-type
CNC Kitchen M2x3 inserts. Current body tips: PrintStructuralBottom,
PrintAssemblyTop, MultiTransform001 (plate), ButtonFaceFillet and
PrintPanelLugs. Earlier printed-mount features remain as source history. Stored finishing shapes keep source links / RebuildData;
regenerate after upstream edits. Reference insert envelopes are not printable
parts. V4 remains the machined candidate.

Generated STEP/STL and validation metadata belong in ignored build/print/v5/.
Export only the five designed body tips; no optional test coupon. Remove assembly placement before orienting copies for print,
normalize each copy near zero and use mm. Current export rotations about X:
top176deg, bottom0, plate0, button-90, panel-90. Source assembly is unchanged
by export. Validate every STEP as one solid and every STL as closed before
packaging. Physical assembly,
heat installation and strength checks are still pending.

### V5 fit-adjusted print case

Current print candidate: `case/v5/case-v5.FCStd`. Tips FitBottomCase,
FitTopCase, FitSwitchPlate and ButtonFaceFillet. Rear panel is integrated;
its old source tree is under hidden Construction, excluded from export.
Seven screw/insert references remain. Foam references are6x4 with1.5 mm
installed height on both sides from2 nominal free. Plain open seats0.5 mm
lower/0.3 mm upper deep; no raised guide geometry. Row38–47 values and RebuildData are
references for regenerating the stored final shapes, not live shape drivers.
Export only four active bodies to ignored build/print/v5/; rotations about X:
top176, bottom0, plate0, button-90. Normalize exported copies near zero and
check one valid solid per STEP / closed mesh per STL. No coupon or rear panel.
Progress screenshots are in ignored build/print/comparison/v5-*.png.


V5 refinement: final tips retain their IDs. Open foam notches use 6.3 mm
width and 0.15 mm edge allowance; floors local Z18.16 / Z22.86. Foam
references install at 1.5 mm each. Spreadsheet rows38–47 and final-tip
RebuildData record the revised dimensions. The rear exterior was rebuilt
as an analytic plane and unified, with old panel-edge slivers filled.
Regenerate four-part exports after any change; do not reuse the previous
6.8 × 4.8 mm enclosed-pocket package.


V5 top seats, 2026-11-29: FitTopCase restores the old pocket footprints and
recuts four single 6.3 × 7.15 mm R0.3 profiles. Underside and recess-floor
surfaces are analytic planes unified after the cut, avoiding the old spline/
plane divider and combined outline. Final-tip RebuildData records this.


V5 button allowance, 2026-11-29: ButtonSocketSketch constraints8/9 are1.8 mm;
constraints10/11 are32.7/3.195 mm, preserving the socket center. Native
ButtonFaceFillet recomputes successfully. FitBottomCase RebuildData records
the enlarged slot/track andY7.9 track floor. Export the updated native button
and stored bottom finish; other print parts remain unchanged.


Version consolidation, 2026-11-29: I requested replacing the broken original
V5 with the corrected print design. Current
CAD is `case/v5/case-v5.FCStd`; current four-part package is
`build/print/v5/vibekbd-v5-print-parts-stl.zip`. Earlier V5 dimensions
above are historical where superseded by the fit corrections.


V5 MX rims,2026-11-29: FitSwitchPlate stores six16 mm square underside
reliefs,0.1 mm deep, leaving1.6 mm switch-hole walls with1.7 mm gasket tabs.
SpreadsheetB48 records clip-rim thickness; RebuildData records source drawing.
Plate export now rotates180° X (seating face down), superseding0° flat export.


### V5 captured gasket tabs —2026-12-06

Active tips: CapturedGasketBottom (MachinedBottomBody), CapturedGasketTop
(MachinedTopBody), CapturedGasketPlate (Body), ButtonFaceFillet (PowerButtonBody).
Previous finishes remain hidden and linked via SourceFinish. Final RebuildData
records broadened tabs/seats, plate-outline clearance and sloped gussets.
Foam references remain under Plate Gaskets, now8×6 with1.5 installed height.
Spreadsheet B38 lower depth3, B47 upper depth1.2; rows49–53 record pad length,
tab width/clearance and lip heights. No PCB/reference poses changed.
Export rotations remain top176, bottom0, plate180, button-90° aboutX;
normalize copies only. Validate single-solid STEP/closed STL, package only
four STLs in build/print/v5/vibekbd-v5-print-parts-stl.zip. Temporary
review/section documents are closed; screenshots are ignored local artifacts.


### V5 solid shell joint —2026-12-06

Active tips SolidJointBottom, SolidJointTop, WideTabPlate, ButtonFaceFillet.
Prior CapturedGasket finishes remain hidden source history. CaseJointParts
and its eight foam/spacer references are removed. B21 contact gap0; old
spacer/pad seat referencesB22/B23 zero. Tab widthB50=12; lower lipB52=21.66;
lower depthB38=3.5. RebuildData records solid lands and recut2.4 screw passages.
Export rotations remain176/0/180/-90° X for top/bottom/plate/button. Only the
four STLs enter the ZIP; no secondary joint pads/spacers in assembly.


### V5 continuous rim construction —2026-12-06

Obsolete joint-pad/washer sketch/Pocket operations are deleted. FootSeats
rebases to ShellRecessEdgeBreak; native histories recompute. Print sources
regenerate their restored native geometry through the existing deck transform.
FlatBottomSource/FlatTopSource feed real BottomJointProfile→BottomJointRim and
TopJointProfile→TopJointRim Pads. Native ledge/recess/root-clearance sketches
and Pockets follow, then native head/insert pocket features. Active tips:
Flat_Shell_Clearances / Flat_Front_Insert_Bores / WideTabPlate / ButtonFaceFillet.
Joint planeB54=20.51; lower/upper recessB38/B47=2.35; lip referencesB52/B53=20.51.
B55 records1.45354 worldZ hardware shift. Four shell screws/top inserts move
as references with the new pockets; PCB/plate poses unchanged. Export rotations
and STL-only package remain unchanged. Temporary review docs are closed.


### V5 compact native history —2026-12-06 (superseded by native shell rebuild below)

RimHeightB8=20.51 drives the original blank/cavity heights; top cavity bounds
link to BottomCavitySketch. Obsolete gasket/seam/CNC pilot operations and their
superseded post-checkpoint finishes are removed. After InsetLedgeEdgeBreak,
bottom geometry is PrintedBase→Ledges→LedgeSlopes→PlateSlots→RearHeadSeats→
FrontHeadSeats, with four descriptive sketches. Top finishes at
FrontInsertSeats. The upright print conversion is stored with NativeSource/
RebuildData; regenerate it after native template edits. Subsequent ledge/slot/
hardware operations are native Pads/Pockets except the grouped support slopes.
Source/check/export conventions and four-STL-only ZIP are unchanged.


Full-history audit: obsolete rear-panel cuts/edge breaks, original CNC head wells,
the no-op ScrewPassages and unused rear-panel construction are removed. Original
controller bores are 3.2 mm. Plate tip FinalClipThickness follows native final-tab
Pad, switch-hole Pocket and clip-relief Pocket; old thickness/tab revision stages
are removed. ButtonFace follows ButtonCorners directly without the buried tip
fillet. Before/after boolean differences are zero for all four finished solids.
Recompute and save before export; export-checks.json records these comparisons
and the saved-source hash. Four closed STL meshes only belong in the print ZIP.


### V5 native shell history —2026-12-06 (CURRENT)

Both shells now rebuild using native FreeCAD sketches, ruled lofts, pads, pockets,
fillets and chamfers. Stored upright-base/support-slope solids and their obsolete
source templates are deleted. No Python proxy, external module or conversion
regeneration is required. Edit named profiles, feature lengths and inclined
support datum planes, then recompute. Ruled deck profiles use analytic ellipse
arcs to keep exterior walls upright at the 4° deck angle. Tree order follows the
BaseFeature chain. A normal saved-document reload/recompute verifies persistence.

Active final tips stay FrontHeadSeats / FrontInsertSeats; plate FinalClipThickness
and button ButtonFaceFillet are unchanged. Compare against the live recovery
snapshot after edits. Current top/plate/button shapes are unchanged; only the
bottom port entrance edge breaks differ by about 0.013 mm in measured sections.
Check solids, invalid states, shell/board/plate/foam intersections and export
readbacks. Export-checks.json records the native chains and saved-source hash.
Package exactly four oriented STLs; STEP/check metadata stay outside the ZIP.


V5 gasket-pattern editing —2026-12-07: edit the single gasket ledge/seat seed in
each shell. Four gasket ledges is a native MultiTransform with two PolarPatterns:
Side placement (90°, two instances) and Opposite pair (180°, two instances).
Do not add independent copies. The offset side axis accounts for the rectangular
layout; both axes are normal to the 4° deck. Datum axes are unattached construction
references. Recompute and reload checks pass; finished geometry is unchanged.


V5 top lip cleanup —2026-12-07: TopGasketBacking1 and its sketch/datum are removed.
TopGasketPattern originals are TopLedgeSeed and TopSeatSeed. The final top loses
only the measured 1.769070 mm³ protrusion; seat and hardware geometry stay intact.


V5 ledge inner-edge correction —2026-12-07: edit TopLedgeSeedOutline, not each
instance. Inner radial edge is now Y1.0 in the rear seed; all four positions
still derive from the existing MultiTransform. No operation was added. Foam
references shift0.5 mm outward to retain full48 mm² support. Recompute/reload
and solid checks pass; export metadata records the actual source-profile edit.
