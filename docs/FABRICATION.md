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
| Controller U1 | 1 | Seeed XIAO nRF52840 Plus, non-Sense | — | Plug into sockets |
| Controller U1 sockets | 2 | Mill-Max 315-41-107-41-003000, 1×7 | — | Hand solder on carrier |
| XIAO header pins | 14 | Mill-Max 3320-0-00-15-00-00-03-0, Ø0.508 × 6.35 mm round | — | Hand solder on XIAO |
| Controller U1.28 | 1 | Mill-Max 0926-1-15-20-75-14-11-0 BAT+ spring contact | — | Hand solder on carrier |
| MX1–MX6 sockets | 6 | Genuine Kailh CPG151101S11 | — | Hand solder |

Factory total: **12 placements**, 3 controller top / 9 switchboard bottom.
Recheck stock and assembly support when ordering; these are selected parts,
not reserved inventory. Do not substitute a 5 V HCT register for the HC part.
BT_REF1 and mounting holes are not factory components.

## Controller V2 pin buying list

| Buy for one build | Mill-Max part number | Supplier |
| ---: | --- | --- |
| 2 | `315-41-107-41-003000` low-profile 7-position socket strip, 2.54 mm pitch | [DigiKey](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/315-41-107-41-003000/7740558) |
| 20 | `3320-0-00-15-00-00-03-0` round solder pin, Ø0.508 × 6.35 mm | [DigiKey Sweden](https://www.digikey.se/sv/products/detail/mill-max-manufacturing-corp/3320-0-00-15-00-00-03-0/4147392) |
| 2 | `0926-1-15-20-75-14-11-0` through-hole BAT+ spring contact | [DigiKey](https://www.digikey.ca/en/products/detail/mill-max-manufacturing-corp/0926-1-15-20-75-14-11-0/2784012) |

Fit 14 round pins and one BAT+ spring contact. The suggested purchase includes
six spare round pins and one spare spring contact. Battery ground goes through
socket pin U1.13.

The `315-41-107-41-003000` is the purchasing choice. The original
`315-13-107-41-003000` used for the CAD model is the same series, pin count
and geometry with different plating. Keep the `-003000` low-profile version
for the designed stack height. The socket accepts round leads
Ø0.381–0.559 mm. [Mill-Max socket drawings and plating codes](https://www.mill-max.com/sites/default/files/external/catalog/2018-07/029-087.pdf#page=46)

## Other purchases

- One protected EEMB LP401730 150 mAh pack, finished 32 × 17.5 × 4.3 mm,
  with Molex 51021-0200 lead; [selected listing](https://www.amazon.se/dp/B08HH2VLZ7/).
- One 10-conductor, 0.5 mm-pitch, same-face FFC, provisionally 50 mm long,
  nominal 0.3 mm contact-end thickness; verify its installed mapping.
- Six full-height MX Brown switches and six 1u MX-stem keycaps. Exact purchase
  SKUs remain unselected; CAD uses Gateron G Pro and DSA reference models.
- Battery-safe removable adhesive and a USB-C data cable.
- Seven M2×4 screws and seven CNC Kitchen M2×3 heat-set inserts, four
  3M SJ5402 feet (Ø7.9 × 2.2 mm), and one 90 × 130 × 2 mm PORON sheet
  (MaxCustom MC-10197). Cut eight 8 × 6 mm primary pads; grade/backing and
  actual compression need checking. Do not buy the superseded joint spacers.

Have a fine-tip iron, flux, solder, tweezers and multimeter. No home reflow
is planned. Printed parts and fit limits are in the [case guide](../case/README.md).

## Assembly

1. Inspect factory placements, diode cathodes, SOIC pin 1, connectors and bridges.
2. Hand solder the two sockets to the carrier and the spring contact to
   U1.28 from the solder side. Align the round pins in a socket fixture, then
   solder them from the top of the XIAO. Confirm engagement depth and preserve
   the 2.48 mm nominal gap between the carrier top and XIAO underside.
3. Seat the module squarely. Check that the plunger centers on the Plus BAT+
   pad, compresses freely and stays clear of adjacent pads. With USB and the
   battery disconnected, confirm contact from the spring pin to the module,
   ground via side pin 13, and isolation between BAT_SWITCHED and GND.
   The spring contact is on BAT_SWITCHED downstream of SW1.
4. Hand-solder the six sockets on the switchboard bottom. Fit switches into
   the plate/sockets and push on the keycaps.
5. With USB and battery disconnected, check shorts and cable continuity,
   especially controller J1.9 → switchboard J1.2 (3V3) and both grounds.
   Use a loose cable loop without sharp creases or case pressure.
6. Check actual battery polarity against J2.1 positive / J2.2 GND before plugging
   it in. Confirm the power path and charging current on first battery use.
7. Fit the controller only after the V2 case clears the raised USB port and
   underside solder tails. Check module retention and USB insertion, then
   switch clips, screw engagement and cable access. Seat the plate between
   the four lower and four upper pads. Lower the shell over the chassis and
   fit the button through its rear opening. Check button travel and USB fit.
8. Install four M2×4 screws from underneath. Check the actual rounded heads
   against the Ø4.6 × 1.6 mm recesses. The modeled Ø3.8 × 1.3 mm heads leave
   0.3 mm beneath the feet. After testing, center each adhesive foot over a
   screw. Remove the feet to access the screws for service.

With components up and USB/switch edge at the top: **left OFF, right ON**.
USB works with the switch OFF; battery operation and charging require ON.

## Manufacturing constraints

Both boards: 2-layer FR-4, 1.6 mm, 1 oz. No carrier castellations or edge plating.
Preserve the 3.4 mm socket copper around 3.0 mm plated holes (0.20 mm rings),
0.7/0.3 mm vias, antenna exclusion and connected bottom GND plane. Battery
tracks are 0.5 mm; signals/fine-pitch power escapes are 0.2 mm. Do not change
these assumptions when choosing a thicker copper stackup.

The V2 controller has one closed outer outline and plated holes for the socket
rows and spring contact. Their coordinates and the case interface are in
[the design spec](DESIGN.md#pcb-geometry-and-cad-reference). The socket and
spring contact were used together on the published
[Zaphod ECBrox prototype](https://gitlab.com/lpgalaxy/zaphod-ecbrox);
confirm their fit and contact compression on VibeKbd V2.

The controller retains its intentional V1 U1 library-mismatch exclusion. V2
uses the local socketed library. Inherited
disabled checks are `missing_courtyard`, `track_not_centered_on_via`,
`tuning_profile_track_geometries`, `footprint_filters_mismatch` and
`footprint_type_mismatch`. Passing configured DRC is not approval of physical
fit or manufacture. Review CAM and assembly placement as described in
[ordering instructions](ORDERING.md).
