# Fabrication and assembly notes

CURRENT ACTIVE SWITCHBOARD - 2026-12-10
Only pcb/controller/ and pcb/switchboard/ are active. The switchboard is the
same-face (Type A) FFC revision, formerly developed in switchboard-v2/.
Original manufactured V1 is local-only in ignored pcb/archive/switchboard-v1/.
Current switchboard J1: 1 GND, 2 3V3, 3 ROW0, 4 ROW1, 5/6 unused,
7 SR_DATA, 8 SR_CLK, 9 SR_LATCH, 10 GND. Controller interface unchanged;
cable connects controller pin N to switchboard pin 11-N. Use this mapping
for current orders; older pin-to-pin notes below describe V1.
Current switchboard: 165 segments, 27 vias; 39 PTH / 18 NPTH drill hits.
Component placement/outline remain unchanged. No case files were changed.


Current printed case (2026-12-10): save `case/case.FCStd`, then run
`task case:export`. The checked four-STL package is
`build/case/vibekbd-print-parts-stl.zip`; the adjacent manifest identifies the
exact saved source and outputs. No STEP or reference models are included.
Earlier case/CNC paths below are historical; old designs are ignored local
archives. Physical print/assembly fit and the recorded foam-reference overhang
remain validation items. See [case instructions](../case/README.md).


PCB sources: pcb/controller/ and pcb/switchboard/. Shared footprints:
pcb/footprints/vibekbd.pretty/ (library vibekbd); models: pcb/models/.
Export command: task pcb:export. Generated output: build/jlcpcb/.
Case files were not moved or changed by the PCB directory reorganization.
Dated recovery/check paths below are historical; old snapshots were pruned
after I accepted the current state on 2026-11-16.

CURRENT BATTERY CONNECTION - ORDINARY WINDOW + WIRES - 2026-11-16
I removed the carrier castellations after their quoted surcharge increased the
PCB price from about US$5 to US$50. This SUPERSEDES all castellation-retention
and pending internal-half-hole acceptance notes below. Those are history.

BOTH PCB orders: CASTELLATED HOLES = NO; EDGE PLATING = NO.
Target single-side Economic assembly, subject to the ordinary quote review.
Budget finish to quote: lead-free HASL; JLC to check 0.5 mm FFC assembly.
ENIG is optional if the assembly review requires a flatter finish.
Current package: build/jlcpcb/.
Replace any previously uploaded controller ZIP. BOM/CPL placement counts
remain controller 3 top / switchboard 9 bottom; no extra factory parts.

Controller U1 wire lands, B.Cu/B.Mask only, 1.4 x 1.6 mm, no drill/paste:
  pad 28 BAT_SWITCHED (139.172512,81.000), bottom label B+;
  pad 29 GND (141.172512,81.000), bottom label GND.
Two original 0.8 mm castellated PTH drills removed; two ordinary 0.7/0.3 mm
vias connect the bottom lands to the existing power/ground routing.
Ordinary non-plated rounded cutout: X137.67..142.67, Y82.4..86.272823,
5 x 3.872823 mm, R0.5. Minimum solder-land copper to window is 0.6 mm.
No copper or drill intersects its edge. Actual module contact centers remain
(139.172512,83.272823) and (141.172512,83.272823), exposed in the window.

Hand-solder access clarification - 2026-11-27: underside U1 pad 27 is an
additional GND contact and may remain UNSOLDERED. Solder the accessible side
GND pad 13 properly; it provides the module-to-carrier ground connection.
Pad 27 needs no access hole or rework. Unused SWD/EN pads 24-26 also do not
need soldering for normal operation. This is an assembly clarification only;
the PCB geometry and net assignments are unchanged.

Assembly: tack module side pads, then join the two module underside battery
contacts to their corresponding bottom lands with short insulated wires.
28-30 AWG flexible hookup wire is a purchasing target; cut to fit and keep
bare ends short. B+ is SWITCHED positive, not raw BAT_POS. Keep wires out
of the antenna area and clear of liner/case pressure; inspect isolation,
polarity, continuity and module seating before power. Charging requires ON;
USB operation with battery switch OFF is unchanged. Prototype solder trial
and actual wire strain relief/vertical clearance remain unverified.

Controller outline 58 x 35 unchanged; 136 segments, 22 vias, battery .5 mm.
All other placements, U1 pads 1-27, model transforms, unrelated tracks,
antenna keepout, bottom GND settings and schematic pin/net mapping preserved.
Candidate validated before promotion. Old pre-change backups were pruned
after I accepted this state; one current-PCB snapshot remains in .cache/backups/.
Both boards configured DRC/unconnected/parity/ERC = 0. No new exclusions.
Controller export 22 PTH (all 0.3 mm vias), 5 NPTH, 2 closed profile contours.
Switchboard export unchanged: 31 PTH, 18 NPTH. Bottom 3D reviewed.
Current package includes 9 Gerbers + 2 drills per ZIP, factory-only BOM/CPL,
assembly SVG, hashes and order notes. No external upload/order performed.

HISTORICAL CASTELLATED BATTERY CONNECTION - SUPERSEDED 2026-11-16
Updated 2026-11-15. Full design and plans: ../docs/DESIGN.md

STATUS: Final controller placement routed; DRC/ERC/unconnected/parity zero.
NOT released for manufacture.
Latest controller placement summary is below; earlier routing/size records are historical.
JLCPCB acceptance of INTERNAL-window castellations is not confirmed.
The direct solder joints require a physical assembly trial before production.

Geometry (all coordinates in mm, board top view):
 U1 pad 28: BAT_SWITCHED, centre (139.172512, 83.272823).
 U1 pad 29: GND, centre (141.172512, 83.272823).
 Two 0.8 mm plated drills, 1.4 mm copper pads, 2.0 mm centre pitch.
 1.2 mm hole-edge spacing; 0.6 mm copper-pad gap.
 Each pad is marked Castellated in KiCad; top/bottom mask exposed, no paste.
 Window: x=137.67..142.67, y=83.272823..86.272823 (5 x 3 mm).
 The top edge of the window passes through both drill centres.
 The access window is included in U1's project-local footprint.
 Preserve U1 registration with the window and the separate antenna envelope;
 recheck both whenever moving the module.
 Board thickness remains as supplied in the existing project (nominal 1.6 mm).
 Confirm routed internal corner radius and milling/plating tolerances with fab.

Assembly:
 Align XIAO Plus using the side castellations and tack two opposite side pads.
 Check the battery-pad registration through the underside window under magnification.
 Apply flux; solder each module battery pad to its own exposed half-hole barrel
 from the motherboard underside. No jumper wires or pins are intended.
 Use a fine tip; confirm access and solder wetting on a prototype. Do not rely
 on a large free-standing solder blob across a mounting gap.
 Complete side castellations, then inspect and test polarity, isolation and
 continuity with the battery disconnected. Clean/inspect the two battery joints.
 Battery connector J2: pin 1 positive, pin 2 ground; check actual cable polarity.
 SW1 pin 2 BAT_POS; pin 1 BAT_SWITCHED; pin 3 unused.
 Battery charging requires switch ON; USB can still power the XIAO when OFF.

Power:
 Battery routing width 0.5 mm; fine-pitch J1 logic/ground escapes 0.2 mm.
 BAT_POS current route length: 47.05 mm (latest pass shortened 57.42 mm
 to 47.05 mm). BAT_SWITCHED: 27.35 mm. 3V3: 26.15 mm after FFC rerouting.
 B.Cu GND plane; J1 pins 1 and 10 both ground. Battery GND contact 29
 uses a solid zone connection because the milled edge prevents normal thermal
 spokes. This may need more heat when hand soldering; validate the joint.
 3V3 and signals: 0.2 mm; local battery/module GND stitches: 0.3 mm.
 Through vias: 0.7 mm diameter / 0.3 mm drill; ten total.
 Controller routing: 78 segments; signal layer changes now use vias. Controller outline: 43.80 x 29.50 mm along Edge.Cuts centerlines.
 Three 2.2 mm M2 mounting holes H1-H3; check screw-head and case clearance.

Antenna:
 Provisional no-track/no-via/no-pad/no-pour rule area on F.Cu and B.Cu:
 x=132.8..149.5, y=86.8..89.5. This covers the antenna end opposite USB.
 This is a conservative local copper exclusion, not a vendor-certified RF design.
 Final aluminium case, battery and upper-board clearances and BLE range remain
 to be validated. Do not place metal or a battery in this envelope by assumption.

Footprint storage:
 Modified pads, window and geometry are embedded in U1 in this PCB.
 No custom footprint library is required. The schematic points to the original
 Seeed footprint for identity. Do not update U1 from that library: doing so
 would replace the intentional board-only edits. The former custom library
 was superseded; its old backup snapshots were deleted after Git initialization.
 The older Sense STEP remains a visual placeholder, not proof of Plus RF fit.

Validation:
 KiCad 10.0.8 CLI DRC with zone refill and schematic parity:
 0 violations, 0 unrouted connections, 0 schematic parity issues.
 The project's original five disabled checks remain unchanged.

References:
 https://jlcpcb.com/help/article/what-is-castellated-holes
 https://wiki.seeedstudio.com/XIAO_BLE/
 https://files.seeedstudio.com/wiki/XIAO-BLE/XIAO_nRF52840_Plus_back_pinout.png

