# Project instructions

Six-key USB/Bluetooth macropad: XIAO nRF52840 Plus, ZMK, two PCBs and a printed
PET-CF case. Read `README.md`, `docs/DESIGN.md` and `docs/FABRICATION.md` before
design changes; development/export instructions are in `docs/WORKFLOW.md`.

## Sources and tools

- Active PCBs: `pcb/controller/controller.kicad_pro` and `pcb/switchboard/switchboard.kicad_pro`, with matching schematic/PCB files. Use Git for normal iterations; make a separate major-revision snapshot only when I request it.
- Shared library: `pcb/footprints/vibekbd.pretty/` (`vibekbd`); preserve socket annular rings and schematic assignments.
- Active case: `case/case.FCStd`, targeting printing. A machining design is not active.
- `task pcb:export` uses KiCad's bundled Python; `task case:export` uses installed FreeCAD. Save sources first; exports must not modify them. Generated files belong under ignored `build/` and `.cache/`.
- Copperpour and FreeCAD MCP are external installations. Prefer their tools, then live IPC for missing operations; do not modify their implementations for routine design edits.
- Do not install dependencies without approval. Use `uv` and an isolated environment for approved Python dependencies; PCB exports need no extra environment.

## Collaboration and live state

- I'm learning KiCad. Explain changes briefly and guide me through UI operations; do not click through them unless asked.
- Continue authorized reversible work without repeated confirmation. Ask about unresolved scope or information the project cannot supply.
- Inspect the live editor before edits: files may omit unsaved changes. Capture the live board and relevant schematic/project files before substantial changes in `.cache/backups/`. Do not modify those recovery copies; keep one recent copy after accepting work.
- Prefer grouped undoable MCP/IPC edits. Recheck live state before applying an offline candidate; never silently reload over unsaved work.
- Preserve unrelated routing, placements, mechanical features, pins, zones and model references.
- Do not send support messages, upload designs, place orders or release for manufacture without explicit authorization.

## Hardware constraints

- Controller U1 contains custom pads and an access window. Never refresh it from the original Seeed footprint or write project changes into global libraries.
- Keep the window aligned with the actual Plus battery contacts. Carrier pads 28/29 are deliberately offset bottom wire lands. Preserve antenna exclusion on both copper layers and the connected bottom GND plane; recheck the separate keepout whenever U1 moves.
- Neither carrier has castellations. Preserve the ordinary R0.5 unplated window and select Castellated Holes: No when ordering.
- Current switchboard uses same-face FFC wiring, controller pin N to switchboard pin 11−N. Never silently change J1; intentional changes require both boards and firmware to agree.
- Pin/net mappings are in `docs/DESIGN.md`; parts and assembly constraints are in `docs/FABRICATION.md`.

## Validation and documentation

- After electrical/geometry changes, refill zones and check DRC, connectivity, schematic parity and ERC with actual project settings. Review relevant top/bottom or 3D views.
- Report results and exceptions. Preserve the intentional U1 library-mismatch exclusion and five inherited disabled checks; never hide new failures to obtain a clean report.
- Electrical checks do not prove solder access, case/liner clearance, battery fit/charging, RF range or firmware behavior. Check the actual battery charge limit and polarity. Runtime is unmeasured; percentages are voltage estimates.
- Placeholder/faceted models are not dimensional or RF guarantees. Review provenance and redistribution status before publishing embedded third-party geometry.
- Before fabrication, review current Gerbers, drills, stackup, wire access and assembly placement; do not order automatically.
- Keep documentation focused on current decisions and unresolved limits. Update DESIGN for interfaces and FABRICATION for assembly/manufacturing; use Git for superseded work. Use relative links in docs and absolute local links in chat.

## Git

- Use conventional commits and descriptive branch names; never use the `codex/` prefix.
- Working and committing on `main` is authorized. Push only when explicitly authorized; PR-associated branches retain standing authorization for updates/restructuring, including `--force-with-lease`. Never push directly to `main`.
- Do not run destructive cloud/infrastructure commands or delete cloud resources.
