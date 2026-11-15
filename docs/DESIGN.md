# Macropad design and progress

Updated 2026-11-15. This is the current design baseline; earlier four-key and nine-key layouts have been superseded by six keys.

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
| User actuator | Plan a nicer external cap/slider guided by the plastic rear panel; detailed mechanism pending |
| Charging | Use the XIAO charger; power switch must be ON to charge the battery |
| Assembly | JLCPCB for stocked SMT parts; XIAO and genuine Kailh hot-swap sockets hand-soldered; no home reflow planned |
| Battery contacts | Internal castellated access window beneath the XIAO; direct solder joints instead of jumper wires, subject to fab and assembly validation |
| Custom footprint | Keep modifications embedded in this board; do not maintain them through a global Andrei footprint library |
| Models | STEP preferred for mechanical exchange; supplier mesh conversion is acceptable when clearly identified |

The XIAO can still run from USB with the battery switch OFF. OFF disconnects the battery; it does not disable USB power.

## Mechanical arrangement

From top to bottom: keycaps and switches; a plastic switch plate; a floating plate/switch-PCB assembly supported by foam/gaskets; a lower electronics compartment containing the controller PCB and a battery beside it. Exact foam thicknesses and the plate-to-PCB spacing remain to be designed.

The case concept is an aluminum bowl with rounded outer edges, a lip around the keys, and a mildly tapered bottom. A screwed top lip/retainer captures the floating assembly through foam rather than hard-mounting that assembly to the case. Four top/side retaining screws were discussed; their final positions are pending CAD. These are separate from the controller PCB's three M2 mounting holes.

USB and the power actuator are intended to share a rear plastic panel/cutout, also helping avoid an entirely metal RF enclosure. The PCB stays clear of bare aluminum through standoffs/insulation. The exact panel and antenna position remain open.

### Space allowance

- Controller PCB: **43.80 × 29.50 mm** (nominal Edge.Cuts geometry), nominal **1.6 mm** thick.
- Three controller mounting holes: **H1–H3, 2.2 mm holes for M2 screws**. Screw length, head clearance and standoffs are not selected.
- Nominal six-key allocation: **57.15 × 38.1 mm**, excluding the surrounding lip.
- Provisional usable bottom interior: **about 58 × 35 mm**. This is a proposed requirement, not an existing case measurement. The surrounding lip must make enough room for walls and taper.
- Battery example: protected 100 mAh LiPo, **11.5 × 31 × 3.8 mm**. Beside the PCB, the bounding rectangle is approximately **55.30 × 31 mm before gaps and wiring**.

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

Both J1 connectors now use **XUNPU FPC-0.5FX-10PWBH10 / C5343257**, 10 contacts at 0.5 mm pitch, bottom contacts, nominal 1 mm closed height and 0.3 mm cable ends. Both schematics and PCBs were converted on 2026-11-15, with the numbered signal table above preserved. The project-local footprint uses the manufacturer-recommended land pattern: 0.30 × 0.65 mm signal lands and 0.30 × 1.15 mm mounting lands. The connector numbering convention and model limitations are recorded in [the local library notes](../hardware/switchboard.pretty/README.txt).

Both cable exits face the lower edge in each board's top view. Controller J1 is at **(158.000, 91.550) mm, 0°, F.Cu**; switchboard J1 is at **(125.490, 87.850) mm, 180°, B.Cu**. Both closed body fronts are nominally **1.168 mm inside** their PCB edges; their mounting-pad copper has **1.565 mm edge clearance**. Latch opening, cable insertion and floating travel still need mechanical validation. Vertical offsets can be accommodated with a loose cable loop; do not tension the cable or use it to locate the boards. Cable length and same/opposite-face contact orientation remain pending the final stack arrangement. Verify controller pin N to switchboard pin N by continuity before applying power; an end-to-end reversal could put power on a signal pin.

J2 is the battery connector: **pin 1 BAT_POS, pin 2 GND**, JST SH, 1.00 mm pitch. Check the actual battery lead polarity. The example Adafruit battery ships with JST PH, which does **not** mate with this SH header; the final pack/lead or connector choice must resolve that.