Public fabrication evidence (reviewed 2026-11-14):
 Exact XIAO underside-pad / internal-castellated-window discussion:
 https://www.reddit.com/r/PCB/comments/1ct5heg/castellated_interior_hole/
 Includes a firsthand successful OSH Park example, not a JLCPCB confirmation.
 Keyboard project author reports JLCPCB reviewed castellated-cutout files:
 https://github.com/mikeholscher/zmk-config-mikecinq#about-the-pcb
 Related evidence, not acceptance of our exact 1.6 mm internal window.
 JLCPCB minimums and special-process instructions:
 https://jlcpcb.com/help/article/what-is-castellated-holes
 Public evidence supports feasibility but exact JLC acceptance remains unconfirmed.

Power-decoupling decision:
 The XIAO module includes its regulator and local decoupling capacitors.
 No additional filter or regulator is currently required for the carrier-only PCB.
 The switch PCB must have 100 nF ceramic across VCC/GND at each 74HC595.
 A small 1-4.7 uF bulk capacitor at the switch-board cable input is optional,
 to be selected after the cable length and loads are known.

Additional JLCPCB DFM question:
 https://jlcpcb.com/blog/castellated-pcbs-introduction-and-design-requirements
 The expanded guide lists >=3 mm from a castellated hole to a board corner.
 Current hole centres are about 1.5 mm from the adjacent internal window corners.
 Clarify whether this outer-corner requirement also applies to internal windows;
 do not assume compliance from the drill/spacing minimums alone. If it applies,
 revise window width/corner geometry before ordering. Do not release for manufacture.

Battery and enclosure planning:
Selected enclosure outline: rounded rectangle following the 3 x 2 keys.
Build a 3D-printed fit prototype before the intended aluminum version.
Full-height MX Brown preferred; exact switch and 1u keycap profile pending.
 The selected concept puts a protected single-cell LiPo beside this controller
 PCB, with the separate six-key switch PCB above both. Suggested usable floor
 is about 58 x 35 mm inside walls, taper, corner radii and screw bosses. This
 is a packaging target, not confirmed CAD. Height and antenna placement remain
 to be validated. Example 100 mAh pack: 11.5 x 31 x 3.8 mm. Its supplied
 JST PH plug does not fit current JST SH J2; select a compatible lead/pack or
 deliberately revise J2 before purchase. Check polarity and permitted charging
 current against the actual Plus charger configuration.
 Runtime scenarios use 80 mAh usable capacity: 160 h at 0.5 mA, 80 h at 1 mA,
 40 h at 2 mA average. These are calculations, not measured battery life.

Current DRC scope:
 The configured report has zero violations, zero unconnected items and zero
 schematic parity issues. U1 library mismatch is intentionally excluded.
 Existing disabled checks: missing_courtyard, track_not_centered_on_via,
 tuning_profile_track_geometries, footprint_filters_mismatch,
 footprint_type_mismatch. Do not treat these settings as manufacture approval.

SWITCHBOARD - FINISHED ELECTRICAL / LOCAL DFM REVIEW, NOT RELEASED
Updated 2026-11-15. See ../docs/DESIGN.md for full results and sources.

Both PCB titles: vibekbd v1 (front silkscreen, 1.0 mm height / 0.15 mm stroke).
Board: 57.150 x 38.100 mm, 1 mm corner radii, nominal 1.6 mm FR-4, 2 layers.
Local JLCPCB capability review is for 1 oz copper only. Green mask and ENIG
are proposed prototype options, not an approved order. 2 oz copper needs a
new annular-ring review. No internal windows, slots or castellations here.

MX hot-swap sockets: Kailh CPG151101S11, mounted on the bottom; mechanical
switches insert from the top. Six centers at 19.05 mm pitch, 3 x 2 layout.
Preserve the project-local vibekbd footprint assignments. Twelve
3.00 mm socket PTH holes have 3.40 mm copper pads (0.20 mm annular rings).
Original library 3.30 mm pads had 0.15 mm rings, below JLC's two-layer limit.
Hole sizes/positions and socket numbering did not change. Other drills:
19 x 0.30 mm plated vias; 12 x 1.75 and 6 x 3.9878 mm NPTH. Total: 49 hits.
Via copper diameter is 0.70 mm. Closest drill edges are 0.464806 mm apart.

U1, C1, diodes and J1 are on the bottom, clear of socket bodies/courtyards.
J1 is the 10-pin 0.5 mm FFC connector at (125.49,87.85), B.Cu, 180 deg.
Cable entry faces the lower edge. The former 6.535 mm right strip is removed.
Mating-cable/latch access and final controller alignment need CAD validation.
D5 is at (135.49,85.275), B.Cu; its silkscreen/courtyard are clear.
No hard mounting holes were added to the planned floating switch assembly.

Routing: 164 segments and 19 vias. Signals/power traces 0.20 mm except two
local 3V3-to-C1 segments at 0.30 mm. Filled bottom GND plane: clearance and
minimum thickness 0.20 mm, thermal gap 0.25 mm, spokes 0.30 mm; islands
removed. This upper plane is provisional until antenna registration to the
controller is validated. Do not treat it as permission to cover the antenna.

Final configured DRC (zone refill + schematic parity): 0 violations,
0 unconnected items, 0 parity issues. ERC: 0 violations. No new exclusions
or disabled checks. Tightened switchboard limits: 0.20 mm annular width,
0.45 mm hole spacing, 0.15 mm silk clearance/stroke, 1.0 mm text height.
C1's prior library mismatch was 1 nm drawing rounding and is resolved.

Models: local socket STEP in pcb/models/, original transforms preserved.
The FFC uses a project-generated closed-envelope placeholder model.
Other components use installed KiCad 10 models. Top/bottom 3D reviewed,
but full plate/case/battery/controller/antenna fit is not verified.

Prior local exports were removed during repository cleanup. Regenerate
from the current PCB before final manufacturing review. The previous export
contained seven RS-274X Gerbers with Protel extensions, metric 4.6 absolute origin;
separate metric decimal Excellon PTH/NPTH files. Profile/drill counts were
reviewed. Full independent Gerber-viewer/CAM and JLCPCB acceptance pending.
No files uploaded, no order placed. This is NOT a manufacturing release.
Controller internal-window castellation acceptance remains unconfirmed.

JLCPCB FILE PACKAGE PREPARED - 2026-11-16
Local: fabrication-review/jlcpcb-20261116T154130Z/ (ignored generated files).
Regenerate: task pcb:export. Source: scripts/export_jlc.py; order instructions:
docs/ORDERING.md. Each board has 9 Gerbers + separate PTH/NPTH drills
in its fabrication ZIP, plus factory-only BOM/CPL and assembly SVG outside it.
Factory stencil omits manual XIAO/socket pads in temporary export copies only.
Sources unchanged. Both boards DRC/ERC/parity/unconnected = 0; ZIP/file sets,
factory population/placement sides/bounds, paste counts and closed outline
endpoint graphs checked. Controller has 22 PTH / 5 NPTH; switchboard 31 / 18.
Castellated drill centers match the window edge within drill output rounding.
All Gerbers/drills/CPL share a board-bottom-left origin; X right, Y up.
No JLC-specific rotation/centroid corrections guessed. Check actual JLC library
alignment/polarity and FFC signal-row-origin pickup offset in placement preview.
Internal-window acceptance, Standard panel/rails and independent CAM review
remain pending. Single-board package only; no uploads, orders or release.

CURRENT PROCUREMENT RECHECK - 2026-11-16
Live JLC product pages checked. Available order quantities, not reserved:
FFC C5343257: 567; slide switch C221660: 2,271;
Molex 532610271 C177225: 16,476 (replaces historical JST C160402);
74HC595D,118 C5947: 312,393; 1N4148W C81598: 2,761,727;
0805 100 nF C49678: 20,080,458. All support Economic/Standard SMT.
Kailh C2803348 and C5156480: zero stock, Standard Only.
Plan remains 12 factory placements per keyboard (controller 3, switchboard 9),
with one XIAO Plus and six sockets hand soldered. No assembly quote obtained.
FFC estimated length: 40 mm, updated by me on 2026-11-16. I checked cable
fit/contact orientation in another chat; carry that orientation
into the purchase SKU. Switch/keycap purchase SKUs pending.
Battery plugs into implemented Molex J2; verify actual pack polarity first.
I will return with JLC's internal-window decision; keep acceptance pending.
No design fallback implemented, no files uploaded and no order placed.
Both saved PCBs rechecked with zone refill: configured DRC 0, unconnected 0,
schematic parity 0. Both schematic ERC checks: 0 violations. Settings unchanged.
See current electronics and v4 mechanical purchasing BOM in ../docs/DESIGN.md.

