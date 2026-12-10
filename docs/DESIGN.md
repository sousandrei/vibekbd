# Macropad design and progress

Current enclosure source (2026-12-10): [case/case.FCStd](../case/case.FCStd),
with [current case instructions](../case/README.md). Printing is the only active
enclosure target. Previous case versions/CNC quotations are ignored local
archives; dated paths below are historical. The source geometry is unchanged
by this reorganization. The last review's 0.25 mm foam-reference overhang at
the plate tabs remains pending; a valid mesh does not establish physical fit.


Updated 2026-11-16. This is the current design baseline; earlier four-key and nine-key layouts have been superseded by six keys.

## Repository organization — 2026-11-16

PCB source projects are now `pcb/controller/` and `pcb/switchboard/`, with
shared footprints in `pcb/footprints/vibekbd.pretty/` and component models in
`pcb/models/`. The shared library nickname is `vibekbd`; project tables and
schematic/PCB assignments were updated together. The exporter moved to
`scripts/export_jlc.py`, generated JLC packages to `build/jlcpcb/`, and
fabrication/order instructions to `docs/FABRICATION.md` and `docs/ORDERING.md`.

I accepted the current state and pruned the old local recovery/history files,
old check reports and superseded exports. One small current-PCB snapshot
remains under `.cache/backups/`; older snapshot paths below are historical
records, not retained files. `case/`, firmware and active MCP tooling were
left unchanged. Case-folder reorganization is a separate task.

## Active PCB revisions — 2026-12-10

There is one active source per board: `pcb/controller/` and `pcb/switchboard/`.
The latter now contains the same-face (Type A) FFC correction previously called
switchboard-v2. Controller J1 pin N connects to switchboard pin 11−N; notably
3V3 is controller pin 9 → switchboard pin 2. See the mapping table in the
same-face revision section below and `ORDERING.md`. Earlier original-board
pin-N-to-pin-N tables describe manufactured V1 and its opposite-face cable.
The original project is preserved locally in ignored `pcb/archive/switchboard-v1/`.
Further iterations use Git; make a version-named archive only when I request
another major checkpoint. `task pcb:export` selects only the canonical files
and checks the expected connector nets before publishing upload packages.

## Goal and scope

Build a compact, premium-feeling wireless mechanical macropad with six keys, onboard USB charging, a physical power switch, an aluminum case and a floating switch assembly. Keep the controller-to-switch interface usable for future larger keyboards without adding a second microcontroller.

The first prototype uses three columns and two rows. Full-size 120-plus-key support is an architectural goal, not a completed design or tested firmware feature.

## Decisions

| Area | Current decision |
| --- | --- |
| Controller | Seeed Studio XIAO nRF52840 Plus, non-Sense |
| Firmware | ZMK on Zephyr; six-key configuration and Docker/Task build environment in `../firmware/`; build result and hardware test tracked separately |
| MCU alternatives | nRF54L15 and nRF54LM20A were considered; continue with the chosen nRF52840 Plus rather than reopening the controller selection |
| Software | KiCad; JLCPCB is the intended fabricator |
| Switch layout | Six MX-compatible mechanical switches, 3 wide × 2 tall, nominal 19.05 mm pitch |
| Switch mounting | Kailh CPG151101S11 MX hot-swap sockets; Marbastlib matching 1u footprint selected |
| Board split | Fixed controller PCB below a separate floating switch PCB |
| Matrix expansion | 74HC595 serial-output shift registers on the switch PCB; direct MCU inputs for rows; diodes per key |
| Reset | No additional carrier-board reset button |
| Power switch | C&K JS102011SAQN latching SPDT slide switch on the controller PCB |
| Power actuator | Prototype outside-in slider modeled in PETG frame; later plastic rear panel remains planned; printed fit/retention pending |
| Charging | Use the XIAO charger; power switch must be ON to charge the battery |
| Assembly | JLCPCB for stocked SMT parts; XIAO and genuine Kailh hot-swap sockets hand-soldered; no home reflow planned |
| Battery contacts | Ordinary unplated access window beneath the XIAO; two short insulated wires from bottom-side B+ / GND lands to the module battery contacts; no carrier castellations |
| Custom footprint | Keep modifications embedded in this board; do not maintain them through a global Andrei footprint library |
| Models | STEP preferred for mechanical exchange; supplier mesh conversion is acceptable when clearly identified |

The XIAO can still run from USB with the battery switch OFF. OFF disconnects the battery; it does not disable USB power.

## Mechanical arrangement

From top to bottom: keycaps and switches; a plastic switch plate; a floating plate/switch-PCB assembly supported by foam/gaskets; a lower electronics compartment containing the controller PCB with an unpopulated extension supporting the battery beside the electronics. Exact foam thicknesses and the plate-to-PCB spacing remain to be designed.

The selected footprint is a rounded rectangle following the 3 × 2 key layout, rather than a true square. The first enclosure will be 3D printed to test fit; aluminum remains the intended later material. The case concept is a bowl with rounded outer edges, a lip around the keys, and a mildly tapered bottom. A screwed top lip/retainer captures the floating assembly through foam rather than hard-mounting that assembly to the case. Four top/side retaining screws were discussed; their final positions are pending CAD. These are separate from the controller PCB's three M2 mounting holes.

Full-height MX Brown switches are the current preference, with ordinary 1u MX-compatible keycaps. Exact switch manufacturer/variant and keycap profile remain unselected; use clearly identified reference models until their plate retention, seating heights and moving clearances are verified. The selected battery for BOM/CAD planning is the protected EEMB LP401730, 150 mAh (see battery selection below). The matching Molex header is implemented; polarity and assembled fit remain pending. No battery has been purchased.