SW1 is a true latching slide switch: **pin 2 common = BAT_POS; pin 1 = BAT_SWITCHED; pin 3 unused**. U1 pad 28 receives BAT_SWITCHED; U1 pad 29 is GND. Do not replace it with a momentary button without adding a suitable power-control circuit.

U1 ground pad 13, underside ground pad 27 and battery ground pad 29 are connected to GND. SWDIO, SWDCLK and EN are unused in the current carrier schematic. No-connect marks are intentional.

## Board project names

The controller project is `hardware/controller.kicad_pro`, with matching schematic and PCB filenames. The second project is `hardware/switchboard.kicad_pro`, with matching schematic and PCB filenames; its schematic, routed PCB and rounded outline pass the current electrical/geometry checks; assembled mechanical/RF validation and fabrication release remain pending. The top-level `kbd` workspace remains the overall macropad project.

## Switch PCB plan

Use a diode matrix with rows sensed by XIAO GPIO and columns driven through 74HC595 outputs. The cable carries ground, 3V3, serial data, clock, latch and four row signals. The six-key board uses two rows and three columns; decide how unused rows and shift-register outputs are configured during firmware design.

One 74HC595 provides eight outputs for the first board. Four daisy-chained devices could provide 32 columns × 4 rows = 128 matrix positions using the same cable signals. This arithmetic establishes capacity only; timing, wake behavior, pin configuration and firmware support still require testing.

Each key needs a diode for multi-key operation without ghosting. Confirm diode direction against the ZMK scan direction before laying out the switch PCB. Hot-swap sockets are required. The selected switch and socket must have matching footprints; the current goal is MX compatibility, not Kailh Choc low-profile geometry. Kailh is also a manufacturer of MX-compatible products, so brand alone does not identify a footprint.

Add **100 nF ceramic VCC-to-GND decoupling at each 74HC595**. A **1–4.7 µF** input bulk capacitor is optional depending on cable length and loads. The XIAO already includes its own regulator and local decoupling; no additional carrier regulator/filter is currently planned.

### Switchboard implementation and verification — 2026-11-15

The switchboard is placed, routed, outlined and electrically checked as a prototype. It uses six Kailh CPG151101S11 MX hot-swap sockets on the bottom, with switches inserting from the top. Switch centers are on a 19.05 mm grid. D1–D6, U1, C1 and J1 are also on the bottom. U1 sits between rows, C1 is close to its supply pin, and each diode is beside its corresponding socket. Top and bottom 3D views were reviewed; the actual switches, plate and lower electronics still need a combined mechanical model.

The rounded outline is now **57.150 × 38.100 mm**, with **1 mm corner radii**, x=96.915..154.065 and y=54.7..92.8 mm. The old 6.535 mm right-hand connector strip was removed. The 19.05 mm switch grid is unchanged. J1 sits below the middle key on B.Cu; D5 moved 2 mm right to (135.49,85.275) mm. No hard-mount holes were added to the floating switch assembly. Plug/latch access, cable bend, relative board alignment, floating travel and the case still require CAD/physical validation.

Electrical routing comprises **164 segments and 19 through vias** (0.7 mm diameter / 0.3 mm drill). Signals and FFC supply/ground escapes are 0.2 mm; the local U1-to-C1 supply link retains 0.3 mm segments. All rows, columns, register control signals and power connections are routed. The trimmed and filled bottom GND plane uses 0.2 mm clearance/minimum thickness, 0.25 mm thermal gaps and 0.3 mm spokes. The two small FFC ground pads use solid zone connections to avoid starved thermals. Ground bridges keep the fill in one connected outline, with isolated copper removal enabled. The plane remains provisional until the upper board is registered to the controller antenna; no upper-board RF keepout position has been invented without that alignment.

All 15 footprint assignments now use the **project-local `kbd_switchboard` library** in `../hardware/switchboard.pretty/`. These variants preserve hole positions, numbering and model transforms. The twelve socket PTH pads increased from 3.3 to **3.4 mm copper diameter** around unchanged **3.0 mm drills**, giving **0.20 mm annular rings**. The original 0.15 mm rings were below JLCPCB's published two-layer absolute minimum. Silkscreen graphic widths are at least 0.15 mm. C1's former library mismatch was traced to 1 nm rounding drift in drawing coordinates and corrected; no pad change was needed for C1. One column route moved by 0.1 mm to preserve clearance to the enlarged ring. Global libraries were unchanged. The controller was subsequently rerouted for its matching FFC connector, preserving every numbered net assignment. Both PCBs carry the front-silkscreen title `vibekbd v1` (1.0 mm text, 0.15 mm stroke); project filenames remain `controller` and `switchboard`.