HISTORICAL ASSEMBLY AVAILABILITY AUDIT - 2026-11-14
See ../build/checks/legacy/2026-11-14-jlcpcb-assembly-availability.json.
Factory-selected stocked SMT parts: XUNPU FFC C5343257 (two), C&K slide
switch C221660, JST battery header C160402, Nexperia register C5947,
six SOD-123 diodes C81598, and 0805 100 nF C49678. Inventory not reserved.
FFC conversion IMPLEMENTED on both schematics/PCBs on 2026-11-15.
Both use the project-local manufacturer land pattern; numbered nets unchanged.
Controller J1: (158,91.55), F.Cu, 0 deg; switch J1: (125.49,87.85), B.Cu,
180 deg. Both cable mouths face +Y, nominally 1.168 mm inside board edges.
MP pad-to-edge copper clearance: 1.565 mm. The footprint pin-1 convention is
documented in pcb/footprints/vibekbd.pretty/README.txt. Verify cable pin N to pin N
continuity before applying power. Exact cable length/contact side pending.
Switchboard FFC ground pads 1/10 connect solidly to the GND fill to avoid
starved thermals; both boards have one connected bottom GND outline.
Hand solder: XIAO and six genuine Kailh sockets; C2803348 and genuine
-16 alternative C5156480 both show zero stock and Standard Only assembly.

Economic PCBA does not support castellated holes. Current controller needs
Standard PCBA plus internal-window fabrication acceptance. Its small size
also needs Standard-assembly panel/rails review (70 x 70 mm published min).

Accepted fallback, NOT YET IMPLEMENTED: ordinary non-plated access cutout
and two nearby BAT_SWITCHED/GND solder lands, with short insulated wires
to the XIAO underside battery pads. Do not use BAT_POS for that positive
wire, because it would bypass the switch. Revalidate access/strain relief,
charging/current paths, DRC, parity and fabrication outputs after changing.

Mechanical switches/keycaps/cable/battery/case/plate/gaskets/fasteners and
actuator are personal final assembly. Battery/lead/cable selections pending.
No order, reservation, external upload or support message was sent.

MY DECISION - 2026-11-14
Keep the controller castellations pending JLCPCB confirmation. The wire-pad
fallback remains conditional; do not implement it without a new decision.
Personal soldering purchases: one XIAO nRF52840 Plus non-Sense and six
genuine Kailh MX hot-swap sockets (a pack of ten provides spares).
Do not mark PCB order-ready until cable/assembly validation, final output
review and internal-window acceptance are resolved. Battery/FFC buying specs pending.

CAD HANDOFF - 2026-11-14
See ../docs/DESIGN.md, CAD handoff section, for measured nominal outlines,
mounting-hole centers, switch grid, local datums, window/antenna coordinates
and STEP-to-FreeCAD instructions. Controller: 43.80 x 29.50 x 1.60 mm.
Switchboard: 57.150 x 38.100 x 1.60 mm, R1.0 corners. Outline strokes are
not part of mechanical size. No PCB geometry was changed for this handoff.
Cable orientation/service access, stack alignment/heights and actual Plus fit remain open.

FFC ASSEMBLY / CASE SERVICE SPACE - 2026-11-15
Manufacturer: XUNPU FPC-0.5FX-10PWBH10, LCSC/JLC C5343257.
10 contacts, 0.5 mm pitch, bottom contact, nominal 0.3 mm cable thickness.
Signal lands 0.30 x 0.65 mm; MP lands 0.30 x 1.15 mm, x=+/-3.135,
y=2.810 from signal-row center. Closed body nominal 6.77 x 3.347 x 1 mm.
The STEP is a simple closed-body reference, not a supplier/open-latch model.
Reserve access for latch opening, straight cable insertion and floating travel.
A loose loop can accommodate vertical offset; do not tension or sharply crease
FFC, pinch it against case bosses, or run it across an unprotected sharp edge.
Plugging the cable before lowering the plate is a possible assembly sequence,
not proof of clearance in the final case. Cable type/length remains pending.
Both PCBs pass configured DRC/parity/unconnected checks and ERC with zero
issues on 2026-11-15; original exclusions and rule severities were retained.
New Gerbers/drills/BOM/CPL and assembly-preview review are required before
any manufacturing release. No external files were uploaded or ordered.

BATTERY SELECTION / LIVE CONTROLLER DRAFT - 2026-11-15
Selected for BOM/CAD: one protected EEMB LP401730, 3.7 V nominal, 150 mAh.
Amazon.se B08HH2VLZ7 is a four-pack; one battery per keyboard.
https://www.amazon.se/dp/B08HH2VLZ7/
Use 32 x 17.5 x 4.3 mm body envelope, excluding loose leads and plug.
Initial CAD reservation: 20 x 35 x 6.5 mm plus separate wire/connector access.
Supplier specifies max charge 150 mA and 4.200 +/- 0.020 V; see DESIGN.md
for primary sources and the Plus 50/100 mA modes. Actual charging test pending.
Supplied Molex 51021-02 1.25 mm does not fit J2 JST SH 1.00 mm.
Matching SH pigtail/adaptation required; exact lead procurement pending.
Verify pin 1 BAT_POS / pin 2 GND by meter; preserve pack protection.
Do not solder directly to cell tabs or clamp/compress the pouch.
I unrouted the controller: live IPC shows zero tracks/vias and a
44.8 x 29.5 mm outline; J1 moved left. SW1 and H2 still occupy upper-right.
Prior clean DRC/routing/model measurements above are historical and do not
validate this live draft. Proposed 30-32 mm-wide controller plus 2 mm gap
and 20 mm-wide bay needs component/hole relocation and full validation.
No controller geometry was edited or saved during this battery assessment.
No battery bought, no fabrication release. Case/antenna/charging fit pending.

SUPERSEDING BATTERY SUPPORT / CONNECTOR DECISION - 2026-11-15
Plan a component-free battery support area on the bottom controller PCB.
Attach the protected pack with appropriate removable battery-safe adhesive;
size case bottom from the complete PCB/battery assembly. No PCB edits yet.
Supersedes the narrow controller plus case-supported side battery proposal.
Plan J2 replacement: 2-pin 1.25 mm Molex PicoBlade, matching battery's 51021
plug. Proposed SMT right-angle header 532610271; factory sourcing pending.
This supersedes the SH pigtail/adaptation plan. Check actual polarity before
pin assignment. J1 FFC interface is unchanged. Preserve antenna clearance.

BATTERY MECHANICAL REFERENCE - 2026-11-15
BT_REF1 is a padless, board-only battery-envelope footprint, excluded from
factory BOM/placement files. Actual manual-install battery stays in purchase BOM.
Local STEP body: 17.5 x 32 x 4.3 mm, no plug/leads/adhesive; not supplier CAD.
Parked outside PCB at (181,83.5), not a final assembly position. Body F.Fab;
20 x 35 planning reservation on Dwgs.User; no battery silkscreen/copper.
Existing placements/outline preserved. Saved draft: 0 configured violations,
15 unconnected items, 0 schematic parity issues; controller remains unrouted.

EXACT BATTERY DIMENSIONS CONFIRMED FROM SELECTED LISTING - 2026-11-15
Amazon.se B08HH2VLZ7 second gallery image: W=17.5, T=4.3, L=32.0 mm.
Plug explicitly labelled Molex51021-0200, 1.25 mm pitch, width 4.25 mm.
EEMB bare-cell drawing is 31 mm long; use 32 mm finished-pack length.
Existing BT_REF1 STEP/body footprint already matches; no PCB/model edits.
20 x 35 x 6.5 mm reservation is separate design clearance, not pack size.

APPLIED CONTROLLER BATTERY SUPPORT - 2026-11-15 (LATEST CONTROLLER GEOMETRY)
PCB 58 x 35 x 1.6 mm nominal, R1 corners; X123.6..181.6, Y67..102.
U1/USB and SW1 preserved exactly. Three 2.2 mm holes retained:
H1 (126.8,70.4), H2 (158.4,77.5), H3 (149,98.8). No holes under battery.
J1 (137.935,97.05), 0 deg front; original numbered FFC nets preserved.
J2 changed in PCB AND schematic to Molex 53261-0271, 1.25 mm PicoBlade,
(153.75,85.5), 90 deg front, mating toward battery/right. Local KiCad-derived
footprint retains all stock pad geometry with >=0.15 mm silkscreen strokes.
Pin 1 BAT_POS / pin 2 GND preserved; verify actual pack polarity before use.
Factory assembly availability of this replacement header remains pending.
Battery (171.6,84.5), 0 deg front: body X162.85..180.35,Y68.5..100.5.
Body margin 1.25 mm right, 1.5 mm top/bottom. Reference omits wire/plug and
adhesive. Copper rule area X161.6..181.6,Y67..102 excludes pads/vias/tracks
on both copper layers; masked GND pour allowed. Preserve a smooth support.
Antenna keepout and U1 window/castellations unchanged. Extended/refilled
bottom GND plane remains one connected outline; original fill rules retained.
0 configured DRC violations, 15 unconnected items, 0 parity issues; ERC 0.
Top/angled 3D reviewed; no full upper-PCB/case/harness/head clearance claim.
Controller STEP/STL refreshed including battery/Molex; FreeCAD case untouched.

FFC INSET / H3 REFINEMENT - 2026-11-15 (LATEST PLACEMENTS)
J1 now (152.6,94.55), 0 deg F.Cu, centered and 2.5 mm farther inward.
Closed mouth 3.668 mm inside lower edge; MP copper clearance 4.065 mm.
Cable entry stays parallel to switchboard J1, facing the same +Y edge.
H3 now (126.8,98.8), lower-left; H1 and H2 unchanged.
All other placements, board shape, numbered nets and pad dimensions unchanged.
Live snapshot/undo step; refill/save. DRC 0 violations, 15 unconnected,
0 schematic parity issues. No routing. STEP/STL refreshed for CAD reference.

