# Parts and assembly

Use the active [board projects](../pcb/README.md) and their matching
[same-face FFC mapping](DESIGN.md#board-interface). Quantities are per keyboard.

## PCB components

| Board / references | Qty | Selected part | JLC part | Install |
| --- | ---: | --- | --- | --- |
| Both J1 connectors | 2 | XUNPU FPC-0.5FX-10PWBH10 | C5343257 | Factory |
| Controller SW1 | 1 | C&K JS102011SAQN | C221660 | Factory, top |
| Controller J2 | 1 | Molex 532610271 | C177225 | Factory, top |
| Switchboard U1 | 1 | Nexperia 74HC595D,118, SOIC-16 | C5947 | Factory, bottom |
| Switchboard D1–D6 | 6 | ST(Semtech) 1N4148W, SOD-123 | C81598 | Factory, bottom |
| Switchboard C1 | 1 | YAGEO CC0805KRX7R9BB104, 100 nF, X7R, 0805 | C49678 | Factory, bottom |
| Controller U1 | 1 | Seeed XIAO nRF52840 Plus, non-Sense | — | Hand solder |
| MX1–MX6 sockets | 6 | Genuine Kailh CPG151101S11 | — | Hand solder |

Factory total: **12 placements**, 3 controller top / 9 switchboard bottom.
Recheck stock and assembly support when ordering; these are selected parts,
not reserved inventory. Do not substitute a 5 V HCT register for the HC part.
BT_REF1 and mounting holes are not factory components.

## Other purchases

- One protected EEMB LP401730 150 mAh pack, finished 32 × 17.5 × 4.3 mm,
  with Molex 51021-0200 lead; [selected listing](https://www.amazon.se/dp/B08HH2VLZ7/).
- One 10-conductor, 0.5 mm-pitch, same-face FFC, provisionally 50 mm long,
  nominal 0.3 mm contact-end thickness; verify its installed mapping.
- Six full-height MX Brown switches and six 1u MX-stem keycaps. Exact purchase
  SKUs remain unselected; CAD uses Gateron G Pro and DSA reference models.
- Short flexible insulated 28–30 AWG wire, battery-safe removable adhesive,
  and a USB-C data cable.
- Seven M2×4 screws and seven CNC Kitchen M2×3 heat-set inserts, four
  3M SJ5402 feet (Ø7.9 × 2.2 mm), and one 90 × 130 × 2 mm PORON sheet
  (MaxCustom MC-10197). Cut eight 8 × 6 mm primary pads; grade/backing and
  actual compression need checking. Do not buy the superseded joint spacers.

Have a fine-tip iron, flux, solder, tweezers and multimeter. No home reflow
is planned. Printed parts and fit limits are in the [case guide](../case/README.md).

## Assembly

1. Inspect factory placements, diode cathodes, SOIC pin 1, connectors and bridges.
2. Tack the XIAO's opposite side pads, confirm alignment, then solder its side
   contacts. **GND pad 13 must connect; underside duplicate GND pad 27 can stay
   unsoldered.** Unused SWD/EN contacts 24–26 need no soldering for operation.
3. Through the ordinary access window, solder short insulated wires between
   module battery contacts and carrier B+ / GND lands. **B+ is BAT_SWITCHED**,
   not raw BAT_POS. Keep bare ends short; inspect isolation and module seating.
4. Hand-solder the six sockets on the switchboard bottom. Fit switches into
   the plate/sockets and push on the keycaps.
5. With USB and battery disconnected, check shorts and cable continuity,
   especially controller J1.9 → switchboard J1.2 (3V3) and both grounds.
   Use a loose cable loop without sharp creases or case pressure.
6. Check actual battery polarity against J2.1 positive / J2.2 GND before plugging
   it in. Confirm the power path and charging current on first battery use.
7. Fit the case inserts, controller, foam and floating plate assembly. Check
   switch clips, button travel, screw engagement, wire/liner clearance and
   cable access before closing; fit feet after access checks.

With components up and USB/switch edge at the top: **left OFF, right ON**.
USB works with the switch OFF; battery operation and charging require ON.

## Manufacturing constraints

Both boards: 2-layer FR-4, 1.6 mm, 1 oz. No carrier castellations or edge plating.
Preserve the 3.4 mm socket copper around 3.0 mm plated holes (0.20 mm rings),
0.7/0.3 mm vias, antenna exclusion and connected bottom GND plane. Battery
tracks are 0.5 mm; signals/fine-pitch power escapes are 0.2 mm. Do not change
these assumptions when choosing a thicker copper stackup.

The controller window is unplated; no pad or drill intersects it. Source geometry
and wire-land coordinates are in [the design spec](DESIGN.md#pcb-geometry-and-cad-reference).

The controller's intentional U1 library-mismatch exclusion remains. Inherited
disabled checks are `missing_courtyard`, `track_not_centered_on_via`,
`tuning_profile_track_geometries`, `footprint_filters_mismatch` and
`footprint_type_mismatch`. Passing configured DRC is not approval of physical
fit or manufacture. Review CAM and assembly placement as described in
[ordering instructions](ORDERING.md).