The socket STEP was copied unchanged to `../hardware/3dmodels/HS_CPG151101S11_MX.step` and is referenced using `${KIPRJMOD}`. This resolves the old `${KICAD8_3RD_PARTY}` dependency. [Footprint provenance](../hardware/switchboard.pretty/README.txt) and [model source](../hardware/3dmodels/SOURCES.txt) are recorded locally. Other switchboard models still use the standard KiCad 10 model directory. The socket model is not a model of the selected switch or a guarantee of full assembly fit.

Switchboard rules were strengthened to 0.20 mm minimum annular width, 0.45 mm hole-to-hole clearance, 0.15 mm silkscreen clearance/stroke and 1.0 mm minimum text height. The 0.2 mm track width, 0.5 mm copper-to-edge clearance, 0.25 mm hole-to-copper clearance and 0.3 mm minimum through drill were retained. Existing rule severities and exclusions were preserved; no checks were disabled to obtain a clean result.

[Final saved-board DRC](validation/2026-11-15-switchboard-ffc-drc.json), including zone refill and schematic parity: **0 violations, 0 unconnected items, 0 schematic parity issues**. [Schematic ERC](validation/2026-11-15-switchboard-ffc-erc.json): **0 violations**. This establishes electrical and configured geometry checks, not fabrication release.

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