ROUTED CONTROLLER - FINAL PLACEMENT - 2026-11-15 (CURRENT REVISION)
Final J1=(142.2,94.1), 0 deg front; J2=(155.2,88.575), 90 deg front.
All other final placements preserved, including H2 and the lower-left H3.
J1 closed mouth inset 4.118 mm; MP copper-to-edge clearance 4.515 mm.
135 track segments, 20 vias (0.7 copper / 0.3 drill). Battery nets 0.5 mm:
BAT_POS 18.92 mm; BAT_SWITCHED 29.31 mm. Logic/3V3 tracks 0.2 mm.
GND local stitches/bridge 0.3 mm, fine-pitch FFC escapes 0.2 mm.
Bottom GND: two fill regions joined electrically by routed GND/via bridge,
including U1 battery GND pad 29. Original zone settings/antenna keepout retained.
Configured DRC 0; unconnected 0; parity 0; ERC 0. No new rule exclusions.
Source/check details: build/checks/legacy/2026-11-15-controller-battery-routed-*.
Top/bottom reviewed. Controller STEP/STL refreshed at final placement.
Internal-window acceptance, replacement-Molex assembly availability, exact
battery/cable/stack fit, polarity, charging and RF remain validation gates.

Battery artwork is actual F.SilkS: body outline plus centered BATTERY only.
Outline stroke 0.15 mm; text height 1.2 mm, stroke 0.18 mm.
Local footprint synced; DRC/unconnected/parity all zero. Copper unchanged.

CAD references refreshed for both boards; STEP is the retained format.
Redundant PCB STLs removed; case document and supplier switch model preserved.

ENCLOSURE MOUNTING TARGET - 2026-11-15
Q1-style double gasket: gaskets at the four floating plate tabs, plus separate
silicone pads between the top bezel and bottom bowl. Reserve case-joint pad
seats and compression clearance; avoid unintended hard contact at the seam.
Material/thickness/preload and fastener coupling require prototype validation.
Printed fit/movement checks do not establish the later aluminum case's sound.

Printed controller posts: I selected M2 heat-set inserts. Dimensional
reference CNC Kitchen M2 x 3 mm, not yet purchased. Supplier hole 3.2 mm,
minimum depth 4 mm; start CAD with 6.5 mm OD posts, 3 mm above the floor.
Hole extends 1 mm into the 2.5 mm floor, leaving 1.5 mm bottom thickness.
Geometry/fit and screw length not validated; print an insert-fit coupon.

ENCLOSURE CONSTRUCTION REFINEMENT - 2026-11-15 (CAD CONVERSION PENDING)
Target one aluminum exterior frame, a removable printed bottom/carrier and
rubber underside. Retain taper provisionally; integrate top lip into the metal
frame where machining/assembly access permits. Existing bowl/floor and bezel
are references, not yet converted. Case screws must be recessed underneath.
I accept about +6 mm overall width/depth for fastening layout; not applied
or validated. Recheck envelope after defining frame/carrier mating geometry.
Move the secondary silicone interface to the actual frame/carrier joint;
do not carry the earlier bezel/bowl seam assumption into production geometry.

PETG CASE CAD UPDATE - 2026-11-15
Active CAD is now separate bezel, frame and bottom plate/carrier.
Outer frame/bezel outlines enlarged 1.2 mm per side to 79.55 x 60.50 mm;
both frame tapers remain 7 degrees. Interior and controller mounts retained.
Two independent upward screw sets: four bottom-plate screws into frame inserts;
four frame-sidewall screws into bezel inserts, using recessed vertical access.
Bezel is now 5 mm thick, Z22.86..27.86; insert bores3.2 x 4 mm entered below,
centers X=-8.10/65.25, Y=-3.00/-35.10 mm assembly XY, leaving 1 mm above bores.
Hanging bezel bosses and OD6.8 frame reliefs were removed to restore a
continuous outer top rim. Frame/bezel gap now0.40 mm. Four inner reinforcements
modeled: 4.55 x 7.60 mm rectangles, Z5.50..22.46, repeated along Y.
Four OD5 exterior recesses run Z-5.50..14.50 mm, open to the exterior/bottom
edge; head seats at Z14.50, shaft holes2.4 up to Z22.46 mm. Earlier internal
access bore was removed. Main outer envelope and 7-degree tapers retained.
Provisional upper screws: M2 x 12 button head, head envelope3.5 x 1.3 mm;
full insert engagement, modeled blind-end clearance0.36 mm. Driver/fastener fit
and printed strength remain untested. All six reference caps clear the bezel
at rest and with an assumed4 mm downward translation; purchased-part validation
pending. Bottom fasteners/controller mounts retained.
Frame corner reliefs leave approximately 1.52 mm exterior wall at the underside;
frame/carrier minimum CAD clearance is 0.30 mm. Printed fit remains untested.
Bottom ears now have 2.4 mm screw holes and 3.9 x 3 mm underside head recesses;
four frame bosses have 3.2 x 4 mm insert bores above these ears. Controller
mounts retained. Final screws, locating shoulders and joint
compression remain unfinished. This supersedes the integrated-bowl CAD status
above and is not a fabrication release or confirmed aluminum machining plan.

PROTOTYPE FOAM PURCHASING REFERENCES - 2026-11-16
Selected one MaxCustom MC-10197 PORON sheet 90 x 130 x 2 mm from MaxGaming
for BOTH plate gaskets and bottom liner. No separate strip pack needed.
Cut eight provisional 6 x 2.5 mm pads for the four tabs, above and below.
Trial installed thickness 1.5 mm each (25% nominal compression); confirm actual
firmness/adhesive thickness before fixing preload. Four 8 x 8 x 2 mm shelves
now modeled in frame, tops Z18.36; eight separate gasket reference boxes under
Gaskets, assembled height 1.5 mm. Nominal CAD fit checked, physical fit pending.
Shelf-to-bezel design gap 4.5 mm = 1.5 foam + 1.5 plate + 1.5 foam.
Exact foam grade/force curve/compression set/tolerances are unpublished; 25%
compression is a prototype geometry target, not a verified material property.
Do not infer spring rate or usable travel from nominal thickness alone.
Conditional LE-20 reference from pu-foams.com/le-20/: 25% CLD 0.02 MPa;
6 x 2.5 mm pad gives approximately 0.30 N at 25% compression, four pads 1.20 N
per side. Opposing upper/lower preloads are not net key force. This assumes
actual LE-20, still unconfirmed for MC-10197. One CLD point is not a full curve;
quoted 7.9% compression set is not allowable travel. Sources in DESIGN.md.
Current floor-to-controller-underside gap 3 mm leaves 1 mm nominal clearance.
Relieve posts, mounts, solder/wires and battery-contact access; no pressure
on electronics/battery or floating assembly. Keep removable for sound testing.
Sheet is not purchased or validated; do not assume electrical insulation.
Separate silicone case-joint pads remain unselected. Links/prices in DESIGN.md.

REAR USB OPENING - 2026-11-16
PETG prototype: opening directly in frame; later aluminum/wood uses plastic
rear insert. Rounded opening 12 x 7 mm, R1.5, center X16.5438/Z4.086, cut +Y
14 mm from Y0. Exterior recess 14 x 9 mm, R2, floor Y7.30, cut outward to Y14.
Remaining wall near upper recess edge approximately 1.50 mm; center recess
depth approximately 1.76 mm. Both sketches fully constrained.
Controller reference and its three posts/insert bores moved +1.65 mm in Y.
Centers now (3.20,-1.75), (34.80,-8.85), (3.20,-30.15) mm. +2 mm trial left
only 0.105 mm frame clearance; +1.65 mm retains 0.311 mm. KiCad unchanged.
Frame/bottom valid single solids; no controller/frame/bottom/upper-board/plate
intersections; carrier/frame clearance 0.30 mm. Central cable path clear.
Port front Y2.92564 remains 4.37 mm behind recess floor; check molded housing
entry and actual mating depth. No actual cable selected/measured; check
housing clearance and full seating, especially bulky/right-angle plugs.
XIAO/USB reference is provisional.

POWER SLIDER PROTOTYPE - 2026-11-16
Separate Power Button Body, outside-in insertion; no internal retaining flange.
Stem 3.5 x 9.25 x 3.5 mm, X31.85..35.35/Y1.25..10.50/Z2.345..5.845.
Socket 1.6 x 1.6 mm, depth 1.8 mm from Y1.25 toward +Y; nominal actuator
1.5 mm square, center X33.60/Z4.095. Positive CAD clearance does not guarantee
grip: test/tune socket fit and retention on actual switch and PETG printer.
Stem fillets R0.65; exposed tip R0.35. Frame slot 6.1 x 4.1 mm, R0.95,
center X32.60/Z4.095, cut +Y14 from Y0. Allows nominal 2 mm switch travel.
Sampled five positions across travel: zero frame overlap, 0.30 mm clearance.
Button/frame valid single solids, nominal board/case clearances checked.
Physical retention, assembly, motion and wear remain prototype tests.

