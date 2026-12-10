# Project instructions

## Purpose and project map

This is a hardware project for a six-key wireless mechanical macropad: XIAO nRF52840 Plus, ZMK, two PCBs, aluminum case. Read `README.md`, `docs/DESIGN.md`, and `docs/FABRICATION.md` before design changes. `docs/WORKFLOW.md` records the local tools and validation procedure.

The active hardware projects are `pcb/controller/controller.kicad_pro` and `pcb/switchboard/switchboard.kicad_pro`, each with matching `.kicad_sch` and `.kicad_pcb` files. Shared PCB footprints are project-local in `pcb/footprints/vibekbd.pretty/` (`vibekbd`); preserve their enlarged socket annular rings and matching schematic assignments. MCP installations live outside the repository in `/Users/sousa/workspace/andrei/MCPs`: Copperpour for KiCad and `freecad-mcp` for FreeCAD. Do not modify their implementations merely to accomplish routine design edits. Do not edit archived snapshots under `.cache/backups/`.

PCB automation is `scripts/export_jlc.py` (`task pcb:export`, legacy alias `task hardware:export`); generated packages belong in ignored `build/jlcpcb/`. Keep `case/` as the separate enclosure workspace. Its only active enclosure source is `case/case.FCStd`, targeting 3D printing. Older versions and quotations are local-only under ignored `case/archive/`; do not promote them as active machining designs. `task case:export` runs `scripts/export_case.py` using installed FreeCAD and publishes checked, generated files under ignored `build/case/`. Save the model first; exports must not save or modify its source.

Keep exactly one active controller and switchboard project at the canonical
paths above. Current switchboard is the same-face (Type A) cable revision,
formerly called switchboard-v2; the original is local-only in ignored
`pcb/archive/switchboard-v1/`. Normal iterations use Git, not new version
folders. Make a version-named archive only when I explicitly request a major
checkpoint. The exporter must validate the current J1 mapping, not silently
select a historical board. Do not restore or automatically export archives.

## Working with the user

- The user is learning KiCad. Explain what you are changing and why in short progress updates.
- Prefer the installed KiCad MCP tools. For UI operations, guide the user so they learn; do not click through the UI on their behalf unless explicitly asked.
- If MCP lacks an operation, explain the limitation and prefer KiCad's live IPC API. Use offline editing only when it can be reconciled safely with the live board.
- Continue authorized, reversible work without repeatedly asking for confirmation. Ask when an unresolved choice changes scope or needs information the project does not contain.
- Do not install software or dependencies without user approval. Use `uv` and an isolated environment for approved Python dependencies; FreeCAD MCP has its own environment under `/Users/sousa/workspace/andrei/MCPs/freecad-mcp/.venv`. Copperpour is a standalone binary. PCB exports use KiCad’s bundled Python directly and require no separate environment.
- Do not send support tickets/messages, upload design files externally, place orders, or release for manufacture without explicit authorization. The user plans to handle JLCPCB support if needed.

## Preserve the live design

- Inspect the current live board before editing. The user may have moved parts or made unsaved changes; previous coordinates and screenshots are not authoritative.
- Before substantial changes, snapshot the live board and relevant schematic/project files into a timestamped `.cache/backups/` directory. A disk copy alone can miss unsaved changes. After accepting changes, prune obsolete snapshots and keep one recent recovery copy; committed history belongs in Git.
- Prefer reversible IPC/MCP edits and grouped undo commits where supported. Recheck live state before promoting an offline candidate. Never reload/revert over unsaved work silently.
- Make targeted changes. Preserve unrelated routing, placements, mechanical features, schematic pin assignments, zone settings, and model references.
- Custom XIAO pads and the access window are embedded in U1. Do not update U1 from its original Seeed footprint library or save project-specific changes into a global footprint library.
- Keep the battery window registered to the actual Plus module contacts. Carrier pads 28/29 are now bottom wire lands outside the cutout, not coincident module contacts; preserve that deliberate offset. The antenna keepout is a separate board item: recheck its position whenever U1 moves.
- Keep the bottom GND plane connected and preserve the antenna exclusion on both copper layers. Do not fill the antenna area to eliminate an apparent gap.
- Current pin numbers, nets, footprints, and charging behavior are documented in `docs/DESIGN.md`. Never silently change J1's interface; update both boards and firmware together when intentionally changing it.

## Validation and release

- After electrical or geometry edits, refill zones and run PCB DRC, unconnected-item checks, and schematic parity. Use the project's actual settings. Review relevant top/bottom or 3D views for mechanical/model changes.
- Report actual check results and exceptions. Do not disable rules or add exclusions just to obtain a clean report.
- The existing U1 library mismatch exclusion is intentional. Five inherited checks are disabled and listed in `docs/DESIGN.md`; preserve them unless explicitly reviewing those settings.
- Keep the distinction between electrically checked and fabrication-ready. Battery-wire solder access, case/liner clearance, antenna/case clearance, battery fit, charging compatibility and ZMK behavior remain prototype validation items.
- Internal castellations were removed on 2026-11-16 to avoid the surcharge. Preserve the ordinary R0.5 unplated window and bottom wire lands; both carrier PCBs now order with Castellated Holes: No. Earlier castellation-acceptance notes are historical.
- A placeholder 3D model is not a dimensional or RF guarantee. The switch STEP is a converted faceted model, not original analytic supplier CAD.
- Battery life examples are calculations from assumed average current, not measured runtime. Check the exact battery's charging limit and connector polarity before committing to a pack.
- Before a fabrication release, review Gerbers, drills, stackup, battery-wire access and assembly notes against the validated board revision. Do not order automatically.

## Documentation and version control

- Update `docs/DESIGN.md` when decisions or interfaces change and `docs/FABRICATION.md` when manufacturing/assembly details change. Keep completed, selected, provisional and unverified items distinct.
- Use project-relative links inside documentation and full local paths in user-facing chat links. Record external model dependencies and sources.
- Use descriptive Git branch names; optional `feat/`, `fix/`, `chore/`, or `andrei/` prefixes are fine. Never use `codex/` or name a branch `codex`.
- For this project, working and committing directly on `main` is authorized by the user. This overrides the general branch preference. Push only when explicitly authorized, except that updates and commit restructuring on a PR-associated branch remain authorized, including `--force-with-lease`.
- Do not run destructive cloud/infrastructure commands or delete cloud resources.