[Measured geometry and board hash](validation/2026-11-15-switchboard-compact-dfm-measurements.json) bind this review to the checked board revision. A prior local fabrication export contained seven RS-274X Gerbers, separate metric Excellon PTH/NPTH drills, drill maps and a manifest. These generated review files were removed during repository cleanup; regenerate them from the current PCB before final review. Profile continuity and the 35 plated / 18 non-plated drill counts were inspected for that earlier revision; the current board has 31 plated / 18 non-plated drills and needs fresh fabrication outputs. Export options follow [JLCPCB's KiCad guidance](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9). Full independent Gerber-viewer/CAM review and JLCPCB acceptance remain pending; no design files were uploaded and no order was placed.

The remaining release gates are case/plate/socket fit, connector/cable access, controller/battery clearance, antenna exclusion across the assembled stack, exact component procurement, firmware/functional testing and final fabrication-output review. The controller's internal castellated window still needs separate fab confirmation. JLCPCB assembly of the switchboard has not been qualified by this bare-board capability review.

## BOM and assembly sourcing audit — 2026-11-14

The user wants JLCPCB to place the available PCB components and will solder the XIAO personally. The following stock and assembly-service information was checked on the **live rendered JLCPCB product pages**, rather than inferred from LCSC stock or a generic assembly banner. Inventory is a snapshot, not reserved. [Full audit](validation/2026-11-14-jlcpcb-assembly-availability.json).

| Part / reference | Qty per keyboard | Selected part / JLC code | Available order quantity at check | Assembly plan |
| --- | --- | --- | --- | --- |
| FFC connectors, both J1s | 2 | [XUNPU FPC-0.5FX-10PWBH10 / C5343257](https://jlcpcb.com/partdetail/XUNPU-FPC_0_5FX10PWBH10/C5343257) | 567 | Extended; JLC SMT, Economic or Standard. Implemented on both boards; cable/assembly checks pending |
| Controller power switch SW1 | 1 | [C&K JS102011SAQN / C221660](https://jlcpcb.com/partdetail/CK-JS102011SAQN/C221660) | 2,263 | Extended; JLC SMT, Economic or Standard |
| Controller battery header J2 | 1 | [JST SM02B-SRSS-TB(LF)(SN) / C160402](https://jlcpcb.com/partdetail/171782-SM02B_SRSS_TB_LF_SN/C160402) | 46,376 | Extended; JLC SMT, Economic or Standard |
| Switchboard register U1 | 1 | [Nexperia 74HC595D,118 / C5947](https://jlcpcb.com/partdetail/Nexperia-74HC595D118/C5947) | 327,157 | Basic; JLC SMT, Economic or Standard |
| Switchboard diodes D1–D6 | 6 | [ST(Semtech) 1N4148W / C81598](https://jlcpcb.com/partdetail/1N4148W/C81598) | 2,840,593 | Basic; JLC SMT, Economic or Standard |
| Switchboard C1 | 1 | [YAGEO CC0805KRX7R9BB104 / C49678](https://jlcpcb.com/partdetail/C49678) | 20,647,276 | Basic; 100 nF, 50 V, X7R, ±10%, 0805; JLC SMT |
| Genuine Kailh sockets MX1–MX6 | 6 | [CPG151101S11 / C2803348](https://jlcpcb.com/partdetail/Kailh-CPG151101S11/C2803348) | 0 | Hand solder. JLC lists Standard Only and zero stock |
| Genuine Kailh alternative, not an extra part | — | [CPG151101S11-16 / C5156480](https://jlcpcb.com/partdetail/Kailh-CPG151101S1116/C5156480) | 0 | Also Standard Only and zero stock; no alternate-brand socket selected |

The Nexperia **HC** register is selected in place of the tentative TI procurement choice: its 2–6 V operating range, HC logic family, pinout and narrow SOIC-16 package suit this design. Do not silently substitute a 5 V HCT device. This audit records exact procurement choices; the current generic schematic values do not yet constitute an order-ready BOM/CPL. Both J1 footprints now match the selected FFC land pattern. Final BOM/CPL, cable mapping, latch access and the assembly preview still require review.

Expected personal soldering: **one XIAO and six genuine Kailh sockets**, plus two short battery-contact wires if the fallback below is adopted. JLC can assemble the two FFC connectors, slide switch, battery header, register, six diodes and decoupling capacitor from the stocked selections. The factory parts would be on the controller top and switchboard bottom. Catalogue assembly support is not approval of the whole PCB/order.

[JLCPCB's assembly capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) explicitly exclude castellated holes from **Economic PCBA**. The current controller therefore requires **Standard PCBA**, subject to acceptance of its unusual internal window, even when the XIAO is omitted from factory assembly. Standard assembly's published minimum is **70 × 70 mm** and requires rails/fiducials, so these small boards need suitable panelization/quote review. The switchboard can target single-side Economic assembly with the hot-swap sockets left for hand soldering. Part feeder fees, attrition and final placement review have not been quoted.

Other BOM items are final manual assembly, rather than PCB placement: six MX mechanical switches, six keycaps, one flat cable, one protected LiPo with matching lead, plate, gaskets/foam, aluminum case/rear panel, M2 hardware and the decorative power actuator. Exact switches/keycaps, cable length/end orientation, battery and mechanical parts remain unselected. The battery still needs charging-limit and polarity checks; its lead must match JST SH, not the example pack's JST PH. The optional 1–4.7 µF bulk capacitor is not fitted and is not included in the current factory BOM. No parts were purchased/reserved, no design files uploaded and no quote/order submitted.

### Battery-contact manufacturing fallback

The user accepts a wire-pad fallback if the internal castellations cannot be fabricated. A future revision can replace the plated half-holes with an ordinary non-plated access cutout and **two nearby solder lands: BAT_SWITCHED and GND**. Short insulated wires would join those lands to the XIAO underside battery pads. Preserve the power switch: connecting the positive wire to raw BAT_POS would bypass it. Wire access, strain relief, module seating and soldering sequence require a placement/assembly check.

This fallback is **accepted but not implemented**. The user explicitly chose on 2026-11-14 to **keep the castellations pending JLCPCB confirmation**, so the saved controller retains the castellated window; do not substitute wire pads without a new decision. Removing castellations would remove the documented Economic-PCBA special-feature restriction, but would not itself approve the redesigned board or its assembly. Keep the existing direct-solder geometry until deliberately revising and validating it.

### Personal purchases and order readiness

For personal soldering, buy **one Seeed Studio XIAO nRF52840 Plus, non-Sense**, and **six genuine Kailh MX hot-swap sockets**, CPG151101S11 / compatible genuine -16 variant. A pack of ten sockets provides spares. These are the only currently planned hand-soldered component groups; the user chose to retain direct castellated battery contacts pending fab confirmation, so battery jumper wires are not currently required.

The six mechanical switches and 1u keycaps are push-fit final assembly. The protected LiPo/lead and 10-conductor 0.5 mm FFC cable are also manual installation, but their exact specifications remain pending: select the battery against Plus charging limits/connector polarity, and choose the FFC length/contact orientation against the finalized connector placement. Do not buy a random FFC or the example PH-terminated pack as if they were verified selections.

**Not ready to order PCBs yet.** The FFC conversion is implemented, but final cable/assembly and fabrication review remain pending, and the controller's internal castellations await the user's JLCPCB confirmation. No external support message/upload/order is authorized. Readiness should be reported only after these gates are resolved; no background watcher or reminder was created.

## Completed PCB work

- Established the schematic, assigned U/J/SW/H references, and resolved annotation/no-connect warnings.
- Installed/resolved the Seeed Plus footprint; the non-Plus Marbastlib footprint is not the selected module definition.
- Replaced the theoretical external switch connector with the actual JS102011SAQN switch and footprint.
- Reordered J1 to make routing easier while retaining the reusable interface.
- Expanded the carrier and added two mounting holes, giving three M2 positions.
- Added an underside access window and converted battery contacts to internal castellations.
- Kept those footprint modifications embedded in U1; archived the former custom Andrei library.
- Added a provisional antenna copper keepout on both layers and a bottom GND plane.
- Completed GND, 3V3, BAT_POS and BAT_SWITCHED routing after component moves.
- Preserved seven signal routes with no signal vias. Six use minimum-length straight/45-degree combinations for their endpoints; ROW3 takes a small clearance detour.
- Shortened BAT_POS from 57.42 to **47.05 mm** in the latest pass. BAT_SWITCHED is **27.35 mm**; 3V3 is **19.54 mm**.
- Battery tracks are **0.5 mm** wide. 3V3 uses **0.4 mm** on B.Cu and **0.3 mm** escapes. Ground escapes are **0.3 mm**; signal routes are **0.2 mm**.
- Used ten **0.7 mm diameter / 0.3 mm drill** vias for power/ground. The saved board contains 47 straight segments plus ten vias.
- Changed battery GND contact 29 to a solid zone connection because the window prevents normal two-spoke thermal relief.
- Moved J1 reference text away from edge/mask conflicts and refilled the ground plane.

Latest saved-board verification on 2026-11-14 ([JSON report](validation/2026-11-14-controller-drc.json)): **0 DRC violations, 0 unconnected items, 0 schematic parity issues**, with zone refill. Existing project exceptions remain: U1's intentional library mismatch is excluded; missing courtyard, track endpoint centering on via, tuning-profile geometries, footprint filter mismatch and component-type mismatch checks are disabled. Passing these configured checks is not fabrication or mechanical approval.

## Battery contact and antenna constraints

The battery window is part of U1, with two 0.8 mm plated drills on 2 mm centers and 1.4 mm copper pads. Its edge bisects the drills to expose plated half-holes beneath the actual module battery contacts. Solder from the underside after tacking the module's side castellations. See [fabrication notes](../hardware/FABRICATION_NOTES.txt) for coordinates and assembly sequence.

JLCPCB acceptance of this **internal** castellated window is unconfirmed. Public examples establish feasibility, not acceptance of this exact design. In particular, JLCPCB's expanded guide mentions a 3 mm hole-to-corner distance; this window has roughly 1.5 mm to adjacent internal corners. Clarify applicability and fabrication tolerances before ordering. The user will contact support if needed; do not submit a support ticket automatically.

The antenna keepout is provisional, independent of U1, and must move with any module relocation. It excludes tracks, vias, pads and pours on both copper layers. It does not validate aluminum walls, battery foil or the upper switch PCB. Test range with the actual case; the legacy XIAO model is not evidence of exact Plus antenna clearance.

## Models and libraries

Models currently stored under `/Users/sousa/Library/KiCAD/3dmodels/`:

- `XIAO-nRF52840 v15.step`: older XIAO/Sense visual placeholder. It appears aligned but does not prove all Plus component/underside dimensions.
- `SW_SPDT_CK_JS102011SAQN.step`: selected model attached to SW1; scale 1, rotation 0, offset 0.
- `SW_SPDT_CK_JS102011SAQN.wrl`: normalized alternative retained for reference.
- `SW_SPDT_CK_JS102011SAQN.json`: conversion metadata.

Supplier download `21307442.wrl` contained the switch mesh. `21307442.2.3-b.wrl` was a PCB/footprint preview. The component mesh was normalized for KiCad orientation/units and converted to a valid faceted STEP BREP; it is not an original analytic STEP model. Alignment was checked with KiCad renders. Old unresolved `${AMZPATH}` alternative references remain in the XIAO footprint; preserve the selected visible model unless intentionally cleaning these references.

Absolute personal model paths are a portability issue; consider packaging project-local models before sharing the design. This has not yet been done.

## Runtime planning

A 100 mAh battery is acceptable for the intended usage. With an assumed 80 mAh usable capacity, runtime is approximately `80 / average_current_mA` hours:

| Assumed average current | Calculated runtime |
| --- | --- |
| 0.5 mA | 160 hours |
| 1 mA | 80 hours |
| 2 mA | 40 hours |

These are scenarios, not measured predictions. No LED lighting/display is currently planned. BLE connection settings, matrix scanning, sleep/wake behavior and board leakage determine real consumption. Confirm the exact battery's permitted charging current against the Plus charger configuration before purchase; do not apply non-Plus charger assumptions blindly.

## Progress and next steps

- [x] Choose controller and six-key layout.
- [x] Establish two-board architecture and connector mapping.
- [x] Place controller components and three mounting holes.
- [x] Add provisional antenna keepout and internal battery contacts.
- [x] Complete controller routing and configured DRC/parity checks.
- [x] Attach usable component models and document local paths.
- [ ] Confirm exact protected battery, connector polarity and charging limits.
- [ ] Model usable case floor, taper, corner radii, screw bosses and full vertical stack.
- [ ] Validate antenna clearance to all metal, battery and upper PCB.
- [ ] Resolve internal-castellation fabrication acceptance and corner geometry.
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

The first keymap types 1–6; holding key 6 exposes Bluetooth profile selection and pairing clear. USB and BLE are enabled. Battery reporting and deep sleep are disabled for initial bring-up, with no change to hardware charging. The selected upstream target is `xiao_ble//zmk`; Plus hardware/bootloader compatibility still needs physical testing. An isolated official Docker toolchain and Taskfile prepare/build the firmware without host compiler or Python-package installation. The Docker build passed (204,412 bytes flash, 52,596 bytes RAM) and produced a validated nRF52840 UF2 container; details and the upstream KSCAN deprecation warning are recorded in the firmware documentation; no firmware has been flashed or validated on hardware.

Output selection uses ZMK's default USB preference with Bluetooth fallback; the manual output-toggle binding was removed. Bluetooth stays enabled during USB operation for automatic fallback. The physical OFF switch disconnects the battery, so USB-powered operation remains possible and battery charging requires ON.

## CAD handoff: PCB geometry and assembly references

Measured from the saved `hardware/controller.kicad_pcb` and `hardware/switchboard.kicad_pcb` on 2026-11-15. These are nominal design dimensions, not measured manufactured parts. This revision was applied directly to both open boards through IPC in grouped undo steps, refilled and saved; measurements refer to those saved files. Recheck live/saved state before exporting if an editor contains newer changes. This section supersedes older stroke-inclusive bounding-box dimensions.

### Coordinate convention

All dimensions below are **mm**, viewed from the front/top of each PCB. Each board has its own local origin at the top-left of its outer rectangular bounding box; X increases right and Y increases down, matching KiCad. These are separate coordinate systems, **not a chosen stacking alignment**. Bottom-side component coordinates are still given in this top view; do not mirror their XY positions again.

| Board | Local origin in KiCad XY | Outer size, along Edge.Cuts centerlines | Thickness | Outer corners |
| --- | --- | --- | --- | --- |
| Controller | (123.600, 67.000) | **43.800 × 29.500** | **1.600 nominal** | Square in current PCB |
| Switchboard | (96.915, 54.700) | **57.150 × 38.100** | **1.600 nominal** | **R1.000**, all four |

Controller outer limits in KiCad: X=123.600..167.400, Y=67.000..96.500. Switchboard limits: X=96.915..154.065, Y=54.700..92.800. Each outline uses 0.05 mm drawing strokes; **do not add that stroke to the mechanical board size**. Earlier controller 43.85 × 29.55 and switchboard 63.735 × 38.15 measurements included the stroke. Actual routed profile/corner tolerances need fabrication confirmation.

For a CAD coordinate system with Y upward, map a local point to `(x, -y)` before applying the assembly placement. Define the assembly's Z reference explicitly: the two PCB surfaces are 1.6 mm apart, front-side components extend above the front surface and bottom-side parts below the bottom surface. Check the exporter’s actual Z datum instead of assuming it matches a sketch datum.

### Controller mounting and components

The three mounting holes are **2.200 mm round NPTH**, intended for M2 clearance. The coordinates are hole centers relative to the controller origin above.

| Hole | Local X | Local Y | KiCad X | KiCad Y |
| --- | --- | --- | --- | --- |
| H1 | 3.200 | 3.400 | 126.800 | 70.400 |
| H2 | 40.400 | 3.400 | 164.000 | 70.400 |
| H3 | 25.000 | 26.200 | 148.600 | 93.200 |

H1–H2 center spacing is 37.200 mm. Screw heads, washers, boss diameters, standoff height, thread engagement and clearance to copper/components are not yet selected. Do not infer a boss or screw-head envelope from the drill diameter.

| Item | Local anchor X | Local anchor Y | KiCad rotation | Side / role |
| --- | --- | --- | --- | --- |
| U1 XIAO Plus | 16.5665 | 10.755 | 90° | Front; footprint anchor, **not guaranteed body center** |
| SW1 C&K JS102011SAQN | 32.600 | 2.650 | 180° | Front; rear-panel actuator access |
| J1 FFC 10-pin | 34.400 | 24.550 | 0° | Front; cable exit toward the lower board edge |
| J2 JST SH battery header | 4.000 | 24.925 | 0° | Front; allow plug, wire and removal clearance |

Rotations are KiCad footprint values, not ready-to-use FreeCAD Euler rotations. Import the populated STEP to preserve model offsets, rotations and bottom-side transforms. USB is on the XIAO module, not a separate PCB connector footprint; locate the USB shell and opening from a verified Plus model/actual module. USB and SW1 are intended to face a common rear plastic panel. Port aperture sizes, module seating/solder height and USB plug overmold clearance are not established by these anchors.

The XIAO battery access window is **5.000 × 3.000 mm**, local X=14.070..19.070, Y=16.272823..19.272823. Its current drawing has square corners; actual milling radius and internal-castellation acceptance remain unconfirmed. Two 0.800 mm plated drills lie on the window's upper edge: local (15.572512,16.272823) BAT_SWITCHED and (17.572512,16.272823) GND, 2.000 mm center pitch, 1.400 mm copper diameter. Keep underside soldering/inspection access; a boss, case floor or battery must not obstruct it. Window/pads are embedded in U1 and must remain registered to the actual Plus underside pads.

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

### Importing the electronics into FreeCAD

Use **STEP** for the electronics reference solids. In each KiCad PCB editor choose **File → Export → STEP / GLB / BREP / …**, select STEP, and include board body and components. Substitute matching STEP models for standard WRL references where available. Tracks, copper pours and silkscreen are unnecessary for a first mechanical reference and add complexity. Use a deliberate origin and verify the result against the outline and mounting-hole coordinates above.

For a reproducible export using the board-local XY origins (run from the repository root on this Mac; create `case/reference/` first):

```sh
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb export step \
  --subst-models --user-origin 123.6x67mm \
  --output case/reference/controller.step hardware/controller.kicad_pcb
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb export step \
  --subst-models --user-origin 96.915x54.7mm \
  --output case/reference/switchboard.step hardware/switchboard.kicad_pcb
```

STEP and STL references were generated in `case/reference/` on 2026-11-15 for the FFC revision; this folder is ignored by Git because the files can be regenerated. Use STEP for FreeCAD modeling, and STL only when a mesh is needed. To regenerate STL, use the same command with `export stl` and a `.stl` output extension. Exported XY bounds match the saved profiles; STEP file structure contains PCB/component solids and the STL files contain nonempty triangle geometry. These checks do not establish complete model dimensions or successful import into the existing FreeCAD document. Save any current editor changes before exporting. Inspect the export log for missing/invalid component models and measure the resulting STEP; a successful command alone does not establish complete components or correct clearances.

Open the existing `case/case.FCStd` in FreeCAD and use **File → Import** to add each STEP to that document. Preserve the existing case work. Group each PCB and its components together so the complete board can be moved as one reference assembly; keep the case/plate as separate editable CAD geometry. Import the two boards separately and set their assembly placements explicitly; their arbitrary KiCad sheet coordinates do not define their stacked positions. Derive plate centers and mounting bosses from the documented datums or imported geometry, then check component collision, cable service space and floating travel. Re-export/reimport when PCB geometry changes; plain STEP import is a snapshot, not an automatic KiCad link. A dedicated KiCad StepUp integration is optional and is not required for this workflow.

Model limits: the current XIAO STEP is an older Sense/XIAO placeholder, **not a dimensionally verified Plus model**. The C&K switch STEP was converted from a faceted model. The local socket STEP describes the hot-swap socket, **not the mechanical switch, plate or keycap**. Include accurate selected switch/keycap models before defining vertical clearances. The supplier FFC drawing is in `docs/datasheets/`, and its land pattern is now on both boards. The FFC STEP is a project-generated closed-envelope placeholder, not supplier CAD or an open-latch model. Standard component models depend on the installed KiCad 10 3D library; controller models additionally reference personal files documented in [WORKFLOW.md](WORKFLOW.md#models). Check every missing or substituted model.

### CAD decisions still open

Establish controller placement relative to the switch grid; vertical board separation; selected battery and lead routing; exact switch/keycap heights; plate and gasket thickness/travel; USB/power actuator apertures; FFC cable orientation/length and latch/insertion clearance; antenna clearance to aluminum/battery/upper PCB; case wall/boss dimensions and electrical insulation. The 11.5 × 31 × 3.8 mm battery remains an example, not a purchased/validated pack. Preserve the floating plate arrangement and three separate controller mounting points. Do not treat this handoff or a placeholder STEP as a fabrication release.

Reference documentation: [KiCad 10 3D export](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html), [FreeCAD importing geometry](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Std_Import.md).

Saved-board SHA-256 at measurement:

- Controller: `fe334634956c1ecd1bd339d22f7ed7beefcef4a83a1d0d6394d211e2470467b3`
- Switchboard: `976bf0efd4c458b076f8b9b3259172113661b71a37ffd5f5f88c6c4636ad2c28`

## Final FFC revision checks — 2026-11-15

Both board editors were updated directly through live IPC; no offline PCB candidate was promoted. Pin-to-net maps were compared before/after and are identical on both boards. Switch centers, all non-J1 pad sizes/drills, controller mounting holes, battery window and antenna keepout were preserved. D5 placement and component reference text were adjusted for clearance; `vibekbd v1` remains on both front silkscreens. Existing rule settings and exclusions were retained.

- [Controller DRC/parity](validation/2026-11-15-controller-ffc-drc.json): zero violations, unconnected items and parity issues; [ERC](validation/2026-11-15-controller-ffc-erc.json): zero violations.
- [Switchboard DRC/parity](validation/2026-11-15-switchboard-ffc-drc.json): zero violations, unconnected items and parity issues; [ERC](validation/2026-11-15-switchboard-ffc-erc.json): zero violations.
- Both bottom GND fills form one connected outline. Socket PTH annular rings remain 0.20 mm; the switchboard's closest drill edges remain 0.464806 mm. FFC signal-land copper gap is 0.20 mm.

Controller routing is 78 segments and 10 vias; battery nets retain 0.5 mm traces. Controller 3V3 uses 0.2 mm routing to the fine-pitch connector; the switchboard retains its local 0.3 mm decoupling links. The controller's battery/module ground stitches were preserved/restored. STEP/STL files in `case/reference/` were regenerated for both boards; the existing FreeCAD case document was not modified. These are prototype checks, not a manufacturing release: castellations, exact cable contact orientation, battery selection, case/antenna clearance, latch access and hardware/ZMK operation remain to be validated.