REAR COSMETIC SURROUNDS - 2026-11-16
Button face 10 x 6 mm, R1, Y8.30..10.50; front-edge fillet R0.35.
Frame channel 12.6 x 6.6 mm, R1.3, centered X32.60/Z4.095, floor Y8.00.
Face covers inner slot in both switch positions; travel clearance 0.30 mm.
USB tunnel outer 14.4 x 9.4 R2.7 / inner 12 x 7 R1.5, Y3.22564..7.30.
Inner surround 0.5 mm deep from Y3.22564, aperture 10 x 5 R1.5, nominal gap
0.30 mm to USB shell. This aperture adds a cable-seating restriction: test
actual housing/metal plug in rear-wall coupon. Central 8.5 x 3 mm probe clears.
Both bodies valid single solids; no nominal board/case intersections.

USB CENTERING / STEPPED ENTRANCE - 2026-11-16 (CURRENT GEOMETRY)
Actual front rim Z2.976..6.186, center Z4.581; earlier Z4.086 included lower
mounting geometry and was 0.495 mm low. Front rim is8.94 x 3.21 mm.
Throat 9.54 x 3.81 R1.6 at Y3.22564 (0.30 mm ahead of rim); masking lip
0.50 mm deep. Cable passage 12 x 7 R1.5 from Y3.72564 outward. Outer recess
14 x 9 R2 from Y7.40 outward. All centered X16.5438/Z4.581; I preferred
stepped appearance over continuous taper, which was removed. Integral tunnel
outer 14.4 x 9.4 R2.7, Y3.22564..7.30. Upper recess wall about 1.54 mm.
Valid single frame solid, no nominal reference-part overlaps; button clearance
0.30 mm retained. Actual metal plug/housing seating still needs fit test.

ENCLOSURE FASTENERS AND SMOOTH ACCESS CHANNELS - 2026-11-16
One PETG keyboard uses 11 M2x4 button-head screws, M2x0.4 thread:
3 controller + 4 bottom-to-frame + 4 frame-to-bezel. Buy about 20 with spares.
Prefer T6 heads diameter 3.5 x height 1.3 mm; no flanged/countersunk substitutes
without rechecking geometry. Inserts: 11 CNC Kitchen M2x3, length 3.0 mm,
max OD 3.6 mm (3 controller + 4 frame + 4 bezel). Allow 20 for tests/spares
or one linked 100-pack. Mounting bores diameter 3.2 x depth 4 mm; test PETG fit.
No nuts/washers in nominal assembly. T6 driver and compatible M2 heat-set tip
needed if absent. Product references are in DESIGN.md; nothing purchased.

Four open vertical bezel screw slots at (-8.10,-3.00), (65.25,-3.00),
(-8.10,-35.10), (65.25,-35.10). Native four-profile Pocket, width 4.4 mm,
inner corner radius 0.6, from Z20.96 through underside. Back walls X-6.15
and X63.30. Native Fillet radius 0.5 on all eight exterior mouth edges.
Preserves 1.5 mm head-bearing bridges. All smooth surface, compact recess,
ramp and narrow bore experiments removed. No stored BREP channel remains.
Nominal diameter 2 straight driver shafts and diameter 3.5 x 1.3 heads
clear frame at all four screws. Heads recessed but visible from side.
Physical tool fit, insertion, print fit and strength untested.
Native four-circle head Pocket: diameter 3.9 x depth 1.5 from seat Z20.96.
Upper shaft holes diameter 2.4 through remaining 1.5 mm head-bearing bridges.
All four nominal M2x4 head/shaft envelopes clear frame, bezel and bottom.
Bottom head recesses diameter 3.9 x depth 4 mm leave 1.5 mm above each seat.
Thread engagement: controller about 2.4 mm, bottom 2.2 mm, bezel 2.1 mm at
0.40 mm joint gap. Blind-tip clearance: bottom 1.8 mm, bezel 1.9 mm.
Frame valid single solid; no board/plate/bottom/bezel/button intersections.
Carrier clearance 0.30 mm, eight gasket references intact. No fasteners for
floating plate or power slider. Physical driver access, print fit, strength
and assembly remain untested; resolve joint stops/compression before release.

INTERNAL ROUNDING - 2026-11-16
Native Fillets: gasket shelf roots R2, projecting corners R1.5; screw
support roots R1, projecting corners R0.6. Flat gasket seat elevations
and full 15 mm2 lower-pad support retained. Valid frame; no board, plate,
bezel, bottom, button or gasket overlaps. Four driver/head envelopes clear.
Cutter access beneath shelves and machining setups still require review.

CNC ACCESS SCREEN - 2026-11-16 (FRAME AND BEZEL ONLY)
Frame 7-degree inner taper obscures all four shelf roots from below, even
for near-point vertical probes. Long slim cutters do not resolve the whole
underside. Shelf front/middle positions clear tested top approaches with
3/4 mm tools; not a complete toolpath check. Bezel key opening has four
sharp internal through-corners: add radii/reliefs and recheck keycaps.
USB centre rear approach clears 3 mm tool with 8 mm flute / 6 mm shank;
4 mm tool clips throat. Small R0.95 button / R1 support roots need finishing
review. Bottom plate is outside CNC scope. No holder/fixture/full CAM test.
Resolve undercuts before machining release; no geometry changed by screen.

BOTTOM SCREW BOSS BLENDS - 2026-11-16
Native R1 blends at eight boss/wall junctions; R0.5 on exposed upper rims.
Four diameter 3.2 x depth 4 insert bores unchanged/clear. Valid single frame
solid, no reference-part overlaps, bottom clearance retained at 0.30 mm.
Aesthetic change only; shelf machining access remains unresolved.

CASE V2 PREPARATION - 2026-11-16
V1 case/v1/case-v1.FCStd preserved as my printing candidate; not print-validated.
Independent editable copy: case/v2/case-v2.FCStd. Bezel renamed Top Case;
bottom plate renamed Bottom Case. Frame retained as source for redistribution.
Geometry remains v1 at this preparation stage. Planned two-shell split places
lower gaskets on the bottom case rim and captures plate tabs with upper
foam beneath the deeper top case. Plate tabs/rim/fasteners and joint silicone
pads require design and validation. V1 screw lengths do not approve v2.

CASE V2 STEP 1 - INTEGRATED MACHINED BOTTOM BOWL - 2026-11-16
In case/v2/case-v2.FCStd only; V1 remains untouched. Native sketches/Pad/
Pockets, vertical walls. Exterior 79.55 x 60.50 R4; walls 5.7; cavity
68.15 x 49.10 R3. Floor Z-5.5..-3, rim Z18.36. Three original controller
post centres retained, diameter 6.5, top Z0. Pilot pockets diameter 1.6 x 4
for provisional M2 tapped metal mounts (threads/process not validated).
Rear insert opening 33 x 10 R2.5, X8.5..41.5, Z-0.5..9.5; ports and
controller unchanged. Printed insert and separate printed button selected.
Old frame/floor/top hidden in V1 construction, not finished v2 components.
Five fully constrained sketches, valid single bottom solid, no nominal
board/plate/button overlaps. Plate tabs/gaskets, top shell, joint stops,
fasteners and insert retention remain unfinished. No manufacturing release.

CASE V2 STEP 2 - PLATE TABS AND RIM GASKETS - 2026-11-16
Existing four plate tabs widened radially to 8.75 mm reach, still 6 mm wide.
End pattern 46.85; side pattern 65.90. No switch hole/key pitch/board moves.
Eight existing gaskets moved to bottom rim: paired XY origins top(25.575,6),
bottom(25.575,-46.60), left(-8.50,-22.05), right(63.15,-22.05). Same 6 x 2.5
pads, Z18.36 lower / Z21.36 upper, 1.5 mm installed. Four lower pads retain
full 15 mm2 rim support; all pads fully covered by plate. Plate valid single
solid; no board/button/bowl collisions. Upper shell, gasket retention,
fasteners/stops and physical compression remain unfinished.

CASE V2 STEP 3 - GASKET SEATS AND TOP SHELL - 2026-11-16
Four lower and upper pockets, 0.3 deep, 6.8 x 3.6 R1 (rotated on sides).
Lower seats open into cavity by 0.2 to avoid thin inner lips. Lower rim
raised to Z18.66, seat floor remains Z18.36. Top shell Z18.66..27.86;
underside cavity 75.25 x 56.20 R3, roof Z22.56, upper pockets end Z22.86.
Key opening 58.15 x 39.10 R2.5. Plate clearance minimum 0.3 mm.
Continuous skirt foot bears on lower rim at Z18.66 as hard closure stop;
all 577.72 mm2 bearing footprint supported. No separate pillars. Nominal
plate/gasket stack remains 4.5 mm, provisional 25% foam compression unchanged.
Secondary silicone case-joint pads are not modeled; direct metal stop contact.
All eight gasket seat areas 15 mm2. Shells valid, no nominal shell/board/
plate/button/gasket collisions. Six caps clear at rest / provisional 4 mm
travel; reference geometry only. Insert retention, shell fastening and full
machining/assembly/physical gasket validation remain unfinished.