The current FreeCAD assembly preview uses six instances of the existing Gateron
G Pro 3.0 switch reference and six uniform **DSA 1u** keycaps from
[anhthang/dsa-keycap](https://github.com/anhthang/dsa-keycap). DSA is a provisional
visualization choice, not a final keycap purchase/profile decision. References
use a 19.05 mm grid and nominal stem/socket seating; all six cap references clear
the current bezel at rest. Full-travel, tolerance and actual purchased-part fit
remain unchecked. Reproduction steps and placements are in
[WORKFLOW.md](WORKFLOW.md#freecad-key-assembly-preview--2026-11-15).

The enclosure targets a **Keychron Q1-style double-gasket arrangement**: compliant gaskets at the four plate tabs support the floating switch assembly, and separate silicone pads at the top-bezel/bottom-bowl joint reduce direct case-to-case contact. These are two different interfaces; upper/lower gaskets around a plate tab alone do not constitute the second case-joint treatment. [Keychron's Q1 Version 2 description](https://www.keychron.com/products/keychron-q1) identifies silicone pads between the case halves in addition to plate gaskets. Reserve pad seats, joint clearance and controlled compression in the case CAD; final gasket material, thickness, compression, screw/boss detail and acoustic performance remain unvalidated. Avoid unintended rigid contact around the seam; fasteners still provide mechanical coupling. The printed prototype tests fit and movement, not the eventual aluminum enclosure's sound.

Controller mounting in the printed prototype will use **M2 heat-set inserts**, with CNC Kitchen M2 × 3 mm as the dimensional reference (not yet purchased). Its [design guidelines](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf) specify a 3.2 mm mounting hole, 3.6 mm insert outside diameter, 1.3 mm minimum surrounding wall and at least 4 mm blind-hole depth. Start with 6.5 mm outside-diameter posts, 3 mm tall above the floor; recess the 4 mm-deep insert holes 1 mm into the 2.5 mm floor, leaving 1.5 mm beneath them. This is the selected modeling approach, not completed or physically validated mounting geometry. Insert fit needs a material/printer coupon; final screws, heads, engagement and PCB/component clearances remain to be checked. The later aluminum version can use tapped M2 holes instead of these printed insert pockets.

USB and the power actuator are intended to share a rear plastic panel/cutout, also helping avoid an entirely metal RF enclosure. The PCB stays clear of bare aluminum through standoffs/insulation. The exact panel and antenna position remain open.

### Enclosure construction refinement — 2026-11-15

I accepted an approximately 6 mm overall width/depth increase (3 mm per side) as a layout allowance for recessed underside case screws; this has **not yet been applied to CAD**. Recheck the required envelope after defining the removable-bottom joint rather than treating that increase as a validated fastening layout. Case-closing screw heads must be underneath, with no exposed screws on the user-facing bezel.

The parallel enclosure discussion selected an **aluminum exterior frame, separate printed bottom/carrier and rubber underside**, retaining the exterior taper provisionally. The current live CAD still has a floor integrated into the bowl and a separate bezel: conversion is pending. The printed carrier should provide controller mounting, insulation and revisable internal supports. A recessed, replaceable rubber sheet is the proposed sole; exact material/thickness and attachment remain open. To target one machined exterior part, integrate the upper lip/bezel into the metal frame where tool/assembly access permits, rather than assuming two separate machined exterior parts. Establish the bottom joint, assembly-from-below sequence, underside fasteners and the locations of both gasket systems before adding detailed bosses. The secondary silicone interface must follow the actual frame/carrier joint; the existing 0.4 mm bezel/bowl gap is only an earlier layout assumption. Retain the existing bezel and bowl as editable references until replacement geometry is validated. No manufacturing quote or machining acceptance is established by this change.

### Current PETG enclosure CAD — 2026-11-15

The active FreeCAD design now uses three separate parts: bezel, tapered frame,
and bottom plate/carrier. This supersedes the integrated-bowl CAD status above;
the later aluminum construction remains a separate manufacturing review.
The obsolete `Old case reference` group, old bowl Body and their 37 associated
objects were removed at my request. No active objects depended on
them; all five active bodies retain their geometry and eight gasket references
remain. Older design snapshots are available through Git/local safety backups.
There are two independent sets of upward-pointing case screws: four through
the bottom plate into frame inserts, and four recessed in the frame sidewalls
into bezel inserts. The latter use short screws reached through vertical access
wells, not long screws from the bottom plate to the bezel. Existing controller
mounting posts and their insert holes are separate and retained.

To reinforce the frame around the corner reliefs, the bezel and frame outer
sketches were enlarged by **1.2 mm per side**, to **79.55 × 60.50 mm** overall.
Both frame drafts remain **7°**. Inner sketch dimensions, screw centers, bottom
plate and hardware placements were retained. The measured exterior wall beside
each Ø5.6 mm corner relief is approximately **1.52 mm at the underside**,
increasing upward; the frame/bottom plate minimum clearance remains **0.30 mm**.
Both modified bodies recompute as valid single solids with no frame/bottom or
bezel/board/plate intersections. These are CAD checks, not printed-fit results.

The bezel is now **5 mm thick**, from Z=22.86 to 27.86 mm, with four
Ø3.2 × 4 mm insert bores entered from its underside. This leaves 1 mm of
material above each bore. Centers are **(-8.10, -3.00)**,
**(65.25, -3.00)**, **(-8.10, -35.10)** and **(65.25, -35.10) mm** in
assembly XY coordinates. The bore MultiTransform uses two occurrences
along body X (+73.35 mm) and two along body Y (-32.10 mm). Each pair was moved
5 mm toward its end of the case for wider spacing. Four mounts were
selected for symmetric visible recesses and more even bezel retention,
superseding the two-diagonal-mount trial. Centering these mounts on the long
sides was rejected because it crowds the plate's gasket tabs. The earlier
hanging bezel bosses and Ø6.8 mm frame reliefs were removed: those reliefs
broke through the exterior and left visible notches at the top joint. Inserts
now fit entirely in the thicker bezel, leaving a continuous frame outer rim.
The upper screw axes were moved outward by 2.05 mm on each side so their heads
are recessed in the exterior sidewalls. The former internal access bore was
removed. Four inner wall reinforcements now support the head seats: a fully
constrained sketch contains two 4.55 × 7.60 mm rectangles, padded from Z=5.50
to 22.46 mm and repeated along Y. The left rectangle spans X=-8.90..-4.35 mm;
the right spans X=61.50..66.05 mm. They preserve the outer case envelope.

**All four upper screws now use open vertical side slots.** The native
`Open bezel slots` Pocket uses a four-profile `Bezel slot sketch`: each slot
is 4.4 mm wide, with R0.6 inner corners, extending downward from the head
seat at Z20.96 through the underside. Inner walls are X-6.15 on the left
and X63.30 on the right. Screw axes remain (-8.10,-3.00), (65.25,-3.00),
(-8.10,-35.10) and (65.25,-35.10) mm. Native `Soft bezel slot edges` rounds
the eight exterior mouth edges with R0.5. The 1.5 mm head-bearing bridges
and all four native screw shaft holes/head clearances remain intact.

All previous smooth surface, compact pocket, ramp and narrow driver-bore
experiments were removed. Construction is now native and editable; there
is no stored BREP surface requiring manual regeneration. The frame is a
valid single solid after forced recompute. At every mount, nominal Ø2 mm
straight driver shafts and Ø3.5 × 1.3 mm button heads have zero frame
intersection. No frame intersections with the bezel, bottom, plate,
controller, switchboard or power button were found. Physical tool access,
head insertion, print fit and strength remain untested. Screw heads are
recessed but visible through the side slots.

Internal rounding pass: four native Fillets soften the existing shelves
and screw supports without moving their datums. Gasket shelves have R2
wall-root blends and R1.5 projecting corners. Screw supports have R1
wall-root blends and R0.6 projecting corners; larger combined radii were
unsuitable for the shallow top protrusion. Gasket seats stay flat and all
four lower pads retain their full 15 mm² support area. Forced recompute
leaves a valid single frame solid, with no nominal intersections against
the boards, plate, bezel, bottom, button or eight gaskets. All four Ø2 mm
driver and nominal screw-head envelopes still clear. This rounds the
internal geometry; machining access and setups require further review.

Bottom-screw corner bosses are also blended into the frame: native
`Bottom screw boss blends` adds R1 at all eight boss/wall junctions;
`Soft bottom boss edges` rounds the exposed upper rims with R0.5.
The four Ø3.2 × 4 mm insert bores remain clear, frame stays a valid single
solid, and the bottom-plate clearance remains 0.30 mm. No nominal board,
plate, bezel, bottom or button intersections were found. This is an aesthetic
rounding pass, not resolution of the shelf undercuts identified below.

CNC access screening — 2026-11-16 (bezel and frame only; bottom plate,
plate, button and gasket references excluded as machining targets):

- Frame shelf tops: Ø3/Ø4 mm cylindrical tools clear representative front
  and middle positions from above. Probes use 8 mm cutting length, followed
  by a Ø6 mm shank. This is sampled clearance, not full surface coverage.
- Shelf undersides: the same tools hit the lower walls/shank envelope from
  below. Even a Ø0.02 mm visibility probe beneath each shelf near its root
  hits the inner tapered wall. This confirms a vertical-access undercut at
  all four shelf roots. A long constant-Ø2 mm tool clears the tested front
  position but still collides at middle/root positions; merely extending
  flute length or reducing diameter does not resolve the complete underside.
- Bezel key opening has four sharp through-corners at (-0.5,0.5),
  (-0.5,-38.6), (57.65,0.5), (57.65,-38.6), in assembly XY. These need
  internal radii/reliefs with keycap clearance rechecked. Its 5 mm thickness
  and through-opening permit opposite-face approaches in principle;
  workholding, complete toolpaths and hole approaches have not been proved.
- Rear USB centre approach: Ø3 mm cutter with 8 mm cutting length and Ø6 mm
  shank clears from Y3.22574 outward; Ø4 mm clips the 3.81 mm-high throat
  (0.0775 mm³ nominal intersection). This validates one centre approach,
  not the entire opening. Button slot R0.95 and support roots R1 remain
  small-radius finishing requirements; cutter choice/reach needs shop review.
- Tool-holder envelope, fixturing, feeds, deflection, complete surface
  accessibility, and five-axis/special undercut-tool options were not tested.
  No machining-ready claim. No geometry changed during screening.

Next design choice: eliminate the undershelf undercuts, or move the shelf
function to a separate printed/removable carrier while machining the frame
and bezel. Simply making the inner walls vertical requires checking bottom
wall thickness and all board/boss clearances before adopting it. The outer
7° appearance need not be changed as a starting assumption.

M2×4 remains the upper screw target: Z20.96 seat gives 2.10 mm nominal bezel
insert engagement and 1.90 mm blind-tip clearance at the 0.40 mm joint gap.
Bottom and controller M2×4 mounts remain modeled; all eleven screws use the
same length in the prototype BOM.

All six keycap references clear the 5 mm bezel both at rest
and with a provisional 4 mm downward translation; this is a reference-model
clearance check, not validation of purchased keycaps or switch travel.

The bottom plate has four Ø5 mm corner ears at (-3.45, 3.45), (60.60, 3.45),
(-3.45, -41.55), and (60.60, -41.55) mm. These have Ø2.4 mm clearance holes
and Ø3.9 × 4 mm underside head recesses, leaving 1.5 mm above each head seat
at Z-1.50. M2×4 tips reach Z2.50, engaging 2.20 mm of the frame inserts.
The frame has Ø5.6 mm lower reliefs from Z=-5.5 to +0.3 mm and four Ø6.5 mm
insert bosses from Z=0.3 to 5.3 mm, with Ø3.2 × 4 mm bores entered from below.
These lower frame mounts and all controller mounts were preserved when the
bezel mount pattern was changed. Physical screw-fit validation, locating
shoulders and controlled case-joint gasket compression remain
unfinished. Do not treat the current geometry as a complete fastening or
printable assembly release.

### Space allowance (current PCB baseline)

#### Rear USB opening — 2026-11-16

For the PETG prototype, cut directly into the frame; retain a separate plastic
rear insert as the later aluminum/wood case target. `USB opening sketch` is
fully constrained on Frame's XZ plane, with editable width 9.54 mm, height
3.81 mm, corner radius 1.6 mm and center X16.5438 / Z4.581 mm. `USB opening`
pockets 14 mm toward +Y from Y0. Centering now uses the connector's front rim
at Z2.976..6.186 mm (3.21 mm high), not its full 4.20 mm shell envelope,
which included lower mounting geometry and put the earlier center 0.495 mm
too low. The new throat adds 0.30 mm nominal clearance around the front rim.

The complete controller reference and both post/insert sketches moved +1.65 mm
in assembly Y; KiCad source files and switchboard/plate placement are unchanged.
Post and insert centers are now (3.20,-1.75), (34.80,-8.85), (3.20,-30.15) mm.
The planned +2 mm shift left only 0.105 mm controller/frame clearance near a
corner boss; +1.65 mm retains 0.311 mm. Frame/carrier clearance remains 0.30 mm.
Frame and bottom remain valid single solids; no controller intersections with
the frame, bottom, plate or switchboard. The central cable path is clear.
The port shell is approximately 8.94 × 4.20 mm overall, with a front rim
8.94 × 3.21 mm at Y2.92564. Molded cable housing entry/seating remains relevant;
no cable is selected or measured, so broad compatibility is a design intent,
not a universal fit claim. Reference XIAO/USB model accuracy
and actual cable seating still require prototype checks.

I preferred the stepped appearance after comparing a continuous taper.
Final geometry retains corrected center X16.5438/Z4.581 throughout: integral
`USB tunnel`, outer 14.4 × 9.4 mm R2.7, Y3.22564..7.30, with the close-fitting
9.54 × 3.81 mm R1.6 throat starting 0.30 mm in front of the rim. `USB cable
passage` pockets a 12 × 7 mm R1.5 opening from Y3.72564 outward to Y14,
leaving a 0.50 mm inner masking lip. `USB outer recess` pockets a 14 × 9 mm
R2 opening from Y7.40 to Y14. The continuous-taper trial was removed.
The slightly adjusted outer recess floor retains about 1.54 mm wall at the
upper edge after the centering correction. All sketches are fully constrained;
frame remains a valid single solid with no board/plate/bottom/bezel
intersections. Button running clearance remains 0.30 mm. Actual cable seating
still needs a printed-fit test, including the narrower throat and stepped
housing path. Corrected position and minimal rim clearance are retained.

#### Power slider — 2026-11-16

Separate `Power Button` Body: fully constrained 3.5 × 9.25 mm XY stem sketch,
X31.85..35.35 / Y1.25..10.50 mm, padded 3.5 mm from Z2.345 to 5.845 mm.
A fully constrained socket sketch at Y1.25 cuts 1.8 mm toward +Y, centered
X33.60 / Z4.095 mm. Its 1.6 × 1.6 mm square opening surrounds the nominal
1.5 × 1.5 mm reference actuator with 0.05 mm clearance per side and 0.30 mm
nominal axial clearance at the blind end. This is a print-fit starting point;
grip/retention is not established by positive CAD clearance. I selected
outside-in insertion without an internal retaining flange. The socket may need
fit adjustment after printing. Long stem edges have R0.65 fillets; the exposed
tip has R0.35 fillets.

`Power slider slot sketch` in Frame is fully constrained: rounded 6.1 × 4.1 mm,
R0.95, center X32.60 / Z4.095 mm; `Power slider slot` pockets 14 mm toward +Y.
The switch's [C&K JS-series drawing, page 4](https://www.ckswitches.com/media/1422/js.pdf)
specifies 2 mm travel for JS102011SAQN. The reference shows the actuator at
X33.60; the other position is provisionally X31.60. Checked button positions
at 0, -0.5, -1, -1.5 and -2 mm along X: no frame intersection and 0.30 mm
running clearance. Button/frame remain valid single solids. No nominal button
intersection with controller, upper board, plate, bezel or bottom; the faceted
switch reference also has no intersecting faces with the button socket.
Actual switch seating, travel direction, print tolerances and outside-in
assembly/retention need a physical test. This is not a force or wear analysis.

Cosmetic slider update: `Button face` adds a 10 × 6 mm R1 rounded face centered
at X33.60/Z4.095, padded from Y8.30 to 10.50 mm; exposed perimeter fillet R0.35.
Frame's `Button channel` is 12.6 × 6.6 mm R1.3, centered X32.60/Z4.095,
recessed from the outside to Y8.00. Face overlaps the inner slot in both switch
positions, screening direct views into the case, while leaving 0.30 mm running
clearance across the sampled full 2 mm travel. This external face still passes
through its larger channel from outside; no internal retaining flange added.
All four additional sketches are fully constrained, button/frame valid single
solids, and the frame remains clear of both boards, plate, bezel and bottom.

- Controller PCB: **58.00 × 35.00 mm**, **R1 mm corners**, nominal **1.6 mm** thick, including the battery support area.
- Three controller mounting holes: **H1–H3, 2.2 mm holes for M2 screws**. Screw length, head clearance and standoffs are not selected.
- Nominal six-key allocation: **57.15 × 38.1 mm**, excluding the surrounding lip.
- Provisional usable bottom interior: **about 58 × 35 mm**. This is a proposed requirement, not an existing case measurement. The surrounding lip must make enough room for walls and taper.
- Selected battery packaging reference: protected EEMB LP401730, **32 × 17.5 × 4.3 mm**, excluding loose leads/plug. Start CAD with a **20 × 35 × 6.5 mm** battery reservation, plus a separate accessible connector/wire path. This reservation is an engineering allowance, not a supplier fit guarantee.
- The final placement, outline and Molex revision are routed and pass configured DRC/ERC with no unconnected/parity items. Earlier placement-only results are historical.

The clear floor must accommodate those rectangles inside the tapered walls and corner radii, including screw bosses, connectors, cable exits and antenna clearance. Height must account for the XIAO, connectors, solder joints, upper switch pins/hot-swap sockets, gasket movement and battery clearance. Side-by-side fit is plausible but not yet checked in CAD. Do not compress the battery or put it in the antenna exclusion area.

## Controller PCB connections

Net labels connect matching names within the schematic. The following is the current interface; preserve it unless both boards and firmware are updated together.

| J1 pin | Net | XIAO connection |
| --- | --- | --- |
| 1 | GND | Module ground |
| 2 | SR_LATCH | D7, footprint pad 8 |
| 3 | SR_CLK | D8, footprint pad 9 |
| 4 | SR_DATA | D10, footprint pad 11 |
| 5 | ROW3 | D3, footprint pad 4 |
| 6 | ROW2 | D2, footprint pad 3 |
| 7 | ROW1 | D1, footprint pad 2 |
| 8 | ROW0 | D0, footprint pad 1 |
| 9 | 3V3 | 3V3_OUT, footprint pad 12 |
| 10 | GND | Module ground |

Both J1 connectors now use **XUNPU FPC-0.5FX-10PWBH10 / C5343257**, 10 contacts at 0.5 mm pitch, bottom contacts, nominal 1 mm closed height and 0.3 mm cable ends. Both schematics and PCBs were converted on 2026-11-15, with the numbered signal table above preserved. The project-local footprint uses the manufacturer-recommended land pattern: 0.30 × 0.65 mm signal lands and 0.30 × 1.15 mm mounting lands. The connector numbering convention and model limitations are recorded in [the local library notes](../pcb/footprints/vibekbd.pretty/README.txt).

Both cable exits face the lower edge in each board's top view. Controller J1 is at **(142.200, 94.100) mm, 0°, F.Cu**; switchboard J1 is at **(125.490, 87.850) mm, 180°, B.Cu**. Controller J1 is below the XIAO toward the left, at my final placement: its closed body front is **4.118 mm inside** the lower edge, with **4.515 mm mounting-pad copper clearance**. The switchboard retains **1.168 mm body-front inset** and **1.565 mm mounting-pad copper clearance**. Both remain parallel with cable exits toward +Y; the final cable needs a loose loop to accommodate the lateral offset between these parallel headers. Latch opening, cable insertion and floating travel still need mechanical validation. Vertical offsets can be accommodated with a loose cable loop; do not tension the cable or use it to locate the boards. Cable length and same/opposite-face contact orientation remain pending the final stack arrangement. Verify controller pin N to switchboard pin N by continuity before applying power; an end-to-end reversal could put power on a signal pin.

J2 is now **Molex PicoBlade 53261-0271 / 532610271**, right-angle SMT, 1.25 mm pitch, at **(155.200,88.575) mm, 90°, F.Cu**, mating toward the battery on the right. Pin 1 remains BAT_POS and pin 2 remains GND; all battery power/switch nets are preserved. The schematic and project-local footprint assignment match. The selected pack's gallery labels its plug Molex 51021-0200. Check delivered-pack polarity against the numbered header before connecting; factory sourcing/placement availability for this replacement remains pending. No adapter or battery-lead soldering is planned.


SW1 is a true latching slide switch: **pin 2 common = BAT_POS; pin 1 = BAT_SWITCHED; pin 3 unused**. U1 pad 28 receives BAT_SWITCHED; U1 pad 29 is GND. Do not replace it with a momentary button without adding a suitable power-control circuit.

U1 ground pad 13, underside ground pad 27 and battery ground pad 29 are connected to GND. For hand assembly, **pad 27 may remain unsoldered**: the accessible side GND pad 13 provides the module-to-carrier ground connection. This hidden duplicate ground contact needs no access-hole modification. SWDIO, SWDCLK and EN are unused in the current carrier schematic and need no soldering for normal operation. No-connect marks are intentional. Hand-solder access clarified on 2026-11-27 after the PCBs arrived; no electrical/geometry change.

## Board project names

The controller project is `pcb/controller/controller.kicad_pro`, with matching schematic and PCB filenames. The second project is `pcb/switchboard/switchboard.kicad_pro`, with matching schematic and PCB filenames; its schematic, routed PCB and rounded outline pass the current electrical/geometry checks; assembled mechanical/RF validation and fabrication release remain pending. The top-level `kbd` workspace remains the overall macropad project.

## Switch PCB plan

Use a diode matrix with rows sensed by XIAO GPIO and columns driven through 74HC595 outputs. The cable carries ground, 3V3, serial data, clock, latch and four row signals. The six-key board uses two rows and three columns; decide how unused rows and shift-register outputs are configured during firmware design.

One 74HC595 provides eight outputs for the first board. Four daisy-chained devices could provide 32 columns × 4 rows = 128 matrix positions using the same cable signals. This arithmetic establishes capacity only; timing, wake behavior, pin configuration and firmware support still require testing.

Each key needs a diode for multi-key operation without ghosting. Confirm diode direction against the ZMK scan direction before laying out the switch PCB. Hot-swap sockets are required. The selected switch and socket must have matching footprints; the current goal is MX compatibility, not Kailh Choc low-profile geometry. Kailh is also a manufacturer of MX-compatible products, so brand alone does not identify a footprint.

Add **100 nF ceramic VCC-to-GND decoupling at each 74HC595**. A **1–4.7 µF** input bulk capacitor is optional depending on cable length and loads. The XIAO already includes its own regulator and local decoupling; no additional carrier regulator/filter is currently planned.

### Switchboard implementation and verification — 2026-11-15

The switchboard is placed, routed, outlined and electrically checked as a prototype. It uses six Kailh CPG151101S11 MX hot-swap sockets on the bottom, with switches inserting from the top. Switch centers are on a 19.05 mm grid. D1–D6, U1, C1 and J1 are also on the bottom. U1 sits between rows, C1 is close to its supply pin, and each diode is beside its corresponding socket. Top and bottom 3D views were reviewed; the actual switches, plate and lower electronics still need a combined mechanical model.

The rounded outline is now **57.150 × 38.100 mm**, with **1 mm corner radii**, x=96.915..154.065 and y=54.7..92.8 mm. The old 6.535 mm right-hand connector strip was removed. The 19.05 mm switch grid is unchanged. J1 sits below the middle key on B.Cu; D5 moved 2 mm right to (135.49,85.275) mm. No hard-mount holes were added to the floating switch assembly. Plug/latch access, cable bend, relative board alignment, floating travel and the case still require CAD/physical validation.

Electrical routing comprises **164 segments and 19 through vias** (0.7 mm diameter / 0.3 mm drill). Signals and FFC supply/ground escapes are 0.2 mm; the local U1-to-C1 supply link retains 0.3 mm segments. All rows, columns, register control signals and power connections are routed. The trimmed and filled bottom GND plane uses 0.2 mm clearance/minimum thickness, 0.25 mm thermal gaps and 0.3 mm spokes. The two small FFC ground pads use solid zone connections to avoid starved thermals. Ground bridges keep the fill in one connected outline, with isolated copper removal enabled. The plane remains provisional until the upper board is registered to the controller antenna; no upper-board RF keepout position has been invented without that alignment.

All 15 footprint assignments now use the **project-local `vibekbd` library** in `../pcb/footprints/vibekbd.pretty/`. These variants preserve hole positions, numbering and model transforms. The twelve socket PTH pads increased from 3.3 to **3.4 mm copper diameter** around unchanged **3.0 mm drills**, giving **0.20 mm annular rings**. The original 0.15 mm rings were below JLCPCB's published two-layer absolute minimum. Silkscreen graphic widths are at least 0.15 mm. C1's former library mismatch was traced to 1 nm rounding drift in drawing coordinates and corrected; no pad change was needed for C1. One column route moved by 0.1 mm to preserve clearance to the enlarged ring. Global libraries were unchanged. The controller was subsequently rerouted for its matching FFC connector, preserving every numbered net assignment. Both PCBs carry the front-silkscreen title `vibekbd v1` (1.0 mm text, 0.15 mm stroke); project filenames remain `controller` and `switchboard`.

The socket STEP was copied unchanged to `../pcb/models/HS_CPG151101S11_MX.step` and is referenced using `${KIPRJMOD}`. This resolves the old `${KICAD8_3RD_PARTY}` dependency. [Footprint provenance](../pcb/footprints/vibekbd.pretty/README.txt) and [model source](../pcb/models/SOURCES.txt) are recorded locally. Other switchboard models still use the standard KiCad 10 model directory. The socket model is not a model of the selected switch or a guarantee of full assembly fit.

Switchboard rules were strengthened to 0.20 mm minimum annular width, 0.45 mm hole-to-hole clearance, 0.15 mm silkscreen clearance/stroke and 1.0 mm minimum text height. The 0.2 mm track width, 0.5 mm copper-to-edge clearance, 0.25 mm hole-to-copper clearance and 0.3 mm minimum through drill were retained. Existing rule severities and exclusions were preserved; no checks were disabled to obtain a clean result.

Final saved-board DRC (local report), including zone refill and schematic parity: **0 violations, 0 unconnected items, 0 schematic parity issues**. Schematic ERC (local report): **0 violations**. This establishes electrical and configured geometry checks, not fabrication release.

### Switchboard JLCPCB capability review

The local review assumes **two-layer FR-4, nominal 1.6 mm, 1 oz outer copper**, a routed outline and ordinary through vias. Green mask and ENIG are the proposed prototype finish options; the order has not been released. Do not switch to 2 oz copper without revisiting the annular rings. [JLCPCB's rigid-board capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) and [ordering instructions](https://jlcpcb.com/help/article/instructions-for-ordering) were checked on 2026-11-14.

| Feature | Saved switchboard | Capability comparison |
| --- | --- | --- |
| Track width / different-net clearance | 0.20 / at least 0.20 mm | Above the published 0.10 / 0.10 mm for two-layer 1 oz |
| PTH annular ring | 0.20 mm | Meets listed 0.20 mm capability; above 0.18 mm absolute minimum, below the 0.25 mm preference |
| Via drill / copper diameter | 0.30 / 0.70 mm | Standard mechanical through-via geometry |
| Socket plated holes | 12 × 3.00 mm | Round drills; no plated slots |
| NPTH | 12 × 1.75 mm; 6 × 3.9878 mm | Above 0.50 mm published minimum; exported largest tool is 3.988 mm |
| Closest drill-edge spacing | 0.464806 mm | Above 0.45 mm pad-hole requirement |
| Copper-to-outline clearance | At least 0.50 mm, checked by DRC | Above 0.20 mm routed-edge capability |
| Printed text / legend strokes | At least 1.0 / 0.15 mm | Checked against published legend limits |
| Slots, internal windows, castellations | None | The controller's unconfirmed window is absent from this board |

Measured geometry and board hash (local report) bind this review to the checked board revision. A prior local fabrication export contained seven RS-274X Gerbers, separate metric Excellon PTH/NPTH drills, drill maps and a manifest. These generated review files were removed during repository cleanup; regenerate them from the current PCB before final review. Profile continuity and the 35 plated / 18 non-plated drill counts were inspected for that earlier revision; the current board has 31 plated / 18 non-plated drills and needs fresh fabrication outputs. Export options follow [JLCPCB's KiCad guidance](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9). Full independent Gerber-viewer/CAM review and JLCPCB acceptance remain pending; no design files were uploaded and no order was placed.

The remaining release gates are case/plate/socket fit, connector/cable access, controller/battery clearance, antenna exclusion across the assembled stack, exact component procurement, firmware/functional testing and final fabrication-output review. The controller's internal castellated window still needs separate fab confirmation. JLCPCB assembly of the switchboard has not been qualified by this bare-board capability review.

## Battery wire connection and JLCPCB files — 2026-11-16

I chose to remove the carrier's internal castellations after the quote increased
from about US$5 to US$50 with that feature. The wire fallback is now
**implemented**, superseding the earlier decision to keep castellations pending
confirmation. Both boards should be quoted with **Castellated Holes: No**.
The XIAO module's own side castellations are still soldered onto ordinary carrier
SMD lands; they do not require castellated holes in our carrier PCB.

Controller U1 carrier pads **28 = BAT_SWITCHED** and **29 = GND** are now
bottom-only, undrilled **1.4 × 1.6 mm** rounded solder lands, centered at
KiCad **(139.172512,81.000)** and **(141.172512,81.000) mm**. They have no
paste openings. The two former 0.8 mm plated drills are removed. Two ordinary
0.7/0.3 mm vias connect the relocated lands to the existing power/ground
routing. The bottom labels remain B+ and GND; B+ is switched positive, not
raw BAT_POS. Charging still requires the power switch ON.

The unplated access window is **5 × 3.872823 mm, R0.5 corners**,
KiCad **X137.670..142.670, Y82.400..86.272823**. It fully exposes the original
module contact centers at Y83.272823; no drill or copper pad crosses its edge.
Land-to-window clearance is at least **0.6 mm**. After tacking the XIAO's side
pads, use two short insulated wires from the bottom lands through the window
to the actual module battery contacts. Buy a short length of flexible insulated
28–30 AWG hookup wire; cut to fit, strip only the ends and keep the joints
low enough to clear the bottom liner/case. Actual solder access, wire restraint,
module seating and continuity/polarity still need a physical assembly trial.

The controller retains its **58 × 35 mm** outer outline and all component,
mounting-hole, battery and antenna locations. Only the battery pad fanout,
window and nearby bottom labels changed. The board now has **136 segments
and 22 ordinary vias**. Existing zone settings, antenna keepout, U1 pads 1–27,
model transforms, net assignments and unrelated routing were preserved.
The pre-change snapshot was pruned after I accepted the current state; one current-PCB recovery snapshot remains under `.cache/backups/`.

Current JLC package:
`build/jlcpcb/` (generated, ignored).
It replaces the earlier castellated export; replace any previously uploaded
controller ZIP with the current one. Regenerate with `task pcb:export`.
The public folder contains only the two Gerber/drill ZIPs plus an `assembly/`
folder with the factory BOM/CPL CSVs. Raw layers, assembly SVGs and checks
remain in `.cache/jlcpcb/`, with only the latest run retained. Controller: **3 top placements**;
switchboard: **9 bottom placements**. Manual XIAO/socket stencil paste is omitted
in export copies only. No design files were uploaded or ordered by this workflow.

Both boards pass configured **DRC, unconnected, schematic parity and ERC checks
with zero issues**. File sets, ZIP integrity, BOM/CPL membership, placement
sides/bounds, stencil aperture counts and closed profile graphs pass. Controller:
**22 PTH (all 0.3 mm vias), 5 NPTH**, two profile contours (outline and window),
no castellated pads. Switchboard remains **31 PTH / 18 NPTH**. Bottom 3D
review shows separated solder lands and a rounded access window. Existing rule
exclusions/settings are unchanged; this is not a physical soldering trial.

Target single-side Economic assembly for both boards; the castellation-driven
Standard-PCBA requirement is removed. Normal rails/panel needs and acceptance
remain for JLC's quote review. **Lead-free HASL** is the budget finish to quote;
ENIG is optional if JLC's 0.5 mm FFC assembly review requires the flatter finish.
Review processed production files and JLC's actual placement preview before
release. Native KiCad rotations/origins are retained; check FFC contact/body
alignment, diode cathodes and SOIC pin 1. No guessed JLC library offsets are used.

## BOM and assembly sourcing audit — 2026-11-16

I want JLCPCB to place the available PCB components, and I will solder the XIAO myself. The following stock and assembly-service information was rechecked on 2026-11-16 on the **live rendered JLCPCB product pages**, rather than inferred from LCSC stock or a generic assembly banner. Inventory is a snapshot, not reserved. This table supersedes the November 14 selection of a JST SH battery header: the implemented battery header is now Molex PicoBlade.

| Part / reference | Qty per keyboard | Selected part / JLC code | Available order quantity at check | Assembly plan |
| --- | --- | --- | --- | --- |
| FFC connectors, both J1s | 2 | [XUNPU FPC-0.5FX-10PWBH10 / C5343257](https://jlcpcb.com/partdetail/XUNPU-FPC_0_5FX10PWBH10/C5343257) | 567 | Extended; JLC SMT, Economic or Standard. Implemented on both boards; cable/assembly checks pending |
| Controller power switch SW1 | 1 | [C&K JS102011SAQN / C221660](https://jlcpcb.com/partdetail/CK-JS102011SAQN/C221660) | 2,271 | Extended; JLC SMT, Economic or Standard |
| Controller battery header J2 | 1 | [Molex 532610271 / C177225](https://jlcpcb.com/partdetail/Molex-532610271/C177225) | 16,476 | Extended; JLC SMT, Economic or Standard; matches the implemented 1.25 mm PicoBlade header |
| Switchboard register U1 | 1 | [Nexperia 74HC595D,118 / C5947](https://jlcpcb.com/partdetail/Nexperia-74HC595D118/C5947) | 312,393 | Basic; JLC SMT, Economic or Standard |
| Switchboard diodes D1–D6 | 6 | [ST(Semtech) 1N4148W / C81598](https://jlcpcb.com/partdetail/1N4148W/C81598) | 2,761,727 | Basic; JLC SMT, Economic or Standard |
| Switchboard C1 | 1 | [YAGEO CC0805KRX7R9BB104 / C49678](https://jlcpcb.com/partdetail/C49678) | 20,080,458 | Basic; 100 nF, 50 V, X7R, ±10%, 0805; JLC SMT |
| Genuine Kailh sockets MX1–MX6 | 6 | [CPG151101S11 / C2803348](https://jlcpcb.com/partdetail/Kailh-CPG151101S11/C2803348) | 0 | Hand solder. JLC lists Standard Only and zero stock |
| Genuine Kailh alternative, not an extra part | — | [CPG151101S11-16 / C5156480](https://jlcpcb.com/partdetail/Kailh-CPG151101S1116/C5156480) | 0 | Also Standard Only and zero stock; no alternate-brand socket selected |

The Nexperia **HC** register is selected in place of the tentative TI procurement choice: its 2–6 V operating range, HC logic family, pinout and narrow SOIC-16 package suit this design. Do not silently substitute a 5 V HCT device. This audit records exact procurement choices; the current generic schematic values do not yet constitute an order-ready BOM/CPL. Both J1 footprints now match the selected FFC land pattern. Final BOM/CPL, cable mapping, latch access and the assembly preview still require review.

Expected personal soldering: **one XIAO and six genuine Kailh sockets**, plus two short insulated battery-contact wires. JLC can assemble the two FFC connectors, slide switch, battery header, register, six diodes and decoupling capacitor from the stocked selections. The factory parts would be on the controller top and switchboard bottom. Catalogue assembly support is not approval of the whole PCB/order.

The former castellated controller required a Standard-PCBA review. The
current carrier has no castellated holes: target **single-side Economic PCBA
for both boards**, with the XIAO and sockets omitted from factory assembly.
Normal panel/rail requirements, feeder fees, attrition and final placement
review remain subject to the actual quote. Component catalogue support is
not approval of the entire order.

Other BOM items are final manual assembly, rather than PCB placement: six MX mechanical switches, six keycaps, one flat cable, one protected LiPo with matching lead, plate, gaskets/foam, aluminum case/rear panel, M2 hardware and the decorative power actuator. Exact switch/keycap SKUs remain unselected; the selected provisional FFC purchase length is 50 mm; I checked cable fit and contact orientation in another chat. Use the current v4 mechanical purchasing BOM below for fasteners, feet and foam. EEMB LP401730 is selected for battery sizing below; no lead adapter is needed with the implemented Molex header, but actual polarity and first-unit charge-current checks remain pending. The optional 1–4.7 µF bulk capacitor is not fitted and is not included in the current factory BOM. No parts were purchased/reserved, no design files uploaded and no quote/order submitted.

### Battery-contact wire assembly

I chose and implemented the wire-pad option on 2026-11-16 to avoid the
castellation surcharge. Two short insulated wires connect the carrier's
bottom B+ (BAT_SWITCHED) and GND lands to the XIAO underside battery contacts
through an ordinary unplated window. The power switch remains in the battery
positive path. See the current geometry and assembly sequence above.

The earlier 2026-11-14 decision to retain castellations is superseded. Do not
restore plated half-holes or enable the castellated-hole ordering option.

### Personal purchases and order readiness

#### Electronics shopping list — 2026-11-16

Quantities below are for **one keyboard**, not the PCB fabrication batch.

| Buy yourself | Quantity | Selection / status | Installation |
| --- | ---: | --- | --- |
| Seeed Studio XIAO nRF52840 Plus, non-Sense | 1 | Selected module; preserve the Plus variant | Hand solder side castellations and two short underside battery wires |
| Genuine Kailh CPG151101S11 MX hot-swap sockets | 6; buy a pack of 10 for spares | Selected; JLC stock remains zero for this and the genuine -16 alternative | Hand solder six sockets |
| Protected EEMB LP401730, 3.7 V, 150 mAh | 1 pack used per keyboard | [Selected Amazon Sweden listing B08HH2VLZ7](https://www.amazon.se/dp/B08HH2VLZ7/), previously a four-pack; finished body 32 × 17.5 × 4.3 mm and Molex 51021-0200 lead. Reconfirm supplied variant/pack quantity | Plug into J2 after checking polarity; battery-safe mounting adhesive still to select |
| Full-height MX Brown switches | 6 | Exact SKU pending; current CAD uses a Gateron G Pro 3.0 Brown reference, not a confirmed purchase | Push into plate/sockets; no solder |
| MX-stem 1u keycaps | 6 | Exact SKU/profile pending; current CAD uses uniform DSA reference caps | Push fit; no solder |
| FFC cable, 10 conductors, 0.5 mm pitch, nominal 0.3 mm contact-end thickness | 1 | **50 mm selected provisionally from available 30/50 mm options**, updated on 2026-11-17; I checked fit/contact orientation in another chat. Carry that verified orientation into the exact purchase SKU; its same/opposite-side designation is not recorded here. Require pin N → pin N | Plug into both J1 latches; no solder |
| Flexible insulated hookup wire | Short length | 28–30 AWG, two pieces cut to fit the battery-contact gap; no battery-pack lead adapter needed | Hand solder carrier B+ / GND to XIAO underside contacts |
| USB-C data cable | 1 if needed | For UF2 flashing, USB operation and charging | Plug in |

Do **not** separately buy the small factory-fitted SMT parts: JLC's planned
placements total **12 per keyboard** (controller 3, switchboard 9). The
battery reference footprint and mounting holes are not additional components.
No home reflow oven is needed for this assembly plan. Have a suitable soldering
iron, flux, solder, tweezers and a multimeter for the manual joints/polarity check.

Saved-board checks repeated on 2026-11-16: both boards have **0 configured
DRC violations, 0 unconnected items, 0 schematic parity issues and 0 ERC
violations**. Zones were refilled for the read-only checks; PCB sources and
existing rule settings/exclusions were not changed. This is electrical
validation, not a review of the current case or manufacturing outputs.

Manual assembly remains an optional cost comparison, not a changed decision:
the 12 factory placements are six SOD-123 diodes, one 0805 capacitor, one
SOIC-16 register, two 0.5 mm-pitch FFC connectors, one slide switch and one
Molex header. The FFC connectors are the most demanding manual soldering
items. No current assembly quote exists, so setup/feeder savings versus loose
parts, shipping and tools have not been calculated.

I replaced the internal castellations with the wire connection on 2026-11-16.
The earlier fab-confirmation question no longer applies to this revision.
Review the updated fabrication files and assembly placement before ordering;
physical battery-wire fit and soldering remain prototype checks.

#### V4 FFC visual reference — 2026-11-17

I can buy 30 or 50 mm cables. **50 mm is selected as the provisional purchase
length**: the earlier 40 mm estimate is an intermediate size, not available
from this choice. The provisional connector entries are 17.58 mm apart;
a compact loop needs approximately 30 mm exposed plus an assumed 3 mm
inserted at each end (about 36 mm total). Therefore 30 mm is likely too short.
A 50 mm cable leaves approximately 14 mm extra to store in a gentle sideways
loop. That extra length is service slack, not a 50 mm diameter loop.

The V4 **FFC 50 mm (visual reference)** was rebuilt with a smoother ribbon
orientation. Its modeled centerline is 50 mm including the assumed inserted
ends; 44 mm lies between the mouths. It illustrates slack storage rather
than a minimum-length route. Reference width is 5.5 mm, body thickness
0.15 mm; specified cable is 10 conductors, 0.5 mm pitch, compatible 0.3 mm
contact ends. Entry/insertion dimensions use closed-envelope connector
placeholders. Minimum bend radius, twist/developability, latch/service access,
clearance and physical fit remain unverified. My separately checked contact
orientation must be carried into the exact purchase SKU. No cable was ordered.

#### Current v4 mechanical purchasing BOM — 2026-11-17

Use this consolidated list for `case/v4/case-v4.FCStd` (upright walls,
4° upper deck). The v1 PETG/heat-set list below is historical for that separate
printing candidate. These quantities match the current v4 design; physical
fastener, foam, printed-part and machining validation remain pending.

| Item / use | Required per keyboard | Specification / reference | Suggested quantity with spares |
| --- | ---: | --- | ---: |
| All screws: controller, rear insert and shell | **9** (controller 3 + insert 2 + shell 4) | [PDKKFF M2×4 black carbon-steel button/lens head, hex socket; Amazon B0FVT11R5L](https://www.amazon.se/dp/B0FVT11R5L/) | Selected 60-piece screw pack; included nuts and steel washers unused |
| Case-joint spacing washers | **4** | [Nylon OD5 × ID2.7 × 0.5 mm; Accu HPW-2.7-5-0.5-N](https://www.accu.co.uk/metric-flat-washers/465915-HPW-2-7-5-0-5-N) | 10 |
| Adhesive rubber-like feet | **4** | [3M Bumpon SJ5402, opaque black, Ø7.9 × 2.2 mm](https://www.3m.com/3M/en_US/p/dc/v000093481/); nominal envelope matches the modeled feet | At least 8 for servicing/spares; verify pack size |
| Plate gaskets, case-joint pads and bottom liner | **1 sheet total** | [MaxCustom PORON MC-10197 / MaxGaming 27673, 90 × 130 × 2 mm](https://www.maxgaming.se/sv/silencing-foam/case-foam-poron-9x13x02cm) | 1 sheet |

Total screws: **9**, all M2×0.4, measured under the head. Reference head
envelope is Ø3.5 × 1.3 mm; equivalents must match the head as well as thread
and length. Machined shells use tapped M2 holes, with **no heat-set inserts**.
The four nylon washers are case-joint spacers, not additional screw-head
washers. The selected pack uses a hex/Allen drive, not T6; verify the actual
hex size and use about 26 mm of slim reach for the rear wells;
actual tool/holder access must be checked before buying a driver.

**Printed-prototype insert option (additional to the screw BOM):**

| Item | Planned use per printed keyboard | Selection / source | Spares |
| --- | ---: | --- | --- |
| M2 brass heat-set inserts | **9 target**: controller 3 + Top Case 4 + rear-insert mounts 2 | [CNC Kitchen M2×3 mm, TC-M2x3,0](https://cnckitchen.store/products/heat-set-insert-m2-x-3-100-pieces); [3DJake Sweden](https://www.3djake.se/cnc-kitchen/gaenginsats-m2-standard) | Allow at least 20 for coupons/spares; linked pack contains 100 |

The selected standard insert is **3.0 mm long, Ø3.6 mm outside**, with a
manufacturer reference **Ø3.2 mm installation hole** and **1.3 mm minimum
surrounding wall**. For a blind seat, reserve at least 4 mm hole depth as the
starting design allowance, then verify with the actual insert and PETG coupon.
Use an M2-compatible heat-set tip if not already owned; no new tool purchased.

This is a **print-variant purchasing/design target**, not a statement that the
machined v4 CAD already accepts these inserts. The current Ø1.6 tap pilots
must become insert seats, with seating direction, wall thickness, iron access,
fastener engagement and local clearance rechecked. Three controller posts
and four upper mounts are the intended standard-insert locations. The two
rear-insert mounts are through a **2.5 mm floor**: a 3 mm insert and 4 mm blind
seat cannot fit flush there as drawn. Those two printed mounts require a
local redesign, or a separately selected shorter insert; do not assume an
unverified short M2 variant is interchangeable. Nine standard inserts become
the actual used count only if that redesign accommodates the same family.
Until then, seven standard locations are selected and two are provisional.

Keep the machined-shell version on tapped holes. Make a dedicated printed
variant before producing assembly-ready print files; no insert-seat CAD
conversion was performed by this BOM update. Keep the listed screw sizes as
the baseline, then verify engagement again after choosing the print seats.

Cut the single PORON sheet into:

- **8 plate pads:** 6 × 2.5 × 2 mm free thickness (four upper, four lower).
- **4 case-joint pads:** 5 × 2.5 × 2 mm free thickness.
- **1 bottom liner:** start with an approximately 68 × 49 mm blank, then trim
  to the actual cavity and relieve posts, screws, solder protrusions and wires.
  Final liner outline is not modeled/validated yet; keep it removable initially.

That is **12 gasket pads plus one liner**, all from the same 2 mm sheet. All
pads are represented at 1.5 mm installed thickness (provisional 25%
compression), while the liner remains nominally 2 mm in the 3 mm gap beneath
the level controller. Sheet area is ample for these nominal cut pieces and
offcuts, but plan cutting waste and avoid covering solder/wire access.

Exact PORON grade, adhesive backing and delivered thickness are still
unconfirmed. Confirm backing before choosing thin adhesive; extra tape
thickness affects compression and is not yet a selected BOM item. Feet have
their own adhesive and cover the main wells; removal may require replacement
feet. No separate silicone sheet is selected: current joint pads reuse PORON,
with nylon spacing stops. No parts were ordered. Sources are dimensional
references; current stock, pack quantities and delivered prices need checking.

#### Historical v1 enclosure screws and inserts — 2026-11-16

Purchasing BOM for one PETG prototype, based on the saved FreeCAD mounting
geometry. **Not purchased; physical fit and final case-joint compression are
not yet validated.** All threads are metric M2 × 0.4; screw length is measured
under the head. All three mounting sets use **one screw size: M2 × 4 mm**.
The nominal upper head/shaft envelopes clear at all four access positions;
physical print, assembly and driver-access checks remain pending.

| Use | Specification / purchasing reference | Used per keyboard | Suggested buy quantity |
| --- | --- | ---: | ---: |
| Controller, bottom plate and bezel | [M2 × 4 mm button head, A2 stainless, T6; Accu SHB-M2-4-A2](https://www.accu.co.uk/torx-button-screws/596258-SHB-M2-4-A2) | **11**: controller 3 + bottom 4 + bezel 4 | 20 |
| All three mounting sets | [CNC Kitchen M2 × 3 mm heat-set brass inserts, TC-M2x3,0](https://cnckitchen.store/products/heat-set-insert-m2-x-3-100-pieces); [Swedish storefront: 3DJake](https://www.3djake.se/cnc-kitchen/gaenginsats-m2-standard) | **11**: controller 3 + frame 4 + bezel 4 | At least 20 including test/spares; linked product is a 100-pack |

Screw references specify button heads approximately **Ø3.5 × 1.3 mm**, based
on ISO 7380-1. These fit the current Ø3.9 bottom and upper head clearances. Do not silently substitute flanged button heads, countersunk
heads, taller pan heads or a generic assortment with unspecified head sizes.
Accu links are dimensional/purchasing references, not a lowest-delivered-price
selection for Sweden; equivalents with matching thread, length and head
dimensions can be sourced locally. No current price or delivery is reserved.

Insert geometry must match **3.0 mm length / 3.6 mm maximum outside diameter**,
with Ø3.2 × 4 mm blind mounting holes per the [CNC Kitchen design
guidelines](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf).
M2 thread alone does not make a different insert interchangeable. Print an
insert-fit coupon before installing in the case; allow spares for that test.
No nuts or washers are included in the nominal assembly. If not already owned,
allow for a T6 precision driver and an M2-compatible heat-set installation tip
for the soldering iron; verify iron/tip compatibility before purchasing tools.

Nominal length checks, without washers and with inserts seated flush:

- Controller M2×4: 1.6 mm PCB leaves about 2.4 mm thread engagement (2.49 mm
  with the 1.51 mm imported PCB); the 4 mm blind hole has ample tip clearance.
- Bottom M2×4: head seat Z-1.5, tip Z2.5; insert Z0.3..3.3 gives 2.2 mm
  engagement; blind bore ends Z4.3, giving 1.8 mm nominal tip clearance.
- Bezel M2×4: head seat Z20.96, tip Z24.96; insert Z22.86..25.86 gives
  2.1 mm engagement at the modeled 0.40 mm seam. Blind bore ends Z26.86,
  giving 1.9 mm nominal tip clearance. This replaces the earlier M2×12
  selection and removes its close blind-tip clearance. Joint stops/pads and
  gasket compression still need resolution before final assembly.

The floating switch plate and the outside-in power slider use **no additional
screws or inserts** in the current design. Reassess hardware for a later
aluminum/wood version rather than assuming heat-set inserts carry over.

#### Prototype gasket and bottom foam — 2026-11-16

I selected: **one 2 mm PORON sheet for both plate gaskets and bottom
liner**, not purchased or physically validated. No separate gasket-strip pack
is required.

| Use | Buy quantity | Product | Listed size / price | Plan |
| --- | --- | --- | --- | --- |
| Plate gaskets, case-joint pads and bottom acoustic liner | 1 sheet total | [MaxCustom Case Foam Poron, MC-10197 / MaxGaming 27673](https://www.maxgaming.se/sv/silencing-foam/case-foam-poron-9x13x02cm) | 90 × 130 × 2 mm; 49 SEK | For current v4, cut eight 6 × 2.5 mm plate pads and four 5 × 2.5 mm joint pads, plus a relieved bottom liner. See the consolidated v4 BOM above. |

MaxGaming's Swedish listing shows the sheet in stock. Price excludes delivery
and is an observation, not a reserved quote. The listing specifies dimensions
and PORON material but not the exact grade, density, compression-force curve,
compression set or thickness tolerance. Adhesive backing and total installed
thickness need confirmation on delivery. Do not substitute properties from an
arbitrary PORON grade or assign a calculated spring rate to this sheet.

Grade research: **LE-20 is a candidate, not a confirmed identification of
MC-10197**. MaxCustom explicitly identifies its separate [gasket strips as
LE-20](https://www.maxgaming.com/en/silencing-foam/gaskets-for-keyboard-le-20-80x4x3mm-2),
and a [Reddit keyboard build](https://www.reddit.com/r/keyboards/comments/11ig9qr/wooting_60he_sound_dampening/)
links HONKID LE-20 foam sold on Amazon. Neither establishes the grade of the
selected MaxCustom sheet. The manufacturer's [LE-20 safety data sheet](https://www.slimflex.jp/wp-content/uploads/SDSLE-20_Black20200630E1.pdf)
identifies the Rogers INOAC product line; do not map it to a 4701-series curve
from my generic PORON compression-curve PDF without equivalence data.
Retain the unknown-grade status until supplier confirmation or sample testing.

Conditional LE-20 sizing reference: I supplied [Pu Foams' LE-20
page](https://pu-foams.com/le-20/), listing density 200 kg/m³, 25% compression
load deflection (CLD) 0.02 MPa and compression set 7.9%, with 2 mm available.
The [Rogers INOAC electronics catalogue](https://www.slimflex.jp/wp-content/uploads/Electronics_EC.pdf?lang=en)
also includes LE-20 in its physical-properties table. Use the supplier's
rounded CLD point only as a preliminary estimate if the purchased sheet is
confirmed as LE-20: 0.02 MPa = 0.02 N/mm²; a 6 × 2.5 mm pad has 15 mm² area,
giving approximately 0.30 N per pad at 25% compression, or 1.20 N over four
pads on one side of the plate. Upper and lower preload forces oppose each
other; this is not the net typing force or a linear spring-rate calculation.
Do not extrapolate a full deformation curve from one CLD point. The quoted
7.9% compression set is residual deformation under test conditions, not the
allowed working compression or available plate travel. The linked supplier
page does not state those test conditions, so do not apply it as a predicted
permanent thickness loss in our assembly. Exact-sheet identification remains
unconfirmed; shelf geometry and 25% target are still provisional.

Current plate: Z19.86..21.36 mm; bezel underside: Z22.86 mm. Provisional gasket
design: 2 mm foam at 1.5 mm installed thickness (25% nominal compression), lower
shelf tops at Z18.36 mm. Four 8 × 8 × 2 mm shelves are now modeled in the
frame, extending down to Z16.36 mm. Both shelf sketches are fully constrained;
end shelves repeat 48.10 mm along -Y, side shelves 67.15 mm along +X.
Eight separate Part Box gasket solids are grouped under `Gaskets`, alongside
the case parts rather than inside Frame or Reference Parts. Each pad is
6 × 2.5 mm in plan (rotated for side tabs), with free thickness 2 mm and an
explicit provisional 25% compression parameter driving its 1.5 mm height.
Lower pads occupy Z18.36..19.86 mm; upper pads Z21.36..22.86 mm. All eight are
valid solids without volumetric intersections with the frame, bezel, plate,
bottom plate or board references. Frame remains a valid single solid.
These are nominal assembled representations, not a foam simulation.
Test actual foam on a seat coupon before fixing compression/typing feel;
this is not validated preload.

Use these explicit CAD parameters until sample testing: nominal free thickness
2.00 mm; target installed thickness 1.50 mm; nominal compression 0.50 mm per pad,
or 25%; plate thickness 1.50 mm; total shelf-to-bezel gap 4.50 mm. For a vertical
plate displacement d downward, idealized lower/upper gasket thicknesses become
1.50-d and 1.50+d mm. This is geometric bookkeeping, not a force/displacement
model: 0.50 mm downward would mean lower compression 50% and upper compression
0%, so it is not a validated usable travel allowance. Recheck PCB, cap, cable
and wall clearances separately. Change shelf height if actual foam/adhesive
thickness or tested preload differs.

Bottom floor top is Z-3 mm; controller PCB underside is Z0 mm. A 2 mm liner
therefore leaves 1 mm nominal CAD clearance. Relieve actual solder/wire
protrusions, especially XIAO battery-contact access, and keep the liner removable
initially. It is an acoustic experiment, not certified electrical insulation or
a guaranteed sound reduction. Do not preload the controller, battery or floating
switch assembly. The v1 case-joint silicone concept was unselected. Current v4 instead uses
four additional PORON joint pads and four nylon spacing washers, listed in
the consolidated v4 BOM above.

For personal soldering, buy **one Seeed Studio XIAO nRF52840 Plus, non-Sense**, and **six genuine Kailh MX hot-swap sockets**, CPG151101S11 / compatible genuine -16 variant. A pack of ten sockets provides spares. The battery will plug directly into the implemented Molex J2; I replaced the direct castellated battery contacts with two short insulated wires; add hookup wire to the hand-soldering purchases.

The six mechanical switches and 1u keycaps are push-fit final assembly. The selected EEMB LP401730 battery and 10-conductor 0.5 mm FFC cable are manual installation. My selected provisional FFC purchase length is **50 mm**; the earlier 40 mm estimate is superseded because only 30/50 mm are available. I checked fit and contact orientation in another chat; use that verified orientation when selecting the exact purchase SKU. Finish the battery lead/polarity checks before connection.

**Current PCB files are prepared for review.** Both boards now use ordinary
fabrication features with no carrier castellations. Review the current Gerbers,
JLC production files and assembly placement before release; no automated upload
or order is authorized.

## Completed PCB work

- Established the schematic, assigned U/J/SW/H references, and resolved annotation/no-connect warnings.
- Installed/resolved the Seeed Plus footprint; the non-Plus Marbastlib footprint is not the selected module definition.
- Replaced the theoretical external switch connector with the actual JS102011SAQN switch and footprint.
- Reordered J1 to make routing easier while retaining the reusable interface.
- Expanded the carrier and added two mounting holes, giving three M2 positions.
- Added an underside access window; the historical internal castellations were replaced by bottom wire lands on 2026-11-16.
- Kept those footprint modifications embedded in U1; archived the former custom Andrei library.
- Added a provisional antenna copper keepout on both layers and a bottom GND plane.
- Completed GND, 3V3, BAT_POS and BAT_SWITCHED routing after component moves.
- Preserved seven signal routes with no signal vias. Six use minimum-length straight/45-degree combinations for their endpoints; ROW3 takes a small clearance detour.
- Shortened BAT_POS from 57.42 to **47.05 mm** in the latest pass. BAT_SWITCHED is **27.35 mm**; 3V3 is **19.54 mm**.
- Battery tracks are **0.5 mm** wide. 3V3 uses **0.4 mm** on B.Cu and **0.3 mm** escapes. Ground escapes are **0.3 mm**; signal routes are **0.2 mm**.
- Used ten **0.7 mm diameter / 0.3 mm drill** vias for power/ground. The saved board contains 47 straight segments plus ten vias.
- Changed battery GND contact 29 to a solid zone connection because the window prevents normal two-spoke thermal relief.
- Moved J1 reference text away from edge/mask conflicts and refilled the ground plane.

Latest saved-board verification on 2026-11-14 (JSON report (local report)): **0 DRC violations, 0 unconnected items, 0 schematic parity issues**, with zone refill. Existing project exceptions remain: U1's intentional library mismatch is excluded; missing courtyard, track endpoint centering on via, tuning-profile geometries, footprint filter mismatch and component-type mismatch checks are disabled. Passing these configured checks is not fabrication or mechanical approval.

## Battery contact and antenna constraints

The battery window and bottom wire lands are embedded in U1. The current
window is an ordinary unplated rounded cutout; no plated drills intersect it.
Pad 28 carries BAT_SWITCHED and pad 29 GND. Two short insulated wires connect
these lands to the actual XIAO underside battery contacts. See the current
geometry/assembly section and fabrication notes. The earlier internal-half-hole
fabrication question is historical and no longer applies to this revision.

The antenna keepout is provisional, independent of U1, and must move with any module relocation. It excludes tracks, vias, pads and pours on both copper layers. It does not validate aluminum walls, battery foil or the upper switch PCB. Test range with the actual case; the legacy XIAO model is not evidence of exact Plus antenna clearance.

## Models and libraries

Models currently stored under `/Users/sousa/Library/KiCAD/3dmodels/`:

- `XIAO-nRF52840 v15.step`: older XIAO/Sense visual placeholder. It appears aligned but does not prove all Plus component/underside dimensions.
- `SW_SPDT_CK_JS102011SAQN.step`: selected model attached to SW1; scale 1, rotation 0, offset 0.
- `SW_SPDT_CK_JS102011SAQN.wrl`: normalized alternative retained for reference.
- `SW_SPDT_CK_JS102011SAQN.json`: conversion metadata.

Supplier download `21307442.wrl` contained the switch mesh. `21307442.2.3-b.wrl` was a PCB/footprint preview. The component mesh was normalized for KiCad orientation/units and converted to a valid faceted STEP BREP; it is not an original analytic STEP model. Alignment was checked with KiCad renders. Old unresolved `${AMZPATH}` alternative references remain in the XIAO footprint; preserve the selected visible model unless intentionally cleaning these references.

Absolute personal model paths are a portability issue; consider packaging project-local models before sharing the design. This has not yet been done.

## Battery support and connector decision — 2026-11-15

I chose a bottom controller PCB with an unpopulated area supporting the selected battery, attached with suitable battery-safe adhesive. Size the case bottom from this complete PCB/battery assembly. This supersedes the earlier proposal to cut the controller down to a narrow board with the battery supported directly by the case beside it. Keep a continuous PCB support area beneath the pouch; reserve the provisional 20 × 35 × 6.5 mm battery bay plus lead/service space. Keep components, protruding solder/drill features and screw ends clear of the pouch, allow removal without bending it, and keep the battery away from the antenna. The placement and outline below are now implemented; adhesive, complete vertical stack and case clearances remain to be validated. The support area must not become an RF-shielding extension beneath the antenna.

Use the battery's existing Molex lead directly with the implemented **2-pin, 1.25 mm Molex PicoBlade header**, rather than adapting the battery cable to JST SH. Implemented right-angle SMT header: **Molex 53261-0271 / 532610271**; [Molex confirms 53261 headers mate with the 51021 housing](https://www.molex.com/en-us/products/part-detail/510210200). Its nominal mated height is 3.4 mm. Both PCB and schematic now use the project-local Molex footprint, with numbered nets preserved. JLC assembly availability was confirmed on 2026-11-16 as C177225; actual pack polarity still needs checking before connection. No extra cable or battery-lead soldering is needed if the supplied plug matches as specified. Both board-to-board J1 FFC connectors remain unchanged.

## Battery selection and controller compaction — 2026-11-15

**Selected for the prototype BOM and sizing: one protected EEMB LP401730, 3.7 V nominal, 150 mAh typical / 140 mAh minimum.** I supplied the [Amazon.se four-pack, ASIN B08HH2VLZ7](https://www.amazon.se/dp/B08HH2VLZ7/). It was shown in stock, sold by A2BATT INC and dispatched by Amazon, at 379.99 SEK per four-pack on 2026-11-15. One pack is used per keyboard; the other three are spares. The selected Swedish listing's second gallery image was checked directly: its finished-pack table gives width 17.5 mm, thickness 4.3 mm and length 32.0 mm; the plug is labelled Molex 51021-0200, 1.25 mm pitch. This exact listing is the dimensional source for our pack reference; no equivalence to another Amazon listing is needed. Stock, price and delivery are not reserved.

Use **32 × 17.5 × 4.3 mm**, directly supported by the second dimensioned gallery image on the selected Swedish four-pack listing. The current KiCad reference already matches; no geometry change was required after this comparison. Do not infer finished-pack dimensions from `401730`. EEMB's [manufacturer product page](https://www.eemb.com/product-125) lists the bare-cell envelope as 31 × 17.5 × 4.3 mm. The [manufacturer specification, ZJQM-RD-SPC-H0510, 2019-04-23](https://eemb.oss-accelerate.aliyuncs.com/uploads/20230309/202fb8205636483684d73d1caac2e13b.pdf), specifies 150 mA maximum charging current, 4.200 ± 0.020 V charge limit and charging at 0–45 °C. The protected retail pack includes PCM protection and a Molex 51021-02 1.25 mm plug; the plug and loose leads are outside the rectangular body envelope. The Swedish listing's prose has inconsistent translated dimensions/units, but its dimensioned gallery image explicitly gives 32.0 × 17.5 × 4.3 mm. Use that finished-pack size, and measure the delivered pack before freezing the case. The bare cell and finished pack differ by 1 mm in listed length; the exact internal packaging contribution was not independently measured.

Seeed's [current XIAO series documentation](https://wiki.seeedstudio.com/XIAO_BLE/#battery-charging-current) identifies the BQ25101 and approximately 50/100 mA charge modes: P0.13 high-impedance input without pulls selects 50 mA, output LOW selects 100 mA. Both are below this cell's documented 150 mA limit. The official Plus schematic linked on that page also connects P0.13_HICHG to the charger ISET branch. Its exported PDF omits resistor values, so it does not independently establish the fitted current. No charger-control override was found in the checked-in firmware or pinned XIAO board definition. Verify the actual Plus revision, initial/bootloader GPIO state and measured charging current on first hardware; this is a documented compatibility selection, not a completed charging test. The carrier switch must be ON to charge. The module uses a fixed resistor in place of cell-temperature sensing; the pack's PCM is not evidence of temperature-controlled charging.

### Battery reference model in KiCad

Added `BT_REF1` to the live controller PCB on 2026-11-15 using project-local `vibekbd:Battery_EEMB_LP401730_Reference`. It has no pads/nets, is board-only and excluded from factory BOM and placement files; the manually installed battery remains in the purchasing BOM. Model: [`EEMB_LP401730_ENVELOPE.step`](../pcb/models/EEMB_LP401730_ENVELOPE.step), an analytic **17.5 × 32 × 4.3 mm** cuboid, centered XY with bottom Z=0. It appears at the PCB top surface; adhesive thickness must be added when defining final Z. It excludes leads/plug and is a dimensional reference, not supplier CAD. F.Fab shows the body and Dwgs.User shows the **20 × 35 mm** planning reservation; F.SilkS now also contains only a 17.5 × 32 mm battery outline and centered BATTERY label; no battery artwork is on copper.

The reference is now placed on the support area at KiCad **(171.600,84.500) mm**, 0°, front. Its body bounds are X=162.850..180.350 and Y=68.500..100.500 mm; the Dwgs.User reservation is X=161.600..181.600, Y=67.000..102.000 mm. Body margins are **1.25 mm at the right board edge and 1.50 mm at the upper/lower edges**. The battery lies 13.35 mm to the right of the provisional antenna keepout boundary; this is plan-view separation, not an RF guarantee. The model still excludes wires, plug and adhesive. Use a separate connector/lead path in the gap between J2 and the battery, leaving the rear switch and relocated H2 accessible.

### Earlier layout assessment (superseded by the applied layout below)

Read from the unsaved controller editor through IPC on 2026-11-15: **zero tracks/vias**, outer Edge.Cuts rectangle **44.8 × 29.5 mm**, KiCad (123.6,67.0) to (168.4,96.5). J1 is at (137.935,91.190), H2 at (164.2,70.4), H3 at (146.2,93.0); U1 remains at (140.1665,77.755), 90°. The independent antenna keepout remains X=132.8..149.5, Y=86.8..89.5. The board on disk and the earlier DRC/model exports do not represent this unrouted live layout.

A battery alongside a smaller PCB is plausible, but the current upper-right area contains SW1 and H2. Below these, the free area is only about 18.9 × 22.3 mm before edge/assembly gaps (X=149.5..168.4, Y=74.175..96.5); it cannot hold this 32 mm-long pack in either orientation. Do not place the battery over these parts, mounting bosses or the antenna.

For the next placement pass, target a controller approximately **30–32 mm wide**, then reserve **2 mm between its edge and a 20 × 35 × 6.5 mm battery bay**, long axis parallel to the PCB's 29.5 mm side. That is a **52–54 × 35 mm** combined planning rectangle, within the proposed 58 × 35 mm clear floor before final wall/boss/service-space checks. This requires relocating SW1/H2 and checking routing and screw-head clearances; the 30–32 mm PCB is a target, not an established fit. The 2 mm gap is mechanical spacing, not a validated RF clearance. Keep the battery to the right of the antenna envelope and validate the complete metal/upper-board stack.

The bay includes provisional clearance for body tolerance, insulation and thickness variation; do not clamp/compress the pouch. Give the lead exit a separate channel and connector service pocket, keep all screw ends/switch pins/socket tails clear, and account for floating-plate travel. Exact battery Z, retention method and the full case height remain pending CAD. No PCB placements/outlines or FreeCAD geometry were changed for this assessment, and the unrouted board has not been revalidated as electrically complete.

## Runtime planning

For the selected 150 mAh battery, assume 80% usable capacity (120 mAh) for planning. Runtime is approximately `120 / average_current_mA` hours:

| Assumed average current | Calculated runtime |
| --- | --- |
| 0.5 mA | 240 hours |
| 1 mA | 120 hours |
| 2 mA | 60 hours |

These are scenarios, not measured predictions. No LED lighting/display is currently planned. BLE connection settings, matrix scanning, sleep/wake behavior and board leakage determine real consumption. Confirm the exact battery's permitted charging current against the Plus charger configuration before purchase; do not apply non-Plus charger assumptions blindly.

## Progress and next steps

- [x] Choose controller and six-key layout.
- [x] Establish two-board architecture and connector mapping.
- [x] Place controller components and three mounting holes.
- [x] Add provisional antenna keepout and internal battery contacts.
- [x] Route controller after the final battery-support/Molex placement; configured DRC, unconnected/parity and ERC checks all report zero issues.
- [x] Attach usable component models and document local paths.
- [ ] Confirm exact protected battery, connector polarity and charging limits.
- [ ] Model usable case floor, taper, corner radii, screw bosses and full vertical stack.
- [ ] Validate antenna clearance to all metal, battery and upper PCB.
- [x] Replace internal castellations with ordinary wire lands and an unplated rounded window.
- [ ] Trial the two battery-wire solder joints, module seating and case/liner clearance.
- [ ] Select switch, keycap, socket, diode, register package and JLC-stocked ordering codes.
- [x] Design and route switch PCB, diode matrix and decoupling; add outline/plane and pass configured DRC/ERC.
- [ ] Verify actual mating cable numbering and assembled connector/case clearances.
- [ ] Complete switchboard RF/mechanical and fabrication-output release reviews.
- [x] Prepare and compile the six-key ZMK configuration using Docker/Task.
- [ ] Flash/test the Plus; validate GPIO mapping, shift register, USB/BLE and wake behavior.
- [ ] Prototype iron-only battery-contact assembly and inspect joint quality.
- [ ] Measure operating/sleep current, runtime, charging behavior and BLE range.
- [ ] Review fabrication outputs, then order a prototype; production release follows successful testing.

## References

- [Seeed XIAO nRF52840 family documentation and resources](https://wiki.seeedstudio.com/XIAO_BLE/)
- [XIAO nRF52840 Plus schematic](https://files.seeedstudio.com/wiki/XIAO-BLE/Seeed_Studio_XIAO_nRF52840_Plus_PDF.pdf)
- [ZMK shift registers](https://zmk.dev/docs/hardware-integration/shift-registers)
- [ZMK power profiler](https://zmk.dev/power-profiler)
- [TI SN74HC595 datasheet](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf)
- [Example protected 100 mAh battery](https://www.adafruit.com/product/1570)
- [JLCPCB castellated hole FAQ](https://jlcpcb.com/help/article/what-is-castellated-holes)
- [JLCPCB expanded castellation requirements](https://jlcpcb.com/blog/castellated-pcbs-introduction-and-design-requirements)
- [Internal XIAO cutout discussion, including OSH Park experience](https://www.reddit.com/r/PCB/comments/1ct5heg/castellated_interior_hole/)
- [Keyboard author reporting JLCPCB cutout review](https://github.com/mikeholscher/zmk-config-mikecinq#about-the-pcb)

## ZMK prototype firmware — 2026-11-14

The [firmware configuration and instructions](../firmware/README.md) preserve the saved PCB interface: D7 latch, D8 clock, D10 serial data, D0/D1 rows and QA/QB/QC columns. The matrix uses `col2row`, active-high 595 outputs and active-high row inputs with pull-downs, matching the row-connected diode cathodes. The 595 uses ZMK's built-in SPI GPIO driver at 200 kHz. Matrix initialization is delayed until priority 80, after the shift register driver. Spare rows and outputs are unused.

The current keymap uses Q, W, E on the top row and A, S, Fn on the bottom row. Fn+Q/W/E select Bluetooth profiles 0/1/2, Fn+A clears the selected pairing, and Fn+S restores USB preference with Bluetooth fallback and unlocks Studio. USB and BLE are enabled. Battery reporting is now enabled; deep sleep remains disabled pending power/wake testing, with no change to hardware charging. The selected upstream target is `xiao_ble//zmk`; The prototype has since been flashed successfully and the user confirmed key operation; Studio and power behavior still need live testing. An isolated official Docker toolchain and Taskfile prepare/build the firmware without host compiler or Python-package installation. The initial Docker build passed (204,412 bytes flash, 52,596 bytes RAM) and produced a validated nRF52840 UF2 container; details and the upstream KSCAN deprecation warning are recorded in the firmware documentation; the initial report predates the successful prototype flashes.

Output selection uses ZMK's default USB preference. Keystrokes go over USB when USB HID is ready and fall back to the active Bluetooth profile when it is connected. Bluetooth stays enabled during USB operation for automatic fallback. The physical OFF switch disconnects the battery, so USB-powered operation remains possible and battery charging requires ON.

## CAD handoff: PCB geometry and assembly references

Measured from the saved `pcb/controller/controller.kicad_pcb` and `pcb/switchboard/switchboard.kicad_pcb` on 2026-11-15; the controller table is updated for the battery-support revision. These are nominal design dimensions, not measured manufactured parts. This revision was applied directly to both open boards through IPC in grouped undo steps, refilled and saved; measurements refer to those saved files. Recheck live/saved state before exporting if an editor contains newer changes. This section supersedes older stroke-inclusive bounding-box dimensions.

### Coordinate convention

All dimensions below are **mm**, viewed from the front/top of each PCB. Each board has its own local origin at the top-left of its outer rectangular bounding box; X increases right and Y increases down, matching KiCad. These are separate coordinate systems, **not a chosen stacking alignment**. Bottom-side component coordinates are still given in this top view; do not mirror their XY positions again.

| Board | Local origin in KiCad XY | Outer size, along Edge.Cuts centerlines | Thickness | Outer corners |
| --- | --- | --- | --- | --- |
| Controller | (123.600, 67.000) | **58.000 × 35.000** | **1.600 nominal** | **R1.000**, all four |
| Switchboard | (96.915, 54.700) | **57.150 × 38.100** | **1.600 nominal** | **R1.000**, all four |

Controller outer limits in KiCad: X=123.600..181.600, Y=67.000..102.000. Switchboard limits: X=96.915..154.065, Y=54.700..92.800. Each outline uses 0.05 mm drawing strokes; **do not add that stroke to the mechanical board size**. Earlier controller 43.85 × 29.55 and switchboard 63.735 × 38.15 measurements included the stroke. Actual routed profile/corner tolerances need fabrication confirmation.

For a CAD coordinate system with Y upward, map a local point to `(x, -y)` before applying the assembly placement. Define the assembly's Z reference explicitly: the two PCB surfaces are 1.6 mm apart, front-side components extend above the front surface and bottom-side parts below the bottom surface. Check the exporter’s actual Z datum instead of assuming it matches a sketch datum.

### Controller mounting and components

The three mounting holes are **2.200 mm round NPTH**, intended for M2 clearance. The coordinates are hole centers relative to the controller origin above.

| Hole | Local X | Local Y | KiCad X | KiCad Y |
| --- | --- | --- | --- | --- |
| H1 | 3.200 | 3.400 | 126.800 | 70.400 |
| H2 | 34.800 | 10.500 | 158.400 | 77.500 |
| H3 | 3.200 | 31.800 | 126.800 | 98.800 |

H1–H2 center spacing is approximately 33.300 mm. Three holes are retained to brace USB/switch operations and the lower FFC edge without putting screws under the battery. Treat a 5 mm diameter head/boss envelope as a preliminary fit check only; final hardware is not selected. Screw heads, washers, boss diameters, standoff height, thread engagement and clearance to copper/components are not yet selected. Do not infer a boss or screw-head envelope from the drill diameter.

| Item | Local anchor X | Local anchor Y | KiCad rotation | Side / role |
| --- | --- | --- | --- | --- |
| U1 XIAO Plus | 16.5665 | 10.755 | 90° | Front; footprint anchor, **not guaranteed body center** |
| SW1 C&K JS102011SAQN | 32.600 | 2.650 | 180° | Front; rear-panel actuator access |
| J1 FFC 10-pin | 18.600 | 27.100 | 0° | Front; below XIAO, inset, cable exit toward lower edge |
| J2 Molex PicoBlade battery header | 31.600 | 21.575 | 90° | Front; cable mating toward battery/right |
| BT_REF1 battery body | 48.000 | 17.500 | 0° | Front; 17.5 mm across X, 32 mm along Y |

Rotations are KiCad footprint values, not ready-to-use FreeCAD Euler rotations. Import the populated STEP to preserve model offsets, rotations and bottom-side transforms. USB is on the XIAO module, not a separate PCB connector footprint; locate the USB shell and opening from a verified Plus model/actual module. USB and SW1 are intended to face a common rear plastic panel. Port aperture sizes, module seating/solder height and USB plug overmold clearance are not established by these anchors.

The current XIAO battery access window is **5.000 × 3.872823 mm, R0.5**,
local X=14.070..19.070, Y=15.400..19.272823 (local datum is the board's
top-left outline corner). It is an **unplated routed cutout with no intersecting
drills**. Carrier B.Cu wire lands are local (15.572512,14.000) BAT_SWITCHED
and (17.572512,14.000) GND, 1.4 × 1.6 mm. Actual module battery contacts
remain at local (15.572512,16.272823) and (17.572512,16.272823), exposed
through the window. Preserve underside access for two insulated wires; avoid
case-floor, liner or boss pressure on wires/joints. The outer board and
mounting coordinates are unchanged. Refresh an embedded CAD reference if
this internal feature or wire routing matters to its clearance study.

The provisional antenna copper exclusion is local **X=9.200..25.900, Y=19.800..22.500**, on both copper layers (KiCad X=132.800..149.500, Y=86.800..89.500). This is a 2D electrical keepout, **not a validated 3D RF envelope**. Do not place the battery, metal case, fasteners or upper PCB over it by assumption; establish the full assembly antenna clearance and radio performance before finalizing the enclosure.

### Switchboard and plate references

Switch centers are on a **19.050 mm pitch** in both axes. The following local coordinates are also the intended centers for the switch-plate layout; the exact switch cutout geometry, plate thickness and switch-to-PCB seating distance must come from the selected MX switch and plate design, not from the PCB socket drill diameters.

| Switch | Local X | Local Y | KiCad X | KiCad Y |
| --- | --- | --- | --- | --- |
| MX1 | 9.525 | 9.525 | 106.440 | 64.225 |
| MX2 | 28.575 | 9.525 | 125.490 | 64.225 |
| MX3 | 47.625 | 9.525 | 144.540 | 64.225 |
| MX4 | 9.525 | 28.575 | 106.440 | 83.275 |
| MX5 | 28.575 | 28.575 | 125.490 | 83.275 |
| MX6 | 47.625 | 28.575 | 144.540 | 83.275 |

The first row's saved Y is 64.224999 mm; the table rounds a 1 nm serialization difference to the intended pitch. The nominal three-key allocation is **57.150 × 38.100 mm**, and the PCB now matches it; the former 6.535 mm connector strip is gone. The previously proposed 58 × 35 mm lower floor is not a finalized case interior and is shorter than the upper PCB's 38.1 mm depth. Allow case walls, assembly tolerances, cable/latch service space and floating travel.

All six hot-swap socket footprints are **B.Cu, KiCad rotation 180°**. Switches insert from the front; socket bodies and solder joints protrude underneath. Each switch has a central 3.9878 mm NPTH, two 1.750 mm NPTH locator holes and two 3.000 mm plated socket holes. These are PCB holes, not plate cutouts or mounting holes. There are **no case mounting holes** on the switchboard: it belongs to the floating plate/gasket assembly.

| Bottom-side item | Local anchor X | Local anchor Y | KiCad rotation |
| --- | --- | --- | --- |
| U1 74HC595 SOIC-16 | 28.085 | 16.800 | 90° |
| C1 0805 | 35.685 | 15.300 | 0° |
| J1 FFC 10-pin | 28.575 | 33.150 | 180° |
| D1 / D4 | 17.525 | 11.525 / 30.575 | 90° |
| D2 | 36.575 | 11.525 | 90° |
| D5 | 38.575 | 30.575 | 90° |
| D3 / D6 | 55.625 | 11.525 / 30.575 | 90° |

Both J1 cable exits now face their respective **lower board edges (+Y in KiCad)**. Both are inset an additional 1 mm from the initial FFC position: the closed-body front is nominally 1.168 mm inside the board, while mounting-pad copper is 1.565 mm inside. Controller J1 local anchor is (34.400,24.550), F.Cu/0°; switchboard J1 local anchor is (28.575,33.150), B.Cu/180°. The boards' final XY registration and Z spacing still need to be set in CAD.

Reserve a clear straight insertion path to each connector, room for the latch to open and a relaxed cable bend throughout the floating plate's travel. The cable may be plugged in before lowering the assembly into the case, but the installed cable must not contact a sharp board/case edge or be pinched by bosses. Closed-height models do not validate finger/tool access or latch opening. No supplier-approved service envelope or bend radius for a selected cable is available yet, so these are unresolved mechanical allowances, not manufactured guarantees.


### Case v2 — Q1-style two-shell layout, 2026-11-16

The existing enclosure is retained as my v1 printing candidate at
`case/v1/case-v1.FCStd`; print/assembly validation is still pending. Independent
v2 work is in `case/v2/case-v2.FCStd`, document label `Case v2`. The current
saved v1 (including my changes since `e3cab2e`) was copied without modifying
it. All references are embedded; no document links back to v1 were found.

Selected v2 architecture, based on my supplied Q1 section/exploded views:

- Two machined parts: an integrated Bottom Case (floor, walls, PCB posts,
  lower gasket rim) and a deeper Top Case that captures upper gaskets over
  four switch-plate tabs. No separate frame/bottom plate in the finished v2.
- Vertical inner/outer walls for the machining baseline; 7° taper is no
  longer required. Exterior styling can be revisited after the fit works.
- Printed rear insert at the existing USB and power-switch locations; the
  power slider stays a separate printed part. Controller placement is
  unchanged. A plastic port insert does not guarantee BLE performance.
- Preserve key pitch, switch holes and current board heights initially.
  Enlarge the plate tabs outward onto the new rim. Lower gasket contact
  plane Z18.36, plate Z19.86..21.36, upper gasket top Z22.86. The inherited
  2 mm free PORON / 1.5 mm installed thickness is still a design assumption.
- Case-joint silicone pads are a separate interface from the plate gaskets.
  Their material/seats/compression, shell fastening and closure stops remain
  to be designed. V1 screw lengths and insert pockets do not approve v2.

**Step 1 completed — integrated bottom bowl:**

A new `Bottom Case` / `Bottom Case Body` has native editable sketches, Pad
and Pocket features. `Case dimensions` is an independent parameter sheet.
The old frame, bottom plate and renamed v1 Top Case are retained, hidden,
in `V1 construction` as source/reference for the staged rework.

| Initial bottom-shell dimension | Value |
| --- | --- |
| Exterior footprint | 79.55 × 60.50 mm, unchanged from v1 |
| Outside plan corner radius | 4 mm |
| Wall thickness | 5.7 mm, initial gasket-rim allowance |
| Inside opening | 68.15 × 49.10 mm, R3 corners |
| Floor bottom / floor top | Z-5.5 / Z-3 mm (2.5 mm floor) |
| Upper rim / overall height | Z18.36 / 23.86 mm |
| Controller posts | Ø6.5 × 3 mm, tops at Z0 |
| Controller post centres | (3.2,-1.75), (34.8,-8.85), (3.2,-30.15) mm |
| Controller screw pilot pockets | Ø1.6 × 4 mm, entered from Z0 |
| Rear insert through-opening | 33 × 10 mm, R2.5, X8.5..41.5, Z-0.5..9.5 |

The pilot pockets represent provisional M2×0.4 tapped metal mounts, replacing
v1's heat-set pockets in this new body. Threads, tap allowance/tool process
and final mounting hardware still require manufacturing review. The rear
opening is the initial envelope for the printed insert, not its finished
retention seat; it cuts through the rear wall from Y4.5 outwards.

All five new sketches are fully constrained. Forced recompute leaves the
new bottom body valid with one solid. No nominal intersections with the
controller, switchboard, existing plate or printed button were found. The
bottom bowl is an intermediate assembly rather than a completed gasket mount.

**Step 2 completed — plate tabs and rim gaskets:**

The four existing 6 mm-wide plate tabs now reach 8.75 mm beyond the board
edge instead of 4 mm. Existing fully constrained sketches and native patterns
were edited; no duplicate plate or detached tabs were introduced. End-tab
pattern length is 46.85 mm; side-tab pattern length is 65.90 mm. Plate bounds
are X-8.75..65.90, Y-46.85..8.75, Z19.86..21.36. Key pitch, switch holes,
plate thickness, electronics and button placements are unchanged.

All eight gasket references remain 6 × 2.5 mm, with 2 mm free thickness /
1.5 mm installed height. Paired gasket footprint positions are:

| Pair | XY lower-left | Footprint |
| --- | --- | --- |
| Top | (25.575, 6.00) | 6 × 2.5 mm |
| Bottom | (25.575, -46.60) | 6 × 2.5 mm |
| Left | (-8.50, -22.05) | 2.5 × 6 mm |
| Right | (63.15, -22.05) | 2.5 × 6 mm |

Lower pads remain Z18.36..19.86, upper pads Z21.36..22.86. Each lower pad
has its full 15 mm² support on the solid bottom rim; all eight have their
full footprint covered by the plate. Lower pads are 0.5 mm outboard of the
cavity boundary and 0.25 mm inboard of the tab outer ends. These are CAD
clearances, not gasket retention seats or physical compression validation.
The independent `Case dimensions` sheet controls TabReach and
GasketInnerOffset; pad positions and tab patterns use expressions.

After forced recompute, plate is valid with one solid and both tab sketches
remain fully constrained. No plate/board/button/bowl collisions or gasket
solid overlaps were found at this stage.

**Step 3 completed — gasket seats, Top Case and hard closure:**

Four shallow lower seats and four matching upper seats are native multi-loop
Pockets with fully constrained sketches. Seat depth is 0.3 mm. Their plan
profiles are 6.8 × 3.6 mm (or rotated), with R1 corners; clearance around the
6 × 2.5 mm foam is 0.4 mm at the ends/outside and 0.7 mm on the cavity side.
Lower seats deliberately open 0.2 mm into the cavity rather than leaving a
thin inner retaining lip. These shallow seats require a small finishing tool
for their R1 corners; the main cavity retains R3 corners for larger tools.
Seat locations follow the gasket placement expressions.

The bottom rim is raised from Z18.36 to **Z18.66**, with pockets down to the
unchanged lower gasket contact plane **Z18.36**. `Case dimensions` links rim
height to pocket depth. Plate and all eight gasket placements are unchanged.
The lower pads remain fully supported (15 mm² each), with no foam/shell overlap.

The new native `Top Case` / `Top Case Body` (`MachinedTopBody`) spans
Z18.66..27.86, keeping the 79.55 × 60.50 R4 footprint. Its underside cavity
is 75.25 × 56.20 R3, X-9.05..66.20, Y-47.15..9.05, roof at **Z22.56**.
This gives 0.3 mm minimum plate/tab clearance; the plate is not tightly
captured in a rigid groove. The key opening is 58.15 × 39.10 with **R2.5
internal corners**, replacing v1's sharp opening. Upper gasket pockets cut
upward from Z22.56 to the unchanged upper contact plane **Z22.86**.
All four upper pads retain their full 15 mm² top-shell seat contact.

The continuous outer skirt foot contacts the bottom rim at **Z18.66** as
an integral hard closure stop. Its approximately 577.72 mm² bearing footprint
is fully supported. At nominal closure, contact planes remain 4.5 mm apart:
1.5 mm plate + two 1.5 mm installed gaskets, preserving the provisional 25%
compression of each 2 mm free pad. No separate stop pillars were introduced.
This baseline has direct metal contact; secondary silicone case-joint pads
from the Q1 reference remain unimplemented and would need dedicated reliefs
while preserving controlled stop heights.

Both new shell tips recompute valid with one solid, with zero mutual volume
intersection at the contacting seam. No shell overlap with the plate, boards,
printed button or gaskets was found. All six switch references clear the Top
Case; all six keycap references clear at rest and with a provisional 4 mm
downward translation (smallest rest clearance about 0.355 mm). These checks
use reference models, not purchased hardware or verified gasket motion.

**Step 4 completed — printed rear insert and exposed edge breaks:**

`Rear Insert` / `Rear Insert Body` is a native editable printed part, coloured
darker than the machined shells. The metal rear opening was enlarged only in
height to **33 × 12 mm R2.5**, X8.5..41.5, Z-1.5..10.5; USB, controller and
button placements remain unchanged. This gives adequate modeled plastic
around the cable entrance rather than leaving a thin upper strip.

The panel is 32.6 × 11.6 mm R2.3, X8.7..41.3, Z-1.3..10.3, Y5.5..11.2:
nominal 0.2 mm per-side clearance in the metal opening and a flush outer face.
Its inside flange is 43 × 14 mm R3.5, X3.5..46.5, Z-2.5..11.5, Y3.5..5.5.
A printed USB guide extends inward to Y3.22564, 0.3 mm beyond the current
connector front. Port details retain the established positions and stepped
entrance: 9.54 × 3.81 R1.6 throat, 12 × 7 R1.5 passage, 14 × 9 R2 outer
entrance, centered X16.5438/Z4.581. Actual cable seating remains unverified.
The separate printed button is unchanged; the insert now contains its
6.1 × 4.1 R0.95 slider slot and 12.6 × 6.6 R1.3 outer guide.

Two provisional inside-access M2×4 screws retain the flange, axes X6 and
X44, Z4.5, pointing +Y. Flange holes are Ø2.4 through 2 mm; metal pilot
pockets are Ø1.6 × 3.5 from Y5.5, intended for M2×0.4 tapped holes. Nominal
engagement is 2 mm. Install the insert before the controller; head reference
envelopes clear the current controller. Physical tap process, printed flange
strength, driver access during assembly and fastener choice remain to test.
These are two additional v2 screws, separate from the three controller
mounts; the main shell screws are not yet designed. No orders were placed.

Native Chamfers break the main exposed edges while retaining a crisp form:
0.3 mm around the Top Case's top outer/key-opening edges and Bottom Case's
underside; 0.15 mm on both outer seam edges; 0.2 mm on the metal rear opening;
0.25 mm on the insert's front perimeter and port lips. The hard-stop contact
plane is unchanged. Exact planar bearing area after seam chamfers is
536.80 mm², fully supported by the bottom rim. Contact planes and intended
gasket compression remain unchanged. These are modeled edge breaks, not a
blanket safety certification; other manufactured edges need normal deburring.

All three current shell/insert tips recompute valid as one solid each. Insert
has no volume overlap with either shell, plate or boards. Button was checked
at five positions over its 2 mm travel: zero insert/case overlap, 0.30 mm
minimum guide clearance. No gasket/shell overlaps were introduced. Nine
insert sketches are fully constrained. No improved BLE performance is claimed
from this insert alone; electronics/antenna position remains unchanged.

**Step 5 completed — four underside shell screws:**

Four M2×6 button-head references are in `Reference Parts → Fasteners`.
Axes are (-7.50,7.50), (64.65,7.50), (-7.50,-45.60), (64.65,-45.60) mm,
pointing vertically upward. The Top Case cavity corner radius is enlarged
from R3 to **R10**, retaining more metal at the corners for tapped mounts
without isolated bosses. Main cavity extents and plate/gasket datums remain
unchanged. Plate, board, cap and gasket collision checks still pass.

Bottom Case has four Ø2.4 clearance holes and **Ø4 × 21.16 mm** underside
head-access wells, with flat seats at **Z15.66** and 3 mm of head-bearing
material below the joint at Z18.66. Well mouths have 0.2 mm chamfers. Top
Case has four **Ø1.6 × 5 mm** blind pilot pockets entered upward at the joint,
intended for tapped M2×0.4 threads. Thread geometry is not modeled. M2×6
shafts end at Z21.66: nominal 3 mm engagement and 2 mm space to the pilot
bottom at Z23.66, leaving 4.2 mm material to the case top. Tap process and
full usable thread depth still need shop confirmation.

Head reference envelope is Ø3.5 × 1.3 mm, Z14.36..15.66. Source specification:
[Accu SHB-M2-6-A2](https://www.accu.co.uk/torx-button-screws/596260-SHB-M2-6-A2)
(M2×0.4, 6 mm under-head length, T6). Its specified minimum drive depth is
0.8 mm. CAD screws are simplified unthreaded references with a circular
socket placeholder, not exact manufacturer Torx geometry. No availability
or purchase commitment is implied.

All four heads and shaft portions below the joint clear the Bottom Case.
A straight Ø3 mm driver-shaft envelope clears each well up to the head
underside. The head is about 19.86 mm above the underside surface, so allow
at least approximately **21 mm of slim driver reach**, including drive
engagement, before a larger bit shoulder/holder. A physical driver is not
selected/verified. Deep well drilling, flat seating and tool reach require
manufacturing review; this does not prove a complete CNC toolpath.

Three new hole sketches are fully constrained; both shells remain valid
single solids after forced recompute. Shells do not intersect the plate,
boards, button, insert or gaskets. All four screw references clear these
components. Six keycaps clear the Top Case at rest and at provisional 4 mm
travel. Gasket planes and hard-stop height remain unchanged. The usable
joint bearing area excludes the intentional screw clearance openings.

V2 provisional fastener summary (separate from the v1 heat-set BOM):

| Use | Quantity | Screw | Metal attachment |
| --- | --- | --- | --- |
| Controller posts | 3 | M2×4 button head | M2 tapped posts |
| Rear insert flange | 2 | M2×4 button head | M2 tapped rear wall |
| Main shell | 4 | M2×6 button head, T6 reference | M2 tapped Top Case corners |

Nine screws total, no heat-set inserts in the machined shells. Existing v1
purchase quantities do not automatically describe v2. Physical fit, tapping,
fastener engagement/clamping and torque remain unvalidated.

**Step 6 completed — case-joint isolation, feet and CNC-axis review:**

This stage supersedes the direct-metal closure and horizontal insert mounts
in the earlier steps. Top Case now starts at Z19.06, leaving a **0.40 mm
metal-to-metal gap** above the Bottom Case rim at Z18.66. Top and bottom
plate-gasket contact planes remain Z22.86 and Z18.36; the plate, keycaps,
boards, USB and power switch were not moved. Top cavity radius is now R20
so the joint pads/spacers have accessible, solid corner backing.

Four **nylon spacing washers, OD5 × ID2.7 × 0.5 mm**, are centered on the
shell screw axes. They sit in Ø5.4 × 0.1 mm locating pockets, bottom Z18.56,
top Z19.06. Each washer has its full 13.91 mm² annular area supported by both
shells. They form nonmetallic compression stops; measure delivered thickness
before metal machining. They are not spring elements, and screw preload and
nylon creep still need a physical check. Screws remain a mechanical path
between the halves; this is not complete vibration isolation.

Four additional **5 × 2.5 mm PORON pads**, cut from the existing selected
2 mm sheet, provide the soft case-joint interface. Their lower-left XY
positions are (-3.5,7), (55.65,7), (-3.5,-47.6), (55.65,-47.6). Each is in
a 5.8 × 3.3 R1 pocket 1.1 mm deep: seat floor Z17.56, installed top Z19.06.
Installed thickness is 1.5 mm (provisional 25% compression); all four have
full 12.5 mm² contact against both halves. The existing eight plate pads
are unchanged. This uses PORON rather than adding a separate silicone sheet.
Actual sheet grade and compression-force curve remain unconfirmed; do not
interpret the CAD percentage as an acoustically/mechanically validated value.

The 0.4 mm joint gap reduces main M2×6 screw engagement from 3.0 to **2.6 mm**.
Pilot pockets now end at Z24.06 (2.4 mm beyond nominal screw tips), leaving
3.8 mm above the drilling end. Head wells and straight driver approaches
remain unchanged and clear. No part of the metal shell faces contacts the
other shell at nominal closure; printed insert does not bridge the gap.

**Feet and added purchasing BOM** (nothing ordered):

| Item | Quantity per case | Selected specification / source |
| --- | --- | --- |
| Rubber-like feet | 4 | Preferred opaque black [3M Bumpon SJ5402](https://www.3m.com/3M/en_US/p/dc/v000093481/), Ø7.9 × 2.2 mm self-adhesive urethane; clear [SJ5302, RS Sweden](https://se.rs-online.com/web/p/anti-halkskydd/1794811) is size-compatible but will show the screw wells |
| Joint spacing washers | 4 | [Accu HPW-2.7-5-0.5-N](https://www.accu.co.uk/metric-flat-washers/465915-HPW-2-7-5-0-5-N), nylon 6.6/polyamide, ID2.7 × OD5 × 0.5 mm; order exact thickness, not an unspecified M2 washer |
| Additional joint foam | 4 pieces | 5 × 2.5 × 2 mm free thickness, cut from the existing [MaxCustom 90 × 130 × 2 mm PORON sheet](https://www.maxgaming.se/sv/silencing-foam/case-foam-poron-9x13x02cm) |

3M's [SJ5302 specification](https://www.3mlietuva.lt/3M/lt_LT/p/d/v000180779/)
identifies a self-adhesive urethane bumper intended for feet, with high skid
resistance. Its defined dimensions/material make it a suitable design
reference; this is not a measured comparison against my unspecified
kitchen bumpers. [KåO Sweden](https://www.kao.nu/3m-bumpon-sj5302-79-x-22-mm-144stark/?language=sv)
is another supplier, listing a 144-piece sheet. Confirm pack quantities,
shipping and stock before ordering. Buy spare feet/washers for fit checks.
No additional PORON sheet is required by the small pad cutting area alone;
allow for the bottom liner and cutting waste when laying out the sheet.

Four Ø8.4 × 0.3 mm foot recesses are centered at (0,0), (57.15,0),
(0,-38.1), (57.15,-38.1). Seats are Z-5.20; the simplified dome references
extend to Z-7.40, about 1.9 mm below the shell. They clear all screw wells.
Foot recess and new floor-hole mouths have 0.1 mm edge breaks. Dome references
are envelopes, not exact supplier CAD or adhesive performance validation.

**Insert mounting corrected for CNC access:** the former blind horizontal
holes in the inside rear wall were removed. The printed insert now has two
floor feet, 1.5 mm thick, with upward-open Ø4 driver clearances and Ø2.4
mounting holes. Two M2×4 screws point down at **(7.75,2.25)** and **(44,2.25)**,
into Ø1.6 through pilots in the 2.5 mm metal floor (tap M2×0.4). Seat Z-1.5,
nominal screw tips Z-5.5, flush with the underside; check actual screw/printed
foot thickness so tips do not protrude. The left foot is shaped clear of the
nearby PCB post. Head and straight Ø3 mm driver envelopes clear the insert
and shell. Install/tighten these screws before the controller, because the
board will occupy the driver's later path. The fastener BOM remains nine
screws: controller 3 × M2×4, insert 2 × M2×4, main shell 4 × M2×6.

**Current CNC-axis screening:** 47 representative cylindrical tool-plus-shank
approaches were checked against the individual final metal shells; all were
clear within the modeled geometry. Components are absent during machining.

| Operation | Access | Probe / reach assumption |
| --- | --- | --- |
| Bottom cavity floor and perimeter samples | Above, +Z tool body | Ø4 cutter, 25 mm cutting/neck length, Ø6 shank |
| Top cavity roof/perimeter samples | Underside, -Z tool body | Ø4 cutter, 8 mm cutting length, Ø6 shank |
| Plate-gasket seats, upper/lower | Open face of each half | Ø1.5 finishing tool for R1 corners; 2–3 mm cutting length, Ø3 shank |
| Joint foam seats | Above | Ø1.5 tool, 2 mm cutting length, Ø3 shank |
| Washer seats | Above | Ø4 tool, 3 mm cutting length, Ø6 shank |
| Deep screw wells | Underneath | Ø4 tool, 24 mm working length, Ø6 shank outside the shell |
| Top screw pilots | Underside | Ø1.6 drill, 6 mm cutting length, Ø3 shank |
| Rear insert window, centre and corner samples | Outside rear, +Y tool body | Ø4 cutter, 8 mm cutting length, Ø6 shank |
| Foot recesses | Underneath | Ø4 cutter, 2 mm cutting length, Ø6 shank |
| Controller pilots / insert floor pilots | Above | Ø1.6 drill, 4–5 mm cutting length, Ø3 shank |

No v1-style hidden gasket shelves remain. The rear-window operation is a
separate side setup; the bottom requires access from both open top and
underside. Horizontal blind insert mounting was the discovered obstruction
and was redesigned rather than treated as cleared. These are sampled
approach checks, not complete surface coverage, CAM simulation, holder/
fixture design, tap runout verification, deflection analysis or shop approval.
In particular, Ø4 wells are 21.16 mm deep: predrilling and flat-seat finishing
need suitable reach/tooling confirmed by the machinist.

After forced recompute, bottom, top, insert, plate and button tips are valid
single solids. No shell/board/plate/insert/button intersections were found.
Both shells remain clear of all eight plate gaskets, the four joint pads
and spacers; spacer and foam contact areas are fully supported. Six cap
references clear the Top Case with provisional 4 mm travel; the printed
slider clears its full 2 mm travel. Feet do not obstruct the screw wells.
The modeled 0.4 mm seam and nominal foam heights still need physical tests.

Ready for my assembly-order review, then test printing. Suggested
review sequence is: fit rear insert and button/actuator arrangement; fasten
insert before controller; fit controller and cable; install lower plate pads,
corner joint pads and nylon spacers; lower the preassembled floating switch
plate/PCB and connect it; fit upper pads, close Top Case, tighten underside
screws gently; apply feet after confirming access/fit. I need to verify
cable service space, button engagement, retaining the loose spacers during
closure and actual fastener fit. No test print, fabrication order or release
was performed.

**Step 7 completed — feet cover the main screw wells:**

The four foot recesses are now concentric with the shell screw wells instead
of separate. Screw, top tap, spacer and foot centres move together to
**(-6.40,6.40), (63.55,6.40), (-6.40,-44.50), (63.55,-44.50) mm**.
They were moved slightly inward so the Ø8.4 × 0.3 mm recesses stay within
the rounded exterior. Bottom cavity corner radius increases from R3 to
**R4.5**, retaining about 1.14 mm material beside the relocated Ø4 wells.
The case footprint, port positions, board/plate datums, screw lengths,
head-seat heights and nominal 0.4 mm isolated joint gap remain unchanged.

The four joint foam pads/pockets shift 0.3 mm toward the centre along X to
retain spacing from the relocated washer seats: new pad XY origins are
(-3.2,7), (55.35,7), (-3.2,-47.6), (55.35,-47.6). All four still have full
12.5 mm² contact at both faces; their dimensions/compression are unchanged.
Nylon spacers move with the screws. Fit/collision and straight driver checks
pass, and Ø4 long-tool / Ø1.6 pilot approaches at all relocated mounts clear.
Both shells remain valid single solids after forced recompute.

Feet use their own pressure-sensitive adhesive; no permanent glue is
specified. Each foot covers its Ø4 access well, retaining about **36.95 mm²
of adhesive contact (74.6% of the modeled 49.51 mm² mount face)**. Adhesion,
bridging the opening, desk grip and reuse need physical testing. Shell
servicing now requires peeling off the feet; allow replacement feet/spares.
The existing two additional small underside openings are unchanged: they
are the through-tapped **rear-insert floor mounts**, at (7.75,2.25) and
(44,2.25), with nominal M2×4 screw tips flush underneath. They are not
additional shell-closing screws and remain visible between the feet.

For the cleaner appearance, prefer **opaque black SJ5402** instead of clear
SJ5302. 3M's [black product](https://www.3m.com/3M/en_US/p/dc/v000093481/)
and [series dimensions](https://www.3m.com.sg/3M/en_SG/p/d/b5005035203/)
identify the hemispherical urethane part as Ø7.9 × 2.2 mm. The conservative
Ø7.94 model envelope and existing recesses fit either nominal size. Sweden
stock/pack size for the black version has not been confirmed; verify the
exact colour/SKU before ordering. No purchase was made. The foot references
are now shown opaque and labelled with the preferred black part.

### Case v3 — overlapping, concealed joint, 2026-11-16

V2 cleanup: I requested removal of `V1 construction` from the v2
FreeCAD file. Its 121 unused objects (old top, frame, floor and owned history/
origins) had no active dependents and were removed. All five active body
volumes remained unchanged and their tips recomputed valid. V2 was saved at
`case/v2/case-v2.FCStd`, then independently copied to
**`case/v3/case-v3.FCStd`**, document label `Case v3`. No links back to another
FreeCAD document were found. V1's separate source file remains untouched.
The v2 flat isolated joint is retained as its own comparison checkpoint.

V3 explores my supplied overlapping-shell concept. The Top Case has
an outer skirt that passes down around a recessed shoulder on the Bottom
Case, concealing the internal gasket gap without relying on metal contact.
The exterior footprint, plate/PCB/port placements, feet-over-screw arrangement,
fasteners and gasket compression are inherited from the final v2 checkpoint.

| Joint feature | V3 initial dimension |
| --- | --- |
| Internal case-joint gap | 0.40 mm, Z18.66..19.06, unchanged |
| Top skirt overlap below the lower rim | 2.50 mm |
| Skirt thickness | 1.20 mm |
| Side clearance between skirt and shoulder | 0.30 mm per side |
| Top skirt lower end | Z16.16 |
| Bottom shoulder ledge | Z15.96 |
| Lower-lip axial clearance | 0.20 mm |
| Bottom shoulder setback | 1.50 mm = skirt thickness + side clearance |
| Shoulder plan profile | 76.55 × 57.50 R2.5, X-9.70..66.85, Y-47.80..9.70 |
| Skirt inner profile | 77.15 × 58.10 R2.8, X-10.00..67.15, Y-48.10..10.00 |

Native `Recessed joint shoulder` Pocket removes the exterior top band down
2.7 mm from the lower rim. Native `Overlapping skirt` Pad extends the top
shell down by 2.9 mm from its original lower face. Both sketches have two
fully constrained rounded loops, with dimensions linked to `Case dimensions`.
`Shoulder edge breaks` uses 0.1 mm and `Skirt edge breaks` 0.15 mm. The old
Top Case seam chamfer was removed so it does not leave a second groove at
the now-hidden internal joint.

This hides the wide gasket joint; it does **not** make a zero-clearance,
seamless housing. A fine separation/shadow line remains at the skirt's lower
edge, including the edge breaks. Only the Bottom Case's upper band is
recessed in this iteration; the lower body and feet retain the original
footprint. The skirt is not a compression stop: nylon spacers still control
the internal 0.4 mm joint and the plate-gasket stack remains unchanged.

After forced recompute all five active bodies are valid single solids.
Metal shell volume overlap is zero; minimum separation is 0.20 mm at the
lower lip. No collisions with the plate, controller, switchboard, button,
printed rear insert, gaskets or nylon spacers were found. The four secondary
foam pads retain full 12.5 mm² contact on each side; six keycap references
clear provisional 4 mm downward travel. Straight driver access remains clear
at all four screw wells. The original 0.3 mm plate/tab cavity clearance is
unchanged; side/lip tolerances and the 1.2 mm skirt need prototype validation.

Sampled Ø4 cutter approaches to the exterior shoulder from above and to the
top cavity from below are clear. The bottom shoulder is accessible from the
open top; the top skirt cavity opens wider toward its underside, avoiding a
new hidden shelf. This is a geometric access screen, not a complete CAM/
fixture/tool-holder review. Final finishing, coating allowance and shop
acceptance remain unverified. No test print or manufacturing release.

Both v2 cleanup and the v3 iteration are saved. Their FreeCAD tabs were
closed after completing the work, as I requested. I accepted the current v3 geometry as a checkpoint before further exploration
of the visible lower-edge seam. No additional seam geometry was changed
for this checkpoint. V1 was moved byte-for-byte from `case/case.FCStd` to
`case/v1/case-v1.FCStd` so all three versions have separate folders.

#### V3 refinement — recessed visible lower wall

Following the accepted overlapping-joint checkpoint, I requested a
more deliberate overhang so the remaining side-profile gap reads as a
shadow line. `Recessed lower wall` is a native annular Pocket removing
**0.8 mm from the lower shell's exterior perimeter** through its full height.
It leaves the existing more deeply recessed upper shoulder intact. The
Top Case keeps the 79.55 × 60.50 mm footprint; the lower exterior is now
**77.95 × 58.90 mm R3.2**, X-10.40..67.55, Y-48.50..10.40. The small axial
clearance remains behind the overhang, rather than between aligned faces.
This remains a separated joint, not a physically seamless/zero-gap housing.

Supporting changes keep the smaller lower shell practical:

- Four shell screw, foot and nylon spacer centres are now **(-5.60,5.60),
  (62.75,5.60), (-5.60,-43.70), (62.75,-43.70)** mm. Foot recesses remain
  Ø8.4 × 0.3, covering the Ø4 screw wells. Screw lengths and Z datums are
  unchanged. Their inward move keeps the recesses within the new exterior.
- Bottom cavity plan radius increases to **R7**, retaining approximately
  1 mm of metal beside the moved screw wells; straight opening dimensions
  remain 68.15 × 49.10 mm. Nominal straight wall thickness is now 4.9 mm.
- Secondary foam pads and pockets shift another 0.3 mm inward along X:
  pad origins (-2.9,7), (55.05,7), (-2.9,-47.6), (55.05,-47.6). Top cavity
  radius increases to **R21** for full corner backing. Pad sizes, thicknesses,
  all plate gasket positions, plate height and nominal compression are unchanged.
- Printed insert panel depth shortens from 5.7 to **4.9 mm**, ending at
  **Y10.40** to remain flush with the recessed rear wall. The controller,
  USB throat centre, switch and button placements are unchanged; button face
  at Y10.50 is now approximately 0.1 mm proud. Slider travel still clears.
- New edge breaks are 0.2 mm at the lower underside, 0.1 mm at the recessed
  ledge and 0.2 mm at the new rear-opening mouth. Existing top skirt edge
  breaks remain. New ring sketch is fully constrained and driven by
  `LowerWallSetback` in `Case dimensions`.

Forced recompute leaves all five active bodies valid single solids. No
shell/plate/board/insert/button overlaps were found. Shell metal separation
remains at least 0.20 mm; internal joint gap is still 0.40 mm. All secondary
foam pads retain full 12.5 mm² support on both faces; washers retain full
annular contact. Feet retain their adhesive annulus around the access holes.
All four straight driver paths clear, cap references clear provisional 4 mm
travel, and the slider clears its 2 mm travel. No manufacturing release or
physical fit/grip/acoustic validation is implied. V1 and v2 were not changed
by this refinement; the earlier v3 geometry remains in Git checkpoint 8660aa0.

### Case v4 — upright walls with an inclined upper deck, 2026-11-16

Independent file: **`case/v4/case-v4.FCStd`**, label `Case v4`, copied from
the refined v3. The first v4 study tilted the whole case and used an angled
underside. I preferred upright outer walls, so that first study is
superseded (a local safety copy is retained under hardware/backups).

**Current v4 layout:**

- Outer walls are upright, base is level; the former global 4° case lean,
  1° lower-wall taper and added underside wedge were removed.
- Top surface, plate, switchboard, switches/keycaps and gasket interfaces
  incline **4° rear-high**, using the original local pivot (0,-43.5,19.86).
  The root `Keyboard assembly` placement is identity. The November 19
  hierarchy cleanup removed the shared `Angled upper assembly`: the plate
  and switchboard retain their poses directly, while Switches, Keycaps and
  gasket/spacer reference containers carry the same 4° transform.
- Controller, printed rear insert, power button and USB positions stay level
  at their existing v3 coordinates. The existing FFC now connects level and
  angled boards; cable length, bend and assembly access need physical review.
- Outer plan corners remain R6 and the nominal broad top chamfer 1.2 mm.
  V3's recessed lower wall and overlapping skirt remain, with no nominal
  metal-face collision. This is still a separated joint with a shadow line.
- Same SJ5402 foot references, size and height; their mount faces are level
  at Z-5.2 and lowest points Z-7.4. No taller rear feet.

**Reference hierarchy cleanup — 2026-11-19:** Reference Parts now contains
both PCBs, Switches, Keycaps, the FFC, Plate Gaskets, Case Joint Pads and
Spacers, Fasteners and Feet. Switch Plate stays outside it alongside the
Top Case, Bottom Case, Rear Insert and Power Button. Overlapping logical
memberships were replaced by one physical parent per reference. All 45
affected world placements were checked unchanged; all five active designed
bodies remain valid single solids. This changes tree organization and
visibility only; PCB and case geometry were not edited.

**Shell construction:** upper shell/interface geometry is transformed by a
vertical affine shear that inclines horizontal faces while keeping vertical
wall generators vertical. For the reference coordinates:

`x' = x; y' = y; z' = 19.86 + (z - 19.86)/cos(4°) + tan(4°)*(y + 43.5)`

The vertical scaling preserves the normal distance between parallel gasket
contact planes. The actual plate/board/gasket reference assembly uses a true
rigid 4° rotation, preserving part dimensions. Upper gasket pockets were
recut with their rigidly transformed native profiles to eliminate small
corner interferences between the two constructions. All eight plate pads
have their full 15 mm² seat contact; all four case-joint foam pads have full
12.5 mm² contact on each face, and nylon spacers have full annular contact.

Bottom shell retains the native level floor/posts and lower geometry below
Z10. The transformed upper wall region starts above Z8 and joins through the
overlap. Its rear opening is filled before transformation, then recut at the
original level port location. The new upper opening edges have 0.15 mm breaks;
the retained lower opening edges keep their previous breaks. The separate
printed insert returns to its native upright `Insert face edge breaks` tip;
its prior tapered finishing feature was removed. No third case component
or hidden support part was introduced.

**Main shell screws:** axes remain vertical at (-5.4,5.4), (62.55,5.4),
(-5.4,-43.5), (62.55,-43.5). Counterbores are recut **Ø4.2** with horizontal
head seats, so ordinary flat-bearing button heads do not sit on a 4° ramp.
Rear seat Z19.2090 / front seat Z15.7896 gives well depths about 24.71 /
21.29 mm from the level underside in the November 16 baseline. That baseline
used M2×6 screws with about **2.73 mm nominal engagement**, superseded by
the M2×4 adaptation below. Vertical top pilots are recut Ø1.6, 5.2 mm above the
local joint entry, leaving about 2.47 mm beyond nominal screw tips. Tap/runout
and torque still require shop validation. Foot adhesive support is now
35.66 mm² each (about 72.0% of the reference mount face) around the enlarged
well openings. Feet must still be removed/replaced for shell service.

The level base restores the two through-tapped rear-insert floor holes; the
insert feet and M2×4 screws retain their prior positions and nominal flush
underside tips. The previous wedge's blind-floor interpretation no longer
applies. These are distinct from the four main shell screw wells under feet.

**Checks:** all five active body tips recompute valid as single solids. No
shell collisions with the plate, boards, insert, button, gaskets or spacers
were found. Minimum metal separation remains about 0.2 mm. Six cap references
clear at rest and with provisional 4 mm travel along the tilted switch axis;
button clears its full 2 mm slide. All four feet land level with supported
adhesive annuli; all four heads/straight Ø3 mm driver approaches clear. The
controller placement has no rotation; switchboard/plate have the shared
4° pose. These are reference-CAD checks, not physical fit validation.

**M2×4 adaptation — 2026-11-17:** I selected one screw size for all nine
positions: black carbon-steel M2×4 button/lens heads with hex sockets, based
on the PDKKFF listing screenshot. Its conflicting “countersunk” prose is not
the selected head geometry. The reference envelope remains Ø3.5 × 1.3 mm;
verify delivered dimensions, hex size and coating before manufacture.
Included steel washers and nuts are unused; the four nylon joint spacers
remain necessary.

`M2x4 screw seats` (`ShortScrewSeats`) extends the four Ø4.2 bottom wells
upward **1.26845 mm**, to rear head-seat Z20.47747 / front Z17.05805.
This preserves **2.00 mm nominal thread engagement**, with about
1.5 mm material at the bearing centerline, reducing to approximately 1.35 mm
at the inclined edge above the head seat. A full
2 mm seat raise would retain 2.73 mm engagement but leave only about 0.9 mm
of material, so it was not used. The top pilots, thread axes, joint spacers,
feet, gasket interfaces, controller/insert mounts and outer shape are unchanged.
Main wells are now approximately 25.98 / 22.56 mm deep from the underside.
Nine hex-socket reference screws are shown; threads are not modeled.
Physical torque/strip-out, printed insert conversion and shop tooling checks
remain pending. This stored finishing feature must be regenerated after
upstream edits; baseline spreadsheet cells remain historical, with finished
values explicitly recorded in rows 34–36.

**Editability/manufacturing limits:** `Upright bottom case` (internal name
`AngledBottomFinish`, followed by `ShortScrewSeats`) and `Upright top case` (`UprightTopFinish`) are stored
BREP results, with the baseline native history retained. Bottom feature
`RebuildData` records the shear matrix, split regions, port construction and
per-corner seats. They do not rebuild automatically after angle/upstream
changes. Regenerate both shell finishes and deck pose together. Spreadsheet
angle cells remain labelled reference-only; the former taper reference is 0°.

This revision needs a fresh complete machining review. Upright walls and
vertical screws remove the whole-body lean, but inclined contact planes,
local gasket pocket geometry, long rear counterbores, tap entry/runout and
fixturing still need shop/CAM confirmation. Earlier v2/v3 sampled checks do
not approve this new geometry. Do not release for machining from this study.

V4 geometry was saved and committed in checkpoint `3298334`; v3 remains its
preceding design. No physical test print, order or manufacturing release was
performed. The current consolidated purchasing BOM is in the sourcing section
above; subsequent BOM documentation cleanup does not change geometry.

### Importing the electronics into FreeCAD

Use **STEP** for the electronics reference solids. In each KiCad PCB editor choose **File → Export → STEP / GLB / BREP / …**, select STEP, and include board body and components. Substitute matching STEP models for standard WRL references where available. Tracks, copper pours and silkscreen are unnecessary for a first mechanical reference and add complexity. Use a deliberate origin and verify the result against the outline and mounting-hole coordinates above.

For a reproducible export using the board-local XY origins (run from the repository root on this Mac; create `case/reference/` first):

```sh
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb export step \
  --subst-models --user-origin 123.6x67mm \
  --output case/reference/controller.step pcb/controller/controller.kicad_pcb
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb export step \
  --subst-models --user-origin 96.915x54.7mm \
  --output case/reference/switchboard.step pcb/switchboard/switchboard.kicad_pcb
```

Current CAD references are **`case/reference/controller.step` and `case/reference/switchboard.step`**, refreshed from both current saved boards on 2026-11-15. **STEP only is retained for CAD; the two redundant PCB STL files were removed at my request.** The sourced switch STEP/provenance and existing case document/backup were preserved. This folder is ignored by Git because PCB references can be regenerated. Use STEP for FreeCAD modeling, and STL only when a mesh is needed. To regenerate STL, use the same command with `export stl` and a `.stl` output extension. Exported XY bounds match the saved profiles; STEP file structure contains PCB/component solids and the STL files contain nonempty triangle geometry. These checks do not establish complete model dimensions or successful import into the existing FreeCAD document. Save any current editor changes before exporting. Inspect the export log for missing/invalid component models and measure the resulting STEP; a successful command alone does not establish complete components or correct clearances.

Open the existing `case/v1/case-v1.FCStd` in FreeCAD and use **File → Import** to add each STEP to that document. Preserve the existing case work. Group each PCB and its components together so the complete board can be moved as one reference assembly; keep the case/plate as separate editable CAD geometry. Import the two boards separately and set their assembly placements explicitly; their arbitrary KiCad sheet coordinates do not define their stacked positions. Derive plate centers and mounting bosses from the documented datums or imported geometry, then check component collision, cable service space and floating travel. Re-export/reimport when PCB geometry changes; plain STEP import is a snapshot, not an automatic KiCad link. A dedicated KiCad StepUp integration is optional and is not required for this workflow.

Model limits: the current XIAO STEP is an older Sense/XIAO placeholder, **not a dimensionally verified Plus model**. The C&K switch STEP was converted from a faceted model. The local socket STEP describes the hot-swap socket, **not the mechanical switch, plate or keycap**. Include accurate selected switch/keycap models before defining vertical clearances. The supplier FFC drawing is in `docs/datasheets/`, and its land pattern is now on both boards. The FFC STEP is a project-generated closed-envelope placeholder, not supplier CAD or an open-latch model. Standard component models depend on the installed KiCad 10 3D library; controller models additionally reference personal files documented in [WORKFLOW.md](WORKFLOW.md#models). Check every missing or substituted model.

### CAD decisions still open

Establish controller placement relative to the switch grid; vertical board separation; selected battery and lead routing; exact switch/keycap heights; plate and gasket thickness/travel; USB/power actuator apertures; FFC cable orientation/length and latch/insertion clearance; antenna clearance to aluminum/battery/upper PCB; case wall/boss dimensions and electrical insulation. Use the selected EEMB LP401730 envelope and reservation below; it has not been purchased or physically fitted. Preserve the floating plate arrangement and three separate controller mounting points. Do not treat this handoff or a placeholder STEP as a fabrication release.

Reference documentation: [KiCad 10 3D export](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html), [FreeCAD importing geometry](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Std_Import.md).

Saved-board SHA-256 at measurement:

- Controller: `fe334634956c1ecd1bd339d22f7ed7beefcef4a83a1d0d6394d211e2470467b3`
- Switchboard: `976bf0efd4c458b076f8b9b3259172113661b71a37ffd5f5f88c6c4636ad2c28`

## Final FFC revision checks — 2026-11-15

Both board editors were updated directly through live IPC; no offline PCB candidate was promoted. Pin-to-net maps were compared before/after and are identical on both boards. Switch centers, all non-J1 pad sizes/drills, controller mounting holes, battery window and antenna keepout were preserved. D5 placement and component reference text were adjusted for clearance; `vibekbd v1` remains on both front silkscreens. Existing rule settings and exclusions were retained.

- Controller DRC/parity (local report): zero violations, unconnected items and parity issues; ERC (local report): zero violations.
- Switchboard DRC/parity (local report): zero violations, unconnected items and parity issues; ERC (local report): zero violations.
- Both bottom GND fills form one connected outline. Socket PTH annular rings remain 0.20 mm; the switchboard's closest drill edges remain 0.464806 mm. FFC signal-land copper gap is 0.20 mm.

Controller routing is 78 segments and 10 vias; battery nets retain 0.5 mm traces. Controller 3V3 uses 0.2 mm routing to the fine-pitch connector; the switchboard retains its local 0.3 mm decoupling links. The controller's battery/module ground stitches were preserved/restored. STEP/STL files in `case/reference/` were regenerated for both boards; the existing FreeCAD case document was not modified. These are prototype checks, not a manufacturing release: castellations, exact cable contact orientation, battery selection, case/antenna clearance, latch access and hardware/ZMK operation remain to be validated.

Battery dimension comparison completed: EEMB bare-cell drawing = 31 × 17.5 × 4.3 mm; selected Amazon.se B08HH2VLZ7 second gallery image = 32.0 × 17.5 × 4.3 mm finished pack. The existing reference model matches the selected pack and stays unchanged. Retain the separate 20 × 35 mm planning reservation and 6.5 mm provisional height allowance; those are design clearances, not battery dimensions. Delivered-sample and case-fit checks remain pending.

## Initial controller battery-support placement — 2026-11-15 (routing superseded below)

Applied directly through live IPC after capturing the unsaved board and schematic/project in a timestamped backup. **58 × 35 mm, R1 corners** includes continuous FR-4 support under the selected 32 × 17.5 × 4.3 mm battery. This supersedes the electronics-only compact-board proposal; retaining the USB/switch positions and supporting the battery on PCB requires the larger common substrate. The current board now fills the provisional 58 × 35 mm floor; the case needs clearance around this PCB as well as its wall/boss space. The upper switchboard is 57.15 × 38.1 mm; neither board fixes the case outer size.

U1/USB, SW1 and H1 are unchanged. H2 moved below SW1 to (158.4,77.5); H3 moved to (126.8,98.8) at the lower-left; all three 2.2 mm holes remain. A nominal 5 mm diameter head/boss disk at each hole clears the modeled battery and component bodies; actual screw/boss hardware and insertion tools remain to be selected. J1 moved to (152.6,94.55), centered across the board and farther inside the lower edge, with its numbered interface unchanged. J2 is now the approved mating Molex at (153.75,85.5), 90°, with pin 1 BAT_POS/pin 2 GND preserved. The local footprint derives from installed KiCad's 53261-0271 land pattern: original pad dimensions/pitch retained; silkscreen strokes raised to 0.15 mm. Its standard KiCad Molex STEP model is attached at unit scale. Global libraries were not edited.

BT_REF1 is at (171.6,84.5) on the right support area. A two-copper-layer rule area covers the 20 × 35 mm reservation: pads, vias and tracks excluded, masked GND pour permitted. Do not place components, screw holes or exposed solder features beneath the pouch. The existing independent antenna keepout and embedded U1 castellated window are unchanged. The bottom GND zone was extended and refilled; it remains one connected outline, with original zone settings retained.

Validation: **0 configured DRC violations, 15 unconnected items, 0 schematic parity issues; ERC 0 violations**. No rules/exclusions were changed. Existing non-J2 pad sizes/drills and all J1/J2 numbered nets were compared before/after. Controller is deliberately still unrouted; these checks do not establish electrical completion. Top and angled 3D views show separate battery, module, switch, header and mounting areas; the cable/plug, screw heads, upper switchboard, adhesive and case are not fully modeled. Physical polarity/charging, RF/metal clearance, internal-castellation acceptance, exact replacement-header JLC availability and full assembly fit remain pending.

Controller STEP/STL exports in `case/reference/` were refreshed with the battery in its applied location and the Molex header. Use these for case development; keep the existing FreeCAD case work. No case document, switchboard design or firmware was modified.

### Placement refinement before routing — 2026-11-15

Following discussion, J1 moved **14.665 mm right and 2.500 mm inward** to (152.600,94.550), retaining 0° front-side orientation. Both FFC connectors remain parallel; no 90° cable turn is introduced. Its closed-body mouth now sits 3.668 mm inside the controller lower edge, reserving more room before the case wall. H3 moved 22.2 mm left to **(126.800,98.800)**. H1 and H3 now form the left mounting pair; H2 stays at **(158.400,77.500)** below the power switch. USB/module, SW1, battery and Molex J2 are unchanged. Exact case registration, latch opening, mated-cable bend space and floating travel still require assembly validation.

Live snapshot taken before the grouped IPC move; GND zones refilled and saved. Only J1 and H3 footprint placements/reference fields changed; their relative pad geometry, nets and 3D models were verified unchanged. Configured DRC: **0 violations, 15 unconnected items, 0 parity issues**. No routing performed. Current controller STEP/STL and top preview were refreshed; case document untouched.

## Routed final controller placement — 2026-11-15 (current revision)

I finalized **J1 at (142.200,94.100), 0°**, below the XIAO, and **J2 at (155.200,88.575), 90°**. H1=(126.8,70.4), H2=(158.4,77.5), H3=(126.8,98.8). All other component placements, model transforms, pad sizes/drills, numbered nets, board edges, battery support and antenna rule areas were preserved exactly from that live snapshot. The prior centered-J1 placement is superseded. No component adjustment was needed to route it. The closed FFC body mouth is now 4.118 mm inside the lower edge, with 4.515 mm MP copper clearance; parallel cable-entry orientation is unchanged.

Routing is applied live in grouped undo steps: **135 track segments, 20 through vias, 0.7/0.3 mm copper/drill**. BAT_POS and BAT_SWITCHED remain **0.5 mm**, with lengths approximately **18.92 mm** and **29.31 mm**. FFC signals and 3V3 use **0.2 mm**; local module/header GND stitches and the battery-ground bridge use **0.3 mm**, with **0.2 mm** FFC ground escapes. The four row nets fan out onto the bottom layer near J1 to cross the other signal paths without moving footprints. U1 pad 29 connects by a dedicated routed GND bridge to the main ground network. The refilled B.Cu ground has **two fill regions electrically joined by the ground bridge/vias**; there are no unconnected ground items. Original island removal, thermal/clearance settings, antenna exclusion and intentional rule exclusions remain unchanged.

Configured DRC, unconnected and schematic parity (local report): **0 / 0 / 0**. ERC (local report): **0 violations**. Metrics/source hash (local report). Top and bottom 3D views were reviewed; component locations and smooth battery support remain clear in the reference model. Current controller STEP/STL and the CAD coordinate table were refreshed. ERC also exposed a pre-existing redundant 2.54 mm wire stub extending from the BAT_SWITCHED label at SW1 pin 1. The closed schematic was backed up and only that stub removed; before/after exported netlists were identical. Earlier ERC summaries that claimed zero missed this warning; the archived older reports retain it. The current ERC report is clean. No rules were disabled. No switchboard, case document or firmware change was made. This establishes configured electrical/geometry checks, not a fabrication release; the previously listed internal-castellation, replacement-header sourcing, battery polarity/charging, cable/stack and RF validation items remain open.

Battery silkscreen: simplified at my request to one 17.5 × 32 mm F.SilkS rectangle (0.15 mm stroke) and centered BATTERY text (1.2 mm high, 0.18 mm stroke). No pictogram or extra specifications. Stored in BT_REF1 and its local footprint; 3D model retained. DRC/unconnected/parity remain zero; no routing, copper or placement changes.

CAD export cleanup — 2026-11-15: both current populated STEP assemblies refreshed with their documented local origins; nonempty solid BREP structures and internal STEP references checked. Only the redundant controller.stl and switchboard.stl exports were removed. Use STEP for FreeCAD case modeling; regenerate STL on demand. Existing FreeCAD case and sourced switch reference are preserved.


### Case v5 — PET-CF and purchased heat-set inserts, 2026-11-24

I bought CNC Kitchen **M2×3** inserts (TC-M2x3.0; quantity purchased not
recorded). V5 uses **nine**: three controller, four top case and two rear
panel. Their official reference dimensions are length3.0 / OD3.6 / hole3.2 /
minimum surrounding wall1.3 mm, with blind pocket depth at least length+1 mm.
See the [manufacturer's guide](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf).
The V4 printed-option discussion above is historical; **V5 is the insert-ready
print candidate**. V4 remains unchanged for machining.

Independent file: `case/v5/case-v5.FCStd`, copied from the live V4. All nine
fasteners remain the selected M2×4 hex-socket button heads. Outer case shape,
4° deck, board/plate/keycap/port/button placements, gasket seats and feet are
unchanged. No PCB geometry, routing or schematic was edited.

- **Controller:** existing Ø6.5 posts receive Ø3.2 ×4 mm blind pockets from
  Z0 to -4, with 0.2 mm entry leads. Installed inserts span Z-3..0, nominal
  screw engagement2.4 mm. At least1.5 mm floor remains below the pockets.
- **Top Case:** four vertical Ø3.2 ×4 mm blind pockets, with shallow Ø3.8
  flat entry recesses0.15 mm above the local angled joint entry and0.2 mm
  leads. Inserts sit flush to those small flat seats, not to the whole angled
  underside. M2×4 nominal engagement is1.85 mm. Existing deeper narrow pilot
  remnants remain beyond the full-size pockets; the inserts have at least
  1 mm full-size relief behind their3 mm length. Nylon joint spacers retain
  outer annular support; the enlarged mouths reduce their inner contact area.
- **Rear panel:** obsolete front feet/driver cuts are replaced by Ø6.5 lugs
  at (7.75,5.25) and (44,5.25), shifted3 mm rearward. Lugs span Z-3..1.5;
  insert pockets open from the panel underside and extend4 mm upward, with
  0.2 mm leads. Initial roof thickness0.5 mm, increased to1.5 mm in the print refinement
  below; installed inserts span Z-3..0.
  The bottom case has Ø7.1 receiving pockets (0.3 mm radial clearance).
- **Rear screws:** now enter upward from outside the bottom, through Ø2.4
  floor clearance holes. Ø4.2 ×0.5 head recesses leave2 mm bearing thickness.
  Head seatZ-5, screw tipZ-1 gives2 mm insert engagement. Heads reachZ-6.3,
  still1.1 mm above the nominal foot bottomsZ-7.4. The two old floor tap
  holes at Y2.25 are filled. Rear screws are not hidden by the four feet.

Stored finishing tips are `PrintedBottomMounts`, `PrintedTopMounts` and
`PrintedRearMounts`; each retains its source link and dimensions in
RebuildData. They require regeneration after upstream geometry changes.
The rear panel starts from `InsertSliderTrack`, preserving the port/button
channels, and reapplies0.15 mm exterior edge breaks after replacing the mounts.
Nine brass envelope references are under Reference Parts / Heat-set Inserts.
They represent installed dimensions, not supplier knurl/thread CAD.

**CAD checks:** all five designed bodies are valid single solids. Nominal
bottom/top, bottom/panel, panel/controller, panel/button, bottom/controller,
top/switchboard and top/plate intersections are zero. All nine screw envelopes
clear the three revised plastic bodies. Surrounding-wall ring checks out to
radius3.1 mm find no deficits over the installed3 mm lengths (top checks start
0.1 mm past the shallow mouth transition). This covers the selected1.3 mm
wall allowance around nominal OD3.6 inserts. Physical installation, pull-out,
torque, print tolerances, spacer compression and assembly remain unverified.

The export package in ignored `build/print/v5/` contains only the five actual
parts as STEP/STL; no fit coupon or test export is included, as requested.
PET-CF is the selected material; the exact filament grade/profile is not
specified. No universal shrink/annealing correction or installation temperature
is assumed. Nominal insert holes remain the manufacturer's3.2 mm starting
size; physical installation and printed fit remain unverified.

Exported top is rotated176° around X to put its upper face down; panel/button
rotate-90° to put their outside faces down; bottom and plate stay flat.
Orientations are starting points, not a validated support/slicing recipe.
STEP re-import and closed-mesh checks accompany exports.

#### V5 print refinement — 2026-11-24

PET-CF remains selected; the exterior,4° deck, components, insert axes and
all nine M2×4 screw positions/seats/engagements remain unchanged.

- Added Ø7.2 housings around the four Ø4.2 shell screw wells, giving1.5 mm
  nominal radial housing wall. They run from the floor to0.75 mm above each
  head seat. This reinforces the thin cavity-side housing, not the bearing
  ledge itself; the earlier approximately1.35 mm minimum ledge remains.
  Moving that seat would change the M2×4 engagement. Roots of the three
  controller posts and four housings receive0.8 mm fillets.
- Added relief around foam/spacer envelopes with0.2 mm allowance on the
  reinforcement only. Original support faces remain intact. This resolved
  an initially detected0.485 mm³ overlap with a joint pad.
- Rear-panel lug tops rise fromZ1.5 to2.5. The blind pockets still stop atZ1,
  giving **1.5 mm roofs** across the full bore footprints. Root junctions
  receive0.6 mm blends where applicable; bases get0.15 mm insertion leads.
  The original five USB/slider pocket tools are recut after blending, so
  the passages remain open.
- Rear lug receiving pockets remainØ7.1 with0.3 radial clearance, extend to
  Z2.8 and finish with **45° conical roofs** up toZ6.35. These avoid abrupt
  horizontal receiving-pocket ceilings when the bottom is printed upright.
- The Top Case inner skirt gets a longer, approximately0.5 mm vertical
  assembly ramp. Its existing bottom opening and outer edge stay unchanged;
  the relief tapers inward to the existing cavity. The thin lip was not
  further widened or thinned at its end.

The active finishing tips are PrintStructuralBottom, PrintAssemblyTop and
PrintPanelLugs, based on the previous printed mount features. Source links
and RebuildData retain the operations/dimensions; these are stored shapes,
not automatically regenerated features. Material behind the gasket pads
and insert bosses remains solid; mass reduction was limited to functional
clearance/lead-in relief rather than hollowing the loaded corners.

Checks after refinement: all three revised parts are valid single solids,
and top/bottom outer bounds are unchanged. The full1.5 mm rear blind-hole
roof disks remain supported. Tested nominal collisions with both PCBs,
plate, button, mating parts, gasket/joint references and screw envelopes are
zero; the five native port tool volumes intersect the finished panel by zero.
Source board/plate/button geometry was not changed. All five regenerated
STEP files re-import as valid single solids; all five STL files are closed.
This is a CAD/mesh check, not strength, support/slicing or physical fit validation.


## Switchboard v2 same-face FFC revision — 2026-11-27

This correction is now the sole active [switchboard project](../pcb/switchboard/switchboard.kicad_pro), promoted on 2026-12-10 from the former `pcb/switchboard-v2/` development folder. The original is archived locally as `pcb/archive/switchboard-v1/` and ignored by Git. It was copied from the live switchboard, including its current routing, after a recovery snapshot. J1 retains its underside placement, connector part, orientation and cable-entry direction. Its physical signal order is reversed in the schematic and PCB to work with the measured same-face (Type A) cable, which connects controller pin N to switchboard pin 11−N. The controller and firmware interface retain their existing assignments.

| Switchboard v2 J1 pin | Net | Controller J1 pin through same-face cable |
| --- | --- | --- |
| 1 | GND | 10 |
| 2 | 3V3 | 9 |
| 3 | ROW0 | 8 |
| 4 | ROW1 | 7 |
| 5 | Unused | 6 |
| 6 | Unused | 5 |
| 7 | SR_DATA | 4 |
| 8 | SR_CLK | 3 |
| 9 | SR_LATCH | 2 |
| 10 | GND | 1 |

The original switchboard uses the opposite-face (Type B) cable with pin N to pin N. The v2 revision uses a same-face (Type A) cable. Verify the actual cable's mapping and power/ground continuity before powering either assembly. The prototype's observed ROW0 connection to controller J1 pin 3 with the original same-face cable establishes the reversal. Earlier power and key tests performed with that cable do not establish valid switchboard operation. Potential effects of the incorrect supply/signal mapping remain unverified.

J1 fanout and its three serial-control routes are rerouted for v2. Board outline, switch/socket/diode placement, footprints, models, and ground-zone settings are retained. Assembly fit, cable clearance, scanning and Bluetooth operation still require physical validation. The export task now selects the unchanged controller and this corrected canonical switchboard, and rejects an obsolete J1 mapping. Ordinary iterations stay in these files; version-named local archives are made only when I explicitly request a major checkpoint.


### Case v5 — physical print-fit corrections, 2026-11-27

I found the foam recesses too small, the floating plate able to twist and the
USB/button openings tight in the V5 print. The corrected design now replaces
the original V5 at `case/v5/case-v5.FCStd`, at my request on 2026-11-29.
PET-CF remains selected.

**Foam and plain seats:** the BOM reference is MaxCustom MC-10197 / MaxGaming
27673,90×130×2 mm PORON. I have the MaxGaming foam; the delivered free
thickness/grade has not been independently measured/identified here. V5 uses
that2 mm nominal free thickness. Cut **eight6×4 mm primary pads**, replacing
the earlier6×2.5 mm pads. Each pad has60% more plan area. Four secondary joint
pads remain5×2.5×2 mm; the relieved bottom liner is unchanged. The existing
sheet is still the source for all pads, with no additional sheet selected.

The revised seats are **plain notches open toward the case interior**, rather
than enclosed pockets. For each **6 × 4 mm** foam pad, the notch is **6.3 mm
wide** and its outer edge is **4.15 mm** from the inner pad edge: **0.15 mm
side/end allowance**, reduced from 0.4 mm. The cutter extends 3 mm inward
beyond the pad to remove the inner border. Small R0.3 corners soften the
notch ends. Lower backing stops at the seat floor; no raised cages or rigid
plate guides project into the cavity. Foam provides frictional retention;
physical resistance to plate twisting still needs assembly testing.

Lower floors are **Z18.16 mm**, 0.5 mm below the original Z18.66 land.
Upper floors are **Z22.86 mm**, 0.3 mm above the original Z22.56 underside
land, in the shared 4° local frame. Plate bottom/top remain Z19.66/21.36.
Both nominally 2 mm foam pads now install at **1.5 mm (25% geometric
compression)**, replacing the previous lower 1.6 / upper 1.8 mm arrangement.
The foam stands proud of the recesses so it contacts the plate; recess depth
is not the installed foam thickness. All eight pads retain 24 mm² modeled
floor contact. These are geometric targets, not a measured spring/preload
or settling prediction for the purchased foam.

**Switch plate:** increased from1.5 to **1.7 mm**, extending0.2 mm downward.
The top switch seating plane, key pitch, six14 mm holes, tabs and board/switch/
keycap placements are unchanged. The request concerns the printed plate,
not PCB laminate thickness. Confirm the actual switches fully latch on the
new thickness; the reference STEP cannot validate printed clip retention.

**Integrated rear wall:** rear panel/USB guide are now part of the bottom
case, including filled original window seams and restored lug-pocket wall
material. The former rear-panel mounting lugs, floor holes and two screws/
inserts are unnecessary. **V5 uses seven M2×4 screws and seven CNC Kitchen
M2×3 heat-set inserts**: controller3 + shell4. Four nylon joint spacers and
four feet remain. Legacy panel geometry is hidden under Construction (hidden)
for source history, not an active separate printed part. The coplanar spline/plane
rear skin was unified into one analytic exterior face and small remnants of the
old panel boundary were filled. The exterior is flush at Y10.4 mm; the
functional internal USB tunnel and button guide remain.

The five native USB/slider passage profiles are expanded **0.1 mm per side**
(0.2 mm overall in width and height), preserving centers and axial positions.
USB throat9.54×3.81 →9.74×4.01 mm; cable passage12×7 →12.2×7.2; outer entrance
14×9 →14.2×9.2. Power slider slot6.1×4.1 →6.3×4.3; outer track12.6×6.6 →
12.8×6.8. The two outer mouths get0.15 mm lead bevels. Button geometry and
actuator socket remain unchanged; the request was for case-opening clearance.

Finishing tips: FitBottomCase, FitTopCase and FitSwitchPlate. Source links,
RebuildData and spreadsheet reference rows38–47 record the changes; stored
shapes require regeneration after upstream edits. New foam references retain
FreeThickness/Compression parameters. No PCB, routing, schematic, firmware or
FFC electrical interface change was made.

CAD checks: three changed parts are valid single solids. Nominal half/plate/
board/button/foam/joint/screw and port-void intersections are zero. Foam seat
contact is24 mm² for each of eight pads. All four finished printable parts
re-import as valid STEP solids and closed STL meshes. These are geometry
checks, not physical fit, retention, preload or PET-CF process validation.

Print package: ignored `build/print/v5/vibekbd-v5-print-parts-stl.zip`.
**Four parts only:** integrated bottom, top, switch plate and power button,
each STEP/STL. No separate rear insert and no test coupon. Bottom floor down;
top broad exterior face down; plate flat; button exterior face down. Inspect
the slicer/supports for the newly integrated horizontal port openings.


#### V5 top-seat profile cleanup — 2026-11-29

I replaced the overlapping original and extended top gasket-seat profiles
with one rounded rectangular indentation at each of the four positions.
The old footprints are restored to the underside land before recutting;
removing only their coplanar divider left an unwanted combined outline.
Each top cut is 6.3 × 7.15 mm, R0.3, including the 3 mm inward clearance
extension. Each has one analytic planar floor at local Z22.86 (0.3 mm deep).
The lower seats, foam positions, 1.5 mm installed heights and plate are
unchanged. Four upper foam contacts remain 24 mm² each; nominal top-to-bottom,
plate, switchboard, foam, joint-pad and screw intersections are zero. Top
STEP/STL and the four-part ZIP are regenerated; physical fit remains to test.


#### V5 power-button print allowance — 2026-11-29

Both the actuator socket and sliding fit were tight in the print. The native
ButtonSocketSketch is enlarged from 1.6 to 1.8 mm square, centered at the
same X33.6/Z4.095 location. Socket depth remains 1.8 mm. Relative to the
nominal 1.5 mm actuator, this is 0.15 mm per side (previously 0.05 mm).
Actual grip remains a physical test; no positive retainer was added.

The bottom-case slider slot is now 6.5 × 4.5 mm, R1.15; outer track is
13 × 7 mm, R1.5, with its floor moved Y8.0 →7.9 mm. The 0.15 mm mouth
lead bevel is recut. This yields 0.4 mm minimum nominal button/case gap at
five sampled positions across the full 2 mm travel, without overlap.
The slot and track centers, button face/stem and USB opening are unchanged.
Native button features and the finished bottom remain valid single solids;
bottom/controller intersection is zero. Updated bottom/button STEP/STL
re-import as valid solids and closed meshes. V5 remains the current printed
iteration; no further version was created. Other fits retain their existing
allowances: insert press fits, foam seats and shell joints are not governed
by a blanket printer-resolution offset.


Version consolidation, 2026-11-29: I requested replacing the broken original
V5 with the corrected print design. Current
CAD is `case/v5/case-v5.FCStd`; current four-part package is
`build/print/v5/vibekbd-v5-print-parts-stl.zip`. Earlier V5 dimensions
above are historical where superseded by the fit corrections.


#### V5 MX clip-rim thickness correction — 2026-11-29

Cherry's manufacturer catalogue, Keymodule MX / Keyswitch assembly,
specifies a 1.5 ±0.1 mm plate and 14 ±0.05 mm square cutout, R0.3 maximum.
Primary document (manufacturer-authored, distributor mirror):
https://datasheet.octopart.com/6141234-Cherry-datasheet-27869671.pdf#page=70
The blanket1.7 mm thickness added after the first loose print exceeds that
Cherry mounting range. V5 now uses1.6 mm clip rims, at the upper end of the
range, with the existing1.7 mm web and gasket tabs retained. Each14 mm hole
has a1 mm wide underside rim relieved0.1 mm via a16 mm square cutter.
The top seating plane, hole sizes, key pitch, foam-contact tabs and board
positions remain unchanged. The gasket stack therefore stays unchanged.

The embedded mechanical-switch reference is Gateron G Pro3.0 Brown, not
Cherry. Its modeled flange/clip levels are localZ21.36/19.66, a1.7 mm gap;
its seated PCB top isZ16.51,4.85 below the flange. This is a comparison of
reference geometry, not proof of the purchased switch dimensions. Brown
alone identifies switch feel, not a unique manufacturer's model. The exact
purchased switch SKU and actual printed hole/rim measurements remain to verify.
The plate is not intended to fill the full space to the PCB; switch clips
retain it at the flange. A loose14 mm printed opening is a separate fit issue.

FitSwitchPlate remains one valid solid;24 hole walls now measure1.6 mm.
Plate/case overlaps are zero. Gasket-contact faces are untouched. Plate
exports now put the switch seating face down (180° X), to build the clip
rims from that face. Use a layer scheme resolving the0.1 mm relief (e.g.
0.1 mm layers for this part), inspect the slicer and measure the printed rims;
1.6 mm is the maximum of this drawing's range, not an allowance for overshoot.
STL is checked closed; STEP outside the print ZIP re-imports as one solid.


Cherry reference CAD search,2026-11-29: the public MX2A Brown download page
https://www.cherry.de/en-gb/product/mx2a-brown/downloads currently lists
language variants of datasheets. No downloadable manufacturer-authenticated
STEP/STL was located. Third-party CAD is not labeled as official. The embedded
Gateron reference is retained; Cherry's manufacturer mounting drawing is used
for interface dimensions. No replacement model or PCB change was made.


## Studio and stable Bluetooth names — 2026-12-04

The user confirmed that the flashed prototype now produces keypresses. Firmware adds ZMK Studio RPC over USB, a six-key physical layout and Fn+S to restore USB preference and unlock Studio; Fn+Q/W/E select profiles 0/1/2 and Fn+A clears only the selected bond. Studio locking stays enabled. Studio's saved keymap supersedes compiled bindings until Restore Stock Settings is used.

Bluetooth names use `vibekbd XXXXXXXX`, with the suffix derived at boot from the low 32 bits of the controller's factory DEVICEID via Zephyr HWINFO. A settings commit hook runs after Bluetooth restores its settings, replacing any persisted generic name. This allows one cached firmware image for all keyboards and keeps names stable across reflashes; the short suffix is not mathematically collision-free. USB descriptors and electrical interfaces remain unchanged. See [firmware instructions](../firmware/README.md#zmk-studio-and-bluetooth-identity) for re-pairing both sides and Studio access. The updated build passed (228,888 bytes flash, 63,726 bytes RAM), and its 458,240-byte nRF52840 UF2 passed the flash helper validation. The three flash helper tests pass. The UF2 was flashed to the connected XIAO; it rebooted as a USB keyboard with two serial ports. A read-only Studio core.get_device_info request on `/dev/cu.usbmodem2104` succeeded and returned factory ID `69DAD6DF14BE065D` (expected Bluetooth name `vibekbd 14BE065D`). Browser editing/unlock and the advertised Bluetooth name remain user validation items. A second build reported `ninja: no work to do`.


## Battery path review and percentage reporting — 2026-12-04

Read-only review of the saved controller schematic netlist and PCB pads confirms J2.1 → BAT_POS → SW1.2, SW1.1 → BAT_SWITCHED → U1.28, and J2.2 → GND → U1.13/27/29. SW1.3 is intentionally unconnected. Configured PCB DRC, unconnected-item and schematic parity checks report **0/0/0**. KiCad was not running, so this review used the saved sources, without editing the board. The actual pack connector polarity, two module-underside battery wires and solder continuity still require physical confirmation. Both battery operation and charging require SW1 ON; USB operation does not.

Firmware enables battery reporting through the existing XIAO sensor (P0.31/AIN7 with P0.14 active-low open-drain enable) and Bluetooth Battery Service. It uses the pinned board's upstream 1 MΩ/510 kΩ divider model. The official Plus PDF currently lists 499 kΩ for the lower leg; the exact physical module revision and voltage calibration remain unverified. Reported percentage is a voltage estimate; charging can affect it. No PCB/interface or charger configuration changed. Deep sleep remains disabled. See [firmware instructions](../firmware/README.md#battery-power-and-percentage).

Battery-reporting build passed: **232,492 bytes flash, 65,390 bytes RAM**. The **465,408-byte UF2** passed application/family validation; resolved configuration enables the battery divider, ADC, Battery Service and a 60-second report interval. The update was flashed to the connected XIAO. It rebooted as a USB HID keyboard and its Studio core.get_device_info handshake passed; actual percentage, physical keypresses after this flash and battery-only operation remain unverified. Battery-only testing was deferred at the user’s request.


Bluetooth name verification after the battery-reporting flash: macOS Settings visibly lists nearby `vibekbd v1`. A read-only CoreBluetooth scan simultaneously reported advertised local name `vibekbd 14BE065D` and cached peripheral name `vibekbd v1`. This confirms the runtime firmware name is correct and the Mac retains a stale display name even in the nearby/unpaired list. No pairing or Mac Bluetooth settings were changed. USB keyboard enumeration and the Studio device-info handshake passed after this flash; battery-only testing remains deferred.


### V5 deeper gasket slots and printable ledges — 2026-12-06

The physical print showed that shallow0.3/0.5 mm seats did not locate the
floating plate reliably. I requested broader ledges extending inward and
slots that stop the tabs twisting out, plus support below any printed ledge.
This edits the existing V5; no further enclosure version is created.

Four plate tabs are widened from6 to10 mm, with their7.75 mm projection/root
length and1.7 mm thickness retained. Switch-hole rims stay1.6 mm and the
six14 mm holes, plate seating plane, switches, PCBs and keycaps are unchanged.
Eight primary foam pieces become **8 ×6 ×2 mm**, replacing6 ×4 mm; four
secondary5 ×2.5 ×2 mm case-joint pieces remain unchanged. The primary pads
have twice the contact area,48 mm² each. Each extends2 mm farther inward;
the supporting ledges extend to4 mm inward of the former pad-start datum.
Wider foam can change stiffness; the actual feel remains a print/assembly test.

Opposing foam floors stay localZ18.16 andZ22.86, preserving1.5 mm nominal
installed foam above/below the1.7 mm tab (25% geometric compression from2 mm).
Deeper seats are made by extending the locating walls toward the plate,
not by lowering the floors and loosening the foam. **Bottom recess depth is
3 mm**, lip topZ21.16; **top recess depth is1.2 mm**, lip bottomZ21.66.
The lips remain0.5 mm apart. Lower walls overlap the assembled tab height
by1.5 mm, and still overlap it by1 mm when resting on uncompressed2 mm foam
before the top is fitted. The upper seat retains the foam and closes over
the plate. These replace the previous symmetric2.1 mm trial lips shown in
an intermediate review screenshot, not a released/packaged alternative.

Slot width10.6 mm leaves0.3 mm per side around10 mm tabs. Slot outer extent
is4.55 mm from the original frame datum; cutter opens inward to-6 mm. A
0.3 mm offset of the complete plate outline, through localZ19.36..21.66,
relieves the widened tab roots. Actual pad floors remain supported across
all48 mm². The lower guides limit lateral/yaw movement without clamping the
plate hard against plastic. Nominal CAD motion has no case intersection at
±0.3 mm vertical translation;0.25° yaw clears,0.5° yaw begins contacting the
guides. These are geometry checks, not a force/travel or wear certification.

Bottom ledge stock is13.6 mm wide, localv=-4..4.3, Z16.56..21.16. Sloped
wall-connected gussets run from(v=-4,Z16.56) toward(v=1.5,Z9.56), replacing
hanging flat undersides. Top stock is13.6 wide, v=-4..5.5, Z21.66..24.06;
small backing ramps connect its inward tip to the existing upper material
at(v=-2.5,Z26.06). Ends follow the rounded stock footprint. Bottom ramp
angle is about38.2° from the local build vertical (at most42.2° with the4°
deck tilt); the inverted top ramps are about36.9°. This targets support-free
ledge geometry; port bridges and the complete slicer toolpath still need review.

Three changed bodies are valid single solids. Checked case/plate/controller/
switchboard/primary foam/joint-pad/screw intersections are zero. Upper ramps
clear the modeled switches and keycaps. Heat-set envelope overlap is unchanged
from the baseline and represents the existing3.6 OD/3.2 bore interference fit;
no insert holes or hardware positions were changed. Four STEP solids and
closed STL meshes are checked before refreshing the **four-STL-only ZIP**.
The revised bottom, top and plate must be used together. Existing power button,
seven M2×4 screws, seven CNC Kitchen M2×3 inserts and feet remain unchanged.

Only `case/v5/case-v5.FCStd` stays open. Temporary review/section documents
were closed without becoming project files. Final body tips are
CapturedGasketBottom, CapturedGasketTop and CapturedGasketPlate, linked to the
previous finishes as hidden construction history. RebuildData records the
stored finishing geometry; spreadsheet rows38/39/47/49–53 record revised values.
Screenshots are local ignored files under build/print/comparison/v5-gasket-capture-*.png.


### V5 solid shell contact and wider tabs —2026-12-06 (superseded by continuous rim below)

I chose to let the printed top and bottom meet directly and keep only the
plate gaskets. This supersedes the earlier secondary case-joint isolation
for V5; V4's historical CNC concept is unchanged. The plate still floats
vertically on foam, while locating walls constrain sideways movement/twist.

The four former joint-pad pockets and four nylon-spacer pockets are filled
up to localZ19.06, forming solid corner contact lands. The four shell screw
passages are recut on their existing vertical axes at diameter2.4 mm. The
old isolated rim datum atZ18.66 remains relieved between contact lands;
this is controlled contact at the lands, not a fully contacting perimeter.
Beside each primary slot the lower locating walls now reachZ21.66 and
meet the upper walls at the same plane. No gap remains between those walls.
The enclosed pocket accommodates foam + plate + foam without hard-clamping
the plate. Sloped support ribs remain and are widened with the ledges.

Plate tabs12 mm wide (was10), slots12.6 (was10.6), keeping0.3 clearance
per side. Supporting stock15.6 wide (was13.6). Tab thickness1.7 and the
six switch-hole clip rims1.6 mm are unchanged; switch holes14 mm unchanged.
Primary pad size stays8×6×2 mm, eight pieces total,1.5 mm nominal installed
height each. Floors stayZ18.16/22.86; total stack space4.7 mm. Lower slot
is now3.5 mm deep and upper1.2 mm. Plate/PCB/switch/keycap/port and hardware
poses are unchanged. Only the two shells and plate geometry are revised.

CURRENT V5 ENCLOSURE CONSUMABLES (supersedes earlier V5 joint-pad/spacer rows):

| Item | Per keyboard |
| --- | ---: |
| Primary PORON pads, cut8×6×2 mm from the existing MaxGaming sheet | 8 |
| Separate case-joint foam pads | 0 |
| Nylon case-joint spacer washers | 0 |
| M2×4 button-head screws | 7: controller3 + shells4 |
| CNC Kitchen M2×3 heat-set inserts | 7: controller3 + top4 |
| Existing rubber feet | 4 |

CaseJointParts and its four foam/four nylon references are removed. Original
construction finishes remain hidden history, linked by SourceFinish. Active
body tips are SolidJointBottom, SolidJointTop, WideTabPlate and ButtonFaceFillet.
The case still uses four printed parts and the STL-only ZIP.

CAD validation: all three revised bodies valid single solids. No volumetric
intersections between halves, plate, primary pads, boards, screws or modeled
switches/keycaps. Each of four former joint-pad positions has12.5 mm² of
verified common landing footprint on each half; sampled side lands at all
four primary slots meet atZ21.66. Nominal plate translation±0.3 mm remains
clear;±0.5° yaw contacts the locating walls,0.25° clears. Actual printed fit,
firmness and wear remain physical checks. Four STEP solids and closed STL
meshes checked; ZIP contains only four STLs. Temporary section docs closed.


### V5 continuous flat mating rim —2026-12-06 (construction simplified below)

I rejected the added pocket-filling pads and isolated contact points. The
current V5 deletes JointWasherSeats and all four JointFoam*Seat operations
and their five sketches. FootSeats is rebased to ShellRecessEdgeBreak and
native downstream history recomputes without those cuts. The stored print
source is regenerated from the native before/after geometry using the existing
upright-deck transform, preserving ports, floor, controller and foot features.
Earlier SolidJoint/CapturedGasket shell finish features are removed from the
active construction chain; no separate per-pocket fill features remain.

Each shell now uses an editable Continuous mating rim outline and native
PartDesign Pad. The common rim is formed from the existing rounded shoulder
outline (R4.5) and bottom-cavity outline (R8). Both mating faces lie at local
**Z20.51**, through the centre of the1.7 mm plate tab. Four native sketch
Pockets recess the12.6 mm slots to Z18.16 below and Z22.86 above: **2.35 mm
depth per half**. Each shell has one continuous planar mating face, with about
**919.16 mm² shared contact** around the opening, rather than discrete pads.
The cosmetic overlapping outside skirt remains, with clearance; it is not
the compression stop. Slot ledges and sloped ribs remain, at the same mating
height. Root-clearance sketches preserve the floating plate's0.3 mm allowance.

Plate tabs12 mm, slot width12.6 mm, eight8×6×2 mm primary PORON pads at1.5 mm
installed each,1.6 mm clip rims and the plate/PCB/switch/keycap/port poses are
unchanged. No secondary joint foam or nylon spacers. The1.7+1.5+1.5 mm stack
still occupies4.7 mm. The split is symmetric around the tab centre.

To retain M2×4 screws after raising the mating plane from19.06 to20.51,
four bottom head seats and four top insert interfaces move **1.45354 mm up
in world Z** (1.45/cos4°). Their axes stay fixed. Native head-seat/clearance
sketches cut4.2 mm wells and2.4 mm screw passages. Native top pockets provide
3.8 mm entry counterbores to a flat mouth0.15 mm above the local joint
centre and3.2 mm installation bores4 mm deep. Four screw and four top-insert
references move together, preserving nominal1.85 mm M2×4 engagement. The
three controller inserts/screws remain unchanged. The pocket count/hardware
BOM remains seven screws/inserts total, four feet, eight primary pads.

Validation: both native shell tips are valid single solids, all recomputed
features report up-to-date/no invalid state. No volume overlaps between the
halves, plate, primary pads, PCBs, keys/switches or screws. Every pad retains
48 mm² floor contact; nominal plate±0.3 mm vertical motion clears. Heat-set
OD/bore interference is intentional. All four STEP and STL exports recheck
as valid solids/closed meshes before replacing the four-STL ZIP. Physical
print tolerances, foam feel, assembly and driver access still need testing.

Active native tips: Flat_Shell_Clearances (bottom), Flat_Front_Insert_Bores
(top), WideTabPlate, ButtonFaceFillet. Body history exposes BottomJointProfile/
BottomJointRim and TopJointProfile/TopJointRim plus named slot and hardware
sketch/Pocket features. Final geometry and checks are local metadata; temporary
review docs are closed. Screenshots: v5-continuous-flat-rims.png and
v5-continuous-flat-joint-section.png under ignored build/print/comparison/.


### V5 original extrusion and short print history —2026-12-06 (superseded by native rebuild below)

I requested changing the original extrusion correctly instead of stacking
height corrections after InsetRearEdgeBreak. CaseDimensions.RimHeight is
now20.51 mm. BottomBlank extrudes **26.01 mm** fromZ-5.5 to20.51; its original
BottomCavity cuts **23.51 mm** back toZ-3. TopBlank is **7.35 mm** from the
same20.51 plane to27.86, and TopCavity is **2.05 mm** deep. TopCavitySketch
now shares the bottom cavity's Left/Bottom/Width/Height/CornerRadius parameters.
The original blanks/cavities therefore define matching continuous joint rims;
there is no separate added rim-height Pad. Cosmetic skirt/shoulder geometry
follows the same revised RimHeight expressions. Obsolete original lower/upper
gasket cuts, their sketches, the old seam break and CNC top pilot operations
are deleted; only the current printed slot/insert operations remain.

**After InsetLedgeEdgeBreak, the bottom has six finishing operations:**
Upright printed base; Gasket ledges; Support slopes; Plate slots; Rear screw
seats; Front screw seats. Four named sketches drive ledges,
slots and the two hardware cuts. Superseded Angled/ShortScrew/PrintedMount/
PrintStructural/Fit/Flat-rim intermediate finishes are removed, rather than
hidden. The top likewise has an upright base, ledges/slopes, one slot cut
and four insert entry/bore cuts. In total42 obsolete downstream objects from
the previous construction were removed, plus obsolete native cut operations.
The slot and plate-root clearance use one combined outline and one depth
per half, not two overlapping pocket operations.

The upright printed-base conversion remains stored geometry linked to its
native checkpoint; regenerate that single conversion after future template
shape changes. The rim height is corrected in the original native pads now,
but the conversion is not claimed to be an automatically rebuilding proxy.
Top conversion is the native shell transformed to the4° upright-body deck;
bottom conversion preserves the existing print supports/controller/I/O details
while incorporating the native template's revised geometry. Metadata records
the transform and regeneration requirement. This retains the existing project
workflow without pretending the stored finishing stage is fully parametric.

Checked result: two valid shell solids, no invalid feature states. About
**923.70 mm² continuous rim contact** atZ20.51. No volumetric body/board/
plate/primary-foam/key/switch/screw interference. Each pad keeps48 mm² support.
Tabs12, slots12.6, eight8×6×2 primary pads at1.5 installed,1.7 tab/1.6 clip-rim
plate and seven M2×4/seven M2×3 insert hardware selection unchanged. No joint
pads/spacers. Re-exported shells now tessellate as closed meshes; every STEP
reimports as one valid solid. The STL-only package is rebuilt after all four
checks pass. Physical fit, foam feel and assembly remain to test.

Active tips: FrontHeadSeats (bottom), FrontInsertSeats (top),
FinalClipThickness (plate), ButtonFaceFillet. Earlier intermediate construction
descriptions are historical.


### V5 full history cleanup —2026-12-06 (superseded by native rebuild below)

The original controller-hole sketch now cuts the final 3.2 mm insert bore.
The obsolete separate rear-panel window, its mounting holes, their edge breaks
and the old CNC head wells are removed from the native bottom history. PrintedBase
starts without shell head wells; RearHeadSeats and FrontHeadSeats cut them once.
The final ScrewPassages operation was a geometric no-op and is deleted.
The unused RearInsertPart construction tree is removed; the rear wall remains
integrated into the printed bottom case.

The switch plate is rebuilt with native sketches and three operations: a 1.7 mm
Pad of the final 12 mm-tab outline, six 14 mm switch openings, and 0.1 mm underside
clip relief leaving 1.6 mm clip rims. Opening size and 19.05 mm pitch drive sketch
constraints. The earlier thickness and successive tab-width revisions are deleted.
The button tip fillet buried inside its cap is removed; the cap edge fillet stays.
Intentional shell cavities, exterior setbacks and edge breaks remain.

All four final solids compare unchanged against the live pre-cleanup design:
zero added/removed volume, valid single solids and no invalid feature states.
The source is saved and all four STL meshes are closed. Stored upright conversion
stages still require regeneration after template edits, as documented above.
This cleanup changes construction history, not the physical fit or selected BOM.


### V5 native shell rebuild —2026-12-06 (CURRENT)

I requested replacing the stored Upright printed base itself, rather than only
cleaning the features around it. Both shells now contain native FreeCAD sketches,
lofts, pads, pockets, fillets and chamfers. PrintedBase, PrintedTopBase and both
stored support-slope features are deleted, together with their obsolete template
history. There are no shape-only PartDesign::Feature stages or Python proxies in
either shell and no external script is needed to regenerate them.

The bottom starts with its actual flat floor and upright wall outlines. A ruled
loft includes the lower edge break and angled shoulder; a second loft forms the
recessed mating rim, then one cavity cut leaves the flat floor. Controller posts,
paired corner screw supports, root fillets, insert bores and entry bevels are
explicit native features. The integrated rear reinforcement and USB inner lip
are pads; the USB throat/cable/entrance and button slide/track are separate pockets
with their final clearances. Feet and shell screw bores are cut directly.
Four gasket-support pads terminate at inclined datum planes, making each ledge
and its underside slope in one operation. Plate slots and head seats follow.

The top uses an exterior loft with its bevel, cavity and key-opening loft cuts,
and the joint-covering skirt loft. Native upper ledges and one small backing pad
replace the stored slopes; three backing pads that added no material were removed.
Insert entries/bores remain explicit native cuts. Analytic lines and ellipse arcs
in the deck profiles preserve upright walls with the 4° deck. Body groups are
ordered by their actual feature dependency chains; sketches sit with their
operations. Profiles and support datum planes can be edited directly in FreeCAD.

Top, switch plate and button compare geometrically unchanged. Bottom differences
are confined to the outer USB/button edge breaks: regular native 0.15 mm chamfers
replace the old curved tool cuts (about 0.013 mm maximum measured section change;
0.053202 mm³ added and 0.003265 mm³ removed). Functional port dimensions, joint,
foam seats, hardware, component locations and exterior envelope are unchanged.
The old narrow gasket remnants are no longer carried inside a frozen base.

Both shells recompute as valid single solids with no invalid feature states.
Shell/shell, shell/plate, shell/eight primary foam pads and shell/both board model
intersection checks are zero. Saved source and regenerated exports are checked;
physical printing, foam grip and assembly checks still apply. The selected BOM
and four-STL-only ZIP format are unchanged. Earlier stored-conversion limitations
and regeneration instructions are superseded by this native construction.


### V5 single-seed gasket pattern —2026-12-07 (CURRENT)

I requested one ledge definition repeated with a MultiTransform, rather than
separate ledges or mirrored pairs. Each shell now has one gasket-ledge/seat seed
and one native MultiTransform containing two PolarPatterns: 90° with two instances
about the offset side-placement axis, then 180° with two instances about the case
centre axis. This produces the four inward-facing ledges on the rectangular case.
In deck coordinates the axes pass through (23.8125, -23.8125) and
(28.575, -19.05), parallel to the deck normal. The top seed includes its small
backing ramp; top plate-body clearance remains a single separate cut.

The independent ledge copies and four-seat sketches are removed. Source sketches,
underside/backing planes and the two pattern children remain editable native
construction, hidden in the normal view. All four final parts compare unchanged
against the live pre-edit snapshot. No fit dimensions, hardware or BOM changes.
Forced recompute and saved-document reload pass with valid single solids and no
invalid features. Earlier descriptions of four separate ledge pads are superseded.


### V5 top inner-lip cleanup —2026-12-07 (CURRENT)

The extra Ledge backing ramp is removed from the top seed and MultiTransform.
Its copies merged into the shell elsewhere, but the rear copy left a one-sided
protrusion at the key opening. TopGasketBacking1, its outline and datum plane are
deleted; the pattern now uses only TopLedgeSeed and TopSeatSeed. The existing
ledge roof, foam seats, plate clearance, skirt and insert bores remain unchanged.
The finished top loses exactly 1.769070 mm³ of backing material and gains none;
comparison against the backing solid finds no unintended removal. All eight foam
references are disjoint from the removed region. Native recompute and solid checks
pass. Updated exports replace the four-STL ZIP; physical fit remains to validate.
Earlier references to a separate top backing ramp are superseded.


### V5 top ledge inner-edge correction —2026-12-07 (CURRENT)

The larger one-sided lip came from the seed ledge outline itself, not only the
small backing ramp. I requested editing the existing history and keeping the
single-seed pattern. TopLedgeSeedOutline now starts at deck Y1.0 instead of0.5;
its opposite outer edge stays Y10.0, width15.6 and R1 corners unchanged. The
existing MultiTransform propagates this half-millimetre inward-reach reduction
around all four positions. No cleanup cut or additional feature is added.

All eight primary foam references move0.5 mm radially outward to stay aligned
and fully supported: local pad span changes from v=-2..4 to v=-2.5..3.5. Pads
remain8×6×2 nominal,1.5 installed each. Every pad retains48 mm² case contact,
with zero case/foam volume interference. Tab, slot, insert and screw dimensions
are unchanged. Bottom/plate/button geometry is unchanged; the top loses exactly
7.322902 mm³ with no additions. Native recompute and saved-document reload pass.
The previous backing-only removal did not address this larger lip; this section
records its source-profile correction. The updated four-STL package supersedes
its preceding export. Physical foam/assembly fit still requires validation.