CASE V2 STEP 4 - PRINTED REAR INSERT / EDGE BREAKS - 2026-11-16
Metal opening now 33 x 12 R2.5, X8.5..41.5 Z-1.5..10.5. Ports/boards not
moved. Printed panel 32.6 x 11.6 R2.3, Y5.5..11.2; clearance 0.2 per side.
Inside flange 43 x 14 R3.5, Y3.5..5.5. Printed USB guide retains stepped
throat/passage/entrance; button slot/track now in insert. Button unchanged.
Two provisional inside-access M2x4 retainers at X6/X44, Z4.5, axis +Y:
printed clearance 2.4 through 2; metal pilot 1.6 x 3.5 for tapped M2.
2 mm nominal engagement. Install insert before controller. Two additional
v2 screws; main shell fastening unfinished. Printed retention/fit untested.
Chamfers: top perimeter/key opening and underside 0.3; seam sides 0.15;
metal port opening 0.2; insert front/port lips 0.25. Remaining edges to deburr.
Exact stop bearing area 536.80 mm2 supported; gasket contact heights unchanged.
Shells/insert valid single solids. Insert no shell/board/plate overlaps;
button clears 2 mm travel at 0.30 guide clearance. Cable/physical fit and
BLE performance unverified. No machining/print release.

CASE V2 STEP 5 - MAIN SHELL SCREWS - 2026-11-16
Four upward M2x6 button-head screws at (-7.5,7.5), (64.65,7.5),
(-7.5,-45.6), (64.65,-45.6). Top cavity R10 retains corner material.
Bottom clearance 2.4, head-access wells diameter 4 x 21.16 deep, seats
Z15.66, 3 mm bridge below seam. Mouth chamfers 0.2. Top pilot holes 1.6 x 5
from seam Z18.66, intended tapped M2x0.4. Thread geometry not modeled.
3 mm nominal engagement, 2 mm pilot-tip space, 4.2 mm roof above drill end.
Head envelope diameter 3.5 x 1.3, reference Accu SHB-M2-6-A2 (T6).
Straight diameter 3 driver shaft clears wells; allow about 21 mm slim reach
plus actual tool/holder checks. Deep drilling/flat head seats/tapping need
shop confirmation. Four simplified screws in Reference Parts / Fasteners.
Shells valid single solids; no nominal board/plate/button/insert/gasket
collisions. V2 fasteners now 3 controller M2x4 + 2 insert M2x4 + 4 shell
M2x6 = 9 screws; tapped metal, no heat-set inserts. Physical validation and
full CNC access/fixture review pending. No manufacturing release.

CASE V2 STEP 6 - ISOLATED JOINT, FEET AND CNC REVIEW - 2026-11-16
Metal joint gap 0.4. Four nylon spacers OD5 ID2.7 thickness0.5 in diameter
5.4 x 0.1 seats, bottom18.56/top19.06. Exact reference Accu HPW-2.7-5-0.5-N.
Four PORON joint pads 5 x 2.5, 2 free / 1.5 installed, in 5.8 x 3.3 R1 seats
1.1 deep, floor17.56. XY lower-left (-3.5,7), (55.65,7), (-3.5,-47.6),
(55.65,-47.6). Full contact each side. Reuse selected sheet; compression
provisional. Top cavity R20 supplies corner backing. Plate stack unchanged.
Main M2x6 engagement now2.6, pilot end24.06, roof3.8. No metal-face contact;
spacers limit compression, screw coupling/nylon creep not acoustically tested.
Feet: four 3M SJ5302 polyurethane adhesive bumpers, diameter7.94 heightabout2.2.
Seats diameter8.4 x0.3 at(0,0),(57.15,0),(0,-38.1),(57.15,-38.1), edgebreak0.1.
BOM/source links in DESIGN.md. No orders placed; confirm quantities/stock.
CNC correction: removed inside horizontal insert pilots. Printed floor feet
1.5 thick, 2.4 clearance, open driver channels. Two downward M2x4 at(7.75,2.25)
and(44,2.25), tapped through2.5 floor (1.6 pilot). Tips nominally flush under
floor; verify real fastener/print thickness. Install before controller.
47 sampled tool/shank approaches clear on individual metal halves: top/bottom
Z access and external rear Y setup. Small R1 seats use1.5 finishing tool.
Deep diameter4 x21.16 wells need long-reach drilling/flat seat tooling;
confirm shop process. No complete CAM, holder/fixture or tap-runout proof.
Valid single bodies, no nominal assembly collisions, full washer/foam seat
support, cap travel4 and button travel2 reference checks pass. Ready for my
assembly review then test print; no printing/order/manufacturing release done.

CASE V2 STEP 7 - FEET OVER SCREW WELLS - 2026-11-16
Foot seats concentric with case screws; new centres(-6.4,6.4),(63.55,6.4),
(-6.4,-44.5),(63.55,-44.5). Main screw/tap/spacer references moved together.
Bottom inner radius now4.5 for well-side material; no outer footprint change.
Joint foam origins shift inward0.3 in X: (-3.2,7),(55.35,7),(-3.2,-47.6),
(55.35,-47.6). Full foam contact retained. Isolated gap still0.4.
Foot seats8.4 x0.3, covering4 mm access wells. About36.95 mm2/74.6% adhesive
contact remains. Self-adhesive feet; remove/replace for servicing. Physical
adhesion/support untested. Prefer opaque black 3M SJ5402 diameter7.9 height2.2
rather than transparent SJ5302, same modeled envelope. Black Sweden sourcing
not yet verified; no order. The TWO extra underside holes are still insert
floor mounts at(7.75,2.25)/(44,2.25), not main shell screws. Tips nominal flush.
Valid bodies; no nominal assembly collisions, relocated cutter/driver paths
clear. No manufacture/test print performed.

CASE V2 CLEANUP / V3 OVERLAPPING JOINT - 2026-11-16
Removed121 unused V1 construction objects from v2 after checking dependencies;
active body volumes unchanged. Saved v2. Independent copy case/v3/case-v3.FCStd
now explores overlapping skirt over a recessed bottom shoulder.
Top skirt1.2 thick, extends from19.06 to16.16; overlap2.5 below rim18.66.
Bottom shoulder set back1.5, ledge15.96, radial clearance0.3, axial lip
clearance0.2. Shoulder corners R2.5, skirt insideR2.8; outerR4 retained.
Shoulder edge breaks0.1, skirt lower edges0.15; obsolete top seam chamfer
removed. Internal case gap remains0.4, plate stack and ports unchanged.
Exterior retains a fine lower-lip seam; not zero-clearance/seamless.
Native sketches fully constrained; five valid single bodies, shell overlap0,
minimum metal separation0.2. All reference components/gaskets clear; secondary
foam contact12.5 mm2 per face; cap travel4 reference check passes; drivers
clear. Sample shoulder/top-cavity cutter approaches clear. No complete CAM,
fixture/holder or coating-tolerance proof. Test1.2 skirt and clearances before
manufacturing. V1 separate file untouched; no test print/order/release.

V3 RECESSED LOWER WALL REFINEMENT - 2026-11-16
Lower exterior inset0.8 beneath top skirt: lower77.95 x58.90 R3.2 vs top
79.55 x60.50 R4. Clearance tucked under overhang; still a separated joint.
Main screw/foot/spacer centres now(-5.6,5.6),(62.75,5.6),(-5.6,-43.7),
(62.75,-43.7). Bottom inner radius7 for well-side material; top cavityR21.
Joint pad origins(-2.9,7),(55.05,7),(-2.9,-47.6),(55.05,-47.6).
Plate gasket stack/board/USB/switch positions unchanged. Printed panel now
4.9 thick, outsideY10.4 flush with rear wall; button face0.1 proud nominal.
Edge breaks underside0.2, ledge0.1, rear opening0.2. Five valid bodies,
no nominal assembly collisions; minimum metal gap0.2/internal joint0.4.
Foam/spacer support and driver/cap/button reference checks pass. Physical
fit, coating, acoustic and full manufacturing review still required.

V4 ANGLED BODY / STYLING STUDY - 2026-11-16
Separate file case/v4/case-v4.FCStd. Rear-high4deg, lower taper1deg inward,
outer cornerR6, top chamfer1.2. Bottom cavityR8. Local screw/foot/spacer centres
(-5.4,5.4),(62.55,5.4),(-5.4,-43.5),(62.55,-43.5). Same purchased feet type,
size and height: all mounted desk-normal and level. No taller rear feet.
Integrated floor wedge, flat world undersideZ-5.8; all foot mount facesZ-5.5,
lowestZ-7.7. Existing internals move together, preserving gasket interfaces.
Stored BREP bottom/insert finishes require regeneration after upstream edits;
angle spreadsheet cells are references, not a complete parametric rebuild.
Rear screw wells now25.23 deep, front21.81; confirm long tooling/driver reach
and separate tilted internal/desk machining orientations. Insert floor pilots
now blind1.6 x3.5 from localZ-3; M2x4 screws unchanged. No underside openings.
Five valid bodies, no nominal assembly collisions; cap4mm/slider2mm travel
reference checks pass; feet level and supported. Manufacturing/adhesion/
physical typing feel unvalidated. No printing, order or release performed.

V4 REVISED - UPRIGHT WALLS / ANGLED DECK - 2026-11-16
Supersedes whole-body tilt/wedge/taper study above. Root assembly level.
Controller/printed rear insert/button/USB stay level at existing locations.
Plate/switchboard/switches/caps/gaskets incline4deg around(0,-43.5,19.86).
Outer walls vertical, top surface/interfaces sloped. OuterR6/chamfer1.2 kept.
Level original floor/feet; all same foot mountZ-5.2/bottomZ-7.4. Two insert
through-floor tapped mounts return; old wedge blind-hole interpretation ends.
Stored BREP shells use vertical shear for upper interfaces while preserving
upright walls; lower floor/posts retained. Regenerate with deck angle changes.
Main holes vertical, wells4.2 with level head seats rear19.209/front15.7896.
M2x6 nominal engagement2.73; wells24.71/21.29 deep. Top pilots1.6 x5.2 above
local joint entry. Full foam/spacer support; feet adhesive35.66 mm2 each.
Five valid bodies, no nominal collisions. Cap4mm along switch axis/button2mm
reference checks pass; controller remains unrotated. Needs new CAM/tool/
fixture/tap and cable-bend/physical assembly review. No release or test print.

CURRENT V4 PURCHASING SUMMARY - 2026-11-16
Nine screws: 5 M2x4 button heads (3 controller +2 printed insert) and4 M2x6
button heads (shell), M2x0.4, reference head3.5 x1.3/T6. Machined tapped holes,
no heat-set inserts. Four nylon joint spacers OD5/ID2.7/thickness0.5.
Four opaque black SJ5402 adhesive feet diameter7.9/height2.2; allow spares.
ONE 90x130x2 PORON sheet for8 plate pads6x2.5,4 joint pads5x2.5 and a bottom
liner (rough68x49 blank, relieve actual features). Twelve gasket pads plus
one liner, not separate sheet purchases. Pads1.5 installed/25% compression
is provisional; exact grade/adhesive backing and physical preload unverified.
Consolidated source links and spare quantities in DESIGN.md. No orders.

PRINTED V4 HARDWARE OPTION - BOM ONLY - 2026-11-16
Add target9 M2 heat-set inserts: controller3 + top4 + rear-insert mounts2.
Reference CNC Kitchen TC-M2x3,0, length3/OD3.6, hole3.2, min wall1.3;
blind-hole starting depth4. Allow20 with coupons/spares; supplier pack100.
Seven standard locations selected; two rear-floor locations provisional:
2.5 floor cannot contain3 mm insert /4 mm blind seat flush. Redesign printed
mounts or select a separately verified short insert. Current CAD remains
machined tap-pilot geometry; no print-seat conversion performed. Recheck
screw engagement after print conversion. Machined case needs no heatsets.

V4 FFC LENGTH REFERENCE - 2026-11-16
50 mm nominal is provisional: approximately 30 mm compact exposed route,
6 mm assumed total insertion and 14 mm additional slack. A separate visual
ribbon reference is saved in case/v4/case-v4.FCStd. 10 conductors, 0.5 mm
pitch, 0.3 mm compatible contact ends. Contact orientation, actual connector
entry/insertion and cable bend/twist/fit remain unverified; check before buying.

V4 M2x4 ADAPTATION - 2026-11-17 (SUPERSEDES MIXED LENGTH BOM)
I selected PDKKFF black carbon-steel M2x4 hex-socket button/lens heads,
Amazon B0FVT11R5L, 60 screws. Nine used: controller3 + insert2 + shell4.
Included nuts/steel head washers unused; nylon joint spacers retained.
ShortScrewSeats raises four diameter4.2 well head seats by1.26845:
rear Z20.47747/front Z17.05805, wells25.98/22.56 from underside.
Nominal top thread engagement2.00; about1.5 material at centerline,
reducing to about1.35 at the inclined seat edge.
Full2 mm raise rejected because remaining material would be about0.9.
Top pilots and all mating/outer geometry unchanged. Reference head3.5x1.3;
verify actual supplied head/hex/coating. Hex driver needs about26 slim reach.
Physical strength/torque, heatset conversion and CAM/fixture review pending.

V4 FFC AVAILABLE-LENGTH SELECTION - 2026-11-17
I can buy30 or50 mm. Select50 mm provisionally;30 likely too short.
Estimated compact route30 exposed + assumed3 insertion perend =36 total.
Earlier40 estimate superseded as unavailable.50 gives about14 extra slack.
Reference rebuilt with smoother width orientation,50 total/44 exposed.
Still a visual reference: actual insertion, minimum bend radius, twist,
latch/service motion and physical fit need checking. Nothing ordered.


CASE V5 - PET-CF / PURCHASED CNC KITCHEN M2x3 INSERTS - 2026-11-24
Separate case/v5/case-v5.FCStd; V4 unchanged. Nine purchased-type M2x3
inserts used: controller3, top4, panel2. Quantity bought not recorded.
Nominal insert L3/OD3.6; mounting hole3.2, blind depth4, entry lead0.2.
Controller holes Z0..-4 leave1.5 floor; M2x4 engagement2.4.
Top flat mouth0.15 above inclined local entry; M2x4 engagement1.85.
Panel lugs6.5 at(7.75,5.25),(44,5.25), Z-3..1.5; holes from bottom4 deep.
Install panel inserts upward from underside BEFORE fitting panel to case.
Bottom receives lugs with0.3 radial clearance; old floor tapped holes filled.
Panel screws now upward from underside: clearance2.4/head recess4.2x0.5,
seatZ-5, engagement2, headsZ-6.3 above feetZ-7.4 by1.1. All screws M2x4.
Two panel heads remain visible underneath; other four access wells under feet.
No external shape, PCB/plate/port/gasket/foot geometry change.
Valid single solids and zero tested nominal body/screw collisions; checked
1.3 insert-wall allowance. Physical fit, installation and strength unverified.

Suggested assembly: fit inserts with matching M2 heat
installation tip and cool before screws. Install controller inserts from above,
top inserts from underside into the small flat mouth recesses, and rear-panel
inserts from below with panel removed. Fit button/panel, fasten panel from
underside before installing controller; then controller/cable, gaskets/spacers,
floating plate/board and Top Case. Tighten gently; install feet after checking
all screw access. Preserve underside battery-wire/liner clearance.

build/print/v5/vibekbd-v5-print-parts-stl.zip contains five finished parts
only, all STEP/STL, mm. No test/coupon export. Top/panel/button
are oriented with broad exterior faces toward the bed; inspect slicing and
support requirements. Four-mm insert bores are NOT screw clearance holes.
Do not reuse the V4 fit-only ZIP as the insert-ready printed case.

Selected material PET-CF; exact filament grade/profile not specified.
No shrink/annealing correction or heat-installation temperature assumed.


V5 PET-CF PRINT REFINEMENT - 2026-11-24 (CURRENT)
Four main well housings OD7.2 around4.2 bores; nominal radial wall1.5.
Controller-post and well-housing roots filleted0.8. Existing head seats and
approximately1.35 minimum bearing ledges unchanged to retain M2x4 engagement.
Added reinforcement clears joint pad/spacer envelopes by0.2 without removing
original support faces. Tested nominal gasket/joint overlaps zero.
Rear lug roofs increased0.5 ->1.5 (topsZ2.5, holes stopZ1); root blends0.6
and base lead chamfers0.15. Five USB/slider pocket tools recut after blending.
Receiving pockets7.1 toZ2.8 then45deg cone toZ6.35, clearance0.3 unchanged.
Top inner-skirt entry ramp extended about0.5 vertically; bottom opening and
outer silhouette unchanged. All screws M2x4, same9 heatsets and placements.
Active tips PrintStructuralBottom, PrintAssemblyTop, PrintPanelLugs.
Revised parts valid single solids; tested nominal body/PCB/plate/button,
port/gasket/joint/screw intersections zero. Full1.5 bore roof disks retained.
Five STEP/STL pairs regenerated and validated, no test coupon.
Layer adhesion, actual support needs, heat installation, pull-out/torque and
PET-CF printer/filament fit remain physical validation items.


SWITCHBOARD V2 CABLE VARIANT — 2026-11-27

Separate source project: pcb/switchboard-v2/switchboard-v2.kicad_pro.
J1 remains XUNPU FPC-0.5FX-10PWBH10 / C5343257 on the underside at
(125.490,87.850), 180 degrees. Its physical pin/net assignments are reversed
relative to the original switchboard. Use a 10-conductor, 0.5 mm pitch,
nominal 0.3 mm contact-end SAME-FACE (Type A) FFC with this revision.
The original switchboard requires an OPPOSITE-FACE (Type B) FFC.
See the v2 J1 mapping table in DESIGN.md. With the controller connected to
v2 through the same-face cable, controller pin 9 must reach v2 pin 2 (3V3),
and controller pin 8 must reach v2 pin 3 (ROW0). Check ground and the remaining
signals before power. Factory component population and bottom-side assembly
remain the same. Review revised copper, drills and assembly files for this
variant before any fabrication release. The existing task pcb:export still
packages the original boards. Prototype operation and cable fit are pending.


V5 PHYSICAL PRINT FIT - 2026-11-27
Current case/v5/case-v5.FCStd replaces the original V5 at my request on
2026-11-29; the corrected design replaces the original. PET-CF.
BOM foam reference MaxCustom/MaxGaming90x130x2 PORON; actual grade/thickness
not independently confirmed. Eight primary pads now6x4x2 free, four joint
pads stay5x2.5x2. Open notches6.3 wide, R0.3, with0.15 side/end allowance.
No inner border, raised holders or rigid guides. Floor backing only.
Lower floor18.16 / land18.66 (0.5 deep); upper floor22.86 / land22.56
(0.3 deep) in4deg frame. Plate1.7 from19.66..21.36; nominal installed foam
1.5 on BOTH sides (25% compression). Foam stands proud of the recesses.
Retention/feel/plate twisting require fit test.
Switch holes14 and PCB/switch/keycap positions unchanged. Verify MX clips
latch at the thicker printed plate; no PCB thickness change.
Rear wall/panel now integrated into bottom; old panel mounts/holes removed.
Seven M2x4 screws + seven purchased-type CNC Kitchen M2x3 heatsets:3 controller
and4 top. Two former rear mounting screws/heatsets are no longer used.
USB and slider profiles+0.1 per side(+0.2 overall), centers unchanged.
Outer port mouths have0.15 lead bevels; button/socket geometry unchanged.
Native source panel remains hidden construction only, excluded from exports.
Four STEP/STL part pairs in build/print/v5/, no panel/coupon export.
Install inserts, mount controller, fit external-insertion button, connect
floating plate/PCB, fit primary/joint foam and nylon spacers, close Top Case,
tighten underside screws gently and apply feet. Check button motion and
underside battery-wire clearance. Foam adhesive backing remains unconfirmed.
All changed parts valid single solids; tested nominal body/board/plate/button/
foam/joint/screw/port intersections zero; pad supports24 mm2 each. Physical
assembly, gasket compression and clip retention remain prototype checks.

The integrated rear exterior has one flush analytic face; obsolete panel
boundary slivers are filled. Functional internal port guides remain.


V5 top-seat cleanup, 2026-11-29: each top indentation is one 6.3 × 7.15 mm
R0.3 profile with a single flat floor, 0.3 mm deep. The total profile length
includes 3 mm inward clearance beyond the foam. Old overlapping outlines
are filled before recutting. Foam cut size and compression remain unchanged.
Use the refreshed V5 top STEP/STL in the four-part ZIP.


V5 button fit, 2026-11-29: actuator socket1.8 mm square ×1.8 deep
(0.15 nominal clearance per side around1.5 actuator). Case slot6.5×4.5 R1.15;
track13×7 R1.5, floorY7.9,0.15 mouth bevel. Minimum modeled case clearance
0.4 mm throughout five sampled2 mm travel positions. Both physical fits
need rechecking in PET-CF; socket grip/retention is not guaranteed by CAD.
Other interfaces retain their separate fit allowances. A0.2 mm layer height
specifies vertical layer spacing, not dimensional accuracy for holes/fits.


Version consolidation, 2026-11-29: I requested replacing the broken original
V5 with the corrected print design. Current
CAD is `case/v5/case-v5.FCStd`; current four-part package is
`build/print/v5/vibekbd-v5-print-parts-stl.zip`. Earlier V5 dimensions
above are historical where superseded by the fit corrections.


V5 MX plate correction,2026-11-29:1.6 mm switch-hole rims,1.7 mm web/tabs.
One1 mm underside relief band around each14 mm hole removes0.1 mm.
Gasket thickness/positions unchanged. Print plate seating face down; use
0.1 mm layers or a verified equivalent to resolve the small step. Measure
finished clip thickness and hole size before forcing switches. Cherry's
mounting drawing is1.5 ±0.1 mm; the purchased switch SKU is unconfirmed.


V5 gasket capture and supported ledges —2026-12-06 (CURRENT)
Use the revised top, bottom and plate together. Cut eight8×6×2 mm primary
pads; secondary four5×2.5×2 mm joint pads unchanged. Existing sheet is enough;
no new material/hardware selected. Nominal primary installed thickness1.5 mm
each,25% geometric compression. Plate tabs10 mm wide ×1.7 thick; clip rims1.6.
Lower slots3 mm deep; upper seats1.2 mm deep. Slot10.6 wide gives0.3 side
clearance. Bottom supports extend inward and have sloped ribs to the wall;
top inward tips have backing ramps for the inverted print orientation.
No flat hanging underside on these additions. Check slicer port support and
plate0.1 mm rim relief separately; plate seating face down.
Install inserts/controller as before. Place lower pads, lower the preassembled
switch plate/PCB into the four slots, connect the FFC without trapping it,
fit upper pads and existing case-joint foam/spacers, then close the top and
fit the four shell screws. Tabs are located by the slots; primary foam is
not a full perimeter sheet. Confirm gentle motion, no rattle/twist, button
travel, cable/battery-wire clearance and switch latching before applying feet.
Printed fit, foam firmness/settling and service access remain physical checks.
Current ZIP contains exactly four STL files; no review/section docs, STEP or
coupon. Power button/hardware unchanged. CAD/mesh checks are recorded locally.


V5 solid-joint assembly —2026-12-06 (superseded by continuous rim below)
Top/bottom contact on solid corner lands and both walls of every plate slot.
Do not fit the four secondary case-joint foam pieces or nylon washers; their
recesses are filled and references removed. Use eight primary8×6×2 foam
pads only, still1.5 installed each. Tabs12 wide, slots12.6 wide; lower seat
3.5 deep, upper1.2. Sloped support ribs retained/widened. Seven M2×4 screws,
seven CNC Kitchen M2×3 heatsets and four feet unchanged.
Reprint updated top/bottom/plate together; power button unchanged. Install
inserts/controller, lower primary pads, plate/PCB and cable, upper primary
pads, then the top. Tighten the four shell screws gently onto the solid
lands; the floating plate should not be rigidly squeezed by the plastic.
Check motion/twist/foam feel and actual cable/button/battery access. Current
STL ZIP contains four files only. Slicer/support and physical fit need review.


V5 continuous flat joint —2026-12-06 (CURRENT)
Both rims now meet on one plane at localZ20.51 around the opening; old
joint-foam/washer cuts and their sketches are deleted. Four recessed slots
are2.35 mm deep on each half. Tabs12/slots12.6; eight primary8×6×2 mm pads,
1.5 mm installed each. No secondary joint pads/spacers. Sloped ribs retained.
Four shell screw seats and top insert interfaces are1.45354 mm higher in
worldZ, keeping M2×4 engagement. Seven screws/inserts total, feet/button
unchanged. Reprint both shells together; current plate remains compatible.
Assemble lower pads, plate/PCB/cable, upper pads and top, then gently tighten
to the continuous rim. Verify actual motion/foam grip and driver access.
Current four-STL ZIP is regenerated and checked; no manufacturing release.


V5 simplified construction —2026-12-06 (CURRENT)
The original blank/cavity parameters now set the20.51 joint plane directly.
There are no downstream rim-height-raising pads. Continuous contact is about
923.7 mm²; eight8×6×2 primary pads still install at1.5 each around1.7 mm tabs.
Tabs12/slots12.6,1.6 clip rims; no secondary joint pads/nylon spacers. The
single combined slot/root-clearance cut replaces overlapping pocket cuts.
Current top/bottom/plate/button exports pass solid/closed-mesh checks and
replace the four-STL ZIP. Seven M2×4 screws/seven CNC Kitchen M2×3 inserts
remain selected. Prior assembly/slicer checks still apply; physical fit pending.


V5 full-history cleanup —2026-12-06 (CURRENT)
The native plate now starts with its final 12 mm tabs and 1.7 mm thickness, with
1.6 mm clip rims cut once. Controller insert holes start at 3.2 mm. Obsolete panel
cuts, old head wells and correction stages are removed. All four final geometries
compare unchanged; previous fit, assembly, foam and hardware instructions apply.
Saved V5 and regenerated four-STL ZIP pass solid/closed-mesh checks. Physical
print/foam/driver fit remains unverified by this history-only cleanup.


V5 native shell rebuild —2026-12-06 (CURRENT)
Both printed shells now have native sketch/loft/pad/pocket/fillet/chamfer histories;
there are no stored upright bases or support-slope solids. Geometry and assembly
instructions above remain applicable. The only final bottom change is a regular
0.15 mm port entrance chamfer replacing the old curved edge tool (about 0.013 mm
maximum measured section difference). Functional ports, gasket fit and hardware
are unchanged; top/plate/button compare unchanged. Native solid/recompute and
board/plate/foam clearance checks pass; refreshed exports are checked separately.
No external regeneration script is needed. Physical fit remains to validate.


V5 gasket history —2026-12-07: one seed ledge/seat per shell now generates all
four positions through a native MultiTransform. Geometry and print/assembly/BOM
requirements are unchanged; this is a construction-history cleanup only.


V5 top lip —2026-12-07: removed the small one-sided backing protrusion inside the
key opening. Foam-seat, plate-clearance and hardware dimensions are unchanged.
The top seed now comprises the ledge and seat, without the extra backing ramp.
Use the refreshed top STL; the other three printed part geometries are unchanged.


V5 ledge inner edge —2026-12-07: top ledge reach is reduced0.5 mm by editing the
existing seed sketch; the same MultiTransform still makes all four. Primary
foam reference centres move0.5 mm radially outward on both halves. Pad sizes,
compression and48 mm² support remain unchanged. Other printed part geometries
are unchanged. Use the refreshed top STL; no extra cleanup feature or part.
