# Design specifications

Six full-height MX keys in a 3 × 2 matrix, with a XIAO nRF52840 Plus controller,
a separate 74HC595 switchboard, USB/Bluetooth ZMK firmware and a printed case.
The switchboard floats with the switch plate on foam; the controller is fixed.

## Board interface

The active projects are `pcb/controller/` and `pcb/switchboard/`. Both use
XUNPU FPC-0.5FX-10PWBH10 connectors: 10 contacts, 0.5 mm pitch, bottom contact,
nominal 0.3 mm cable-end thickness. The selected cable is **same-face (Type A)**,
provisionally 50 mm long. Its measured installed mapping is controller pin N
to switchboard pin 11−N. Check continuity with USB and battery disconnected.

| Signal | Controller J1 | Switchboard J1 | XIAO / destination |
| --- | ---: | ---: | --- |
| GND | 1 | 10 | Ground |
| SR_LATCH | 2 | 9 | D7 / pad 8 → 595 RCLK / pin 12 |
| SR_CLK | 3 | 8 | D8 / pad 9 → 595 SRCLK / pin 11 |
| SR_DATA | 4 | 7 | D10 / pad 11 → 595 SER / pin 14 |
| ROW3 | 5 | 6 | D3 / pad 4; unused on switchboard |
| ROW2 | 6 | 5 | D2 / pad 3; unused on switchboard |
| ROW1 | 7 | 4 | D1 / pad 2 |
| ROW0 | 8 | 3 | D0 / pad 1 |
| 3V3 | 9 | 2 | XIAO 3V3 / pad 12 |
| GND | 10 | 1 | Ground |

**Earlier manufactured switchboards use an opposite-face (Type B), pin-N-to-pin-N
cable arrangement. They are not interchangeable with this mapping.**

QA/QB/QC drive columns 0/1/2. Each key has a diode with its cathode toward the
row. ZMK uses COL2ROW, active-high rows with pull-downs and 200 kHz SPI.
595 OE is grounded, SRCLR is tied to 3V3; spare outputs are unused.

## Power and battery

Power path: J2.1 → BAT_POS → SW1.2 → SW1.1 → BAT_SWITCHED → U1.28.
J2.2 is GND; SW1.3 is unused. J2 is Molex 532610271 PicoBlade, mating with
51021-0200. Verify the actual pack's polarity: header pin 1 is positive.

With components facing up and the USB/switch edge at the top, **left is OFF,
right is ON**. OFF disconnects the battery; USB still powers the keyboard.
Charging requires ON. No additional charger/regulator is fitted to the carrier.

Selected pack: protected EEMB LP401730, 3.7 V nominal, 150 mAh, finished body
**32 × 17.5 × 4.3 mm**, excluding leads/plug. The KiCad model is a plain envelope.
Its provisional bay is 20 × 35 × 6.5 mm plus cable access; measure the actual pack.
The [cell specification](https://eemb.oss-accelerate.aliyuncs.com/uploads/20230309/202fb8205636483684d73d1caac2e13b.pdf)
lists a 150 mA maximum charge current. Seeed documents 50/100 mA modes, but
actual module revision, bootloader state and charging current need checking.
No firmware charger-current override is configured. Runtime is not measured.

Controller V2 uses two 1×7 socket strips for the XIAO's standard 2.54 mm rows
and one through-hole spring contact (U1.28) centered on the Plus module's
underside BAT+ pad. Side pin U1.13 supplies ground through the socket.
The solder-access window and battery jumpers are gone. Only the standard
header pins and BAT+ appear on the carrier's socketed U1 symbol and footprint.
See [assembly instructions](FABRICATION.md#assembly).

## PCB geometry and CAD reference

All dimensions are mm. Origins below are top-left outer-outline corners in KiCad;
local X points right and local Y down. Map `(x, y)` to `(x, -y)` for CAD Y-up.
Outer sizes follow Edge.Cuts centerlines; do not add the drawing stroke.

| Board | KiCad origin | Outer size | Thickness | Corners |
| --- | --- | --- | --- | --- |
| Controller | (123.600, 67.000) | 58.000 × 35.000 | 1.600 | R1 |
| Switchboard | (96.915, 54.700) | 57.150 × 38.100 | 1.600 | R1 |

Controller mounting holes are 2.2 mm NPTH: H1 (3.2, 3.4), H2 (34.8, 10.5),
H3 (3.2, 31.8), relative to its origin.

| Controller item | Local anchor X/Y | KiCad rotation / side |
| --- | --- | --- |
| XIAO U1 | 16.5665 / 10.755 | 90° / front |
| Power switch SW1 | 32.600 / 2.650 | 180° / front |
| FFC J1 | 18.600 / 27.100 | 0° / front |
| Battery header J2 | 31.600 / 21.575 | 90° / front |
| Battery reference | 48.000 / 17.500 | 0° / front |

Anchors are footprint origins, not necessarily body centers. Preserve model
transforms when importing populated STEP; verify the PCB-surface Z datum.

Controller V2 socket centers are local X8.9465 and X24.1865, at
Y3.135 through Y18.375 on 2.54 mm pitch. The Ø2.00 mm plated BAT+ contact
hole is centered at (15.572512, 16.272823). The board outline, mounting holes
and the module's XY anchor are retained.

The design target for the XIAO underside is **2.48 mm above the carrier top
surface**, giving about 0.70 mm of nominal BAT+ spring compression. Measure
the actual assembled gap and tip alignment. For the case revision, relocate
the USB-C opening from the measured module height, provide a module seat and
retainer that resist USB insertion and spring force, and relieve the liner
around socket tails and the spring contact below the carrier. The current case
was designed for the earlier controller.

The separate F.Cu/B.Cu antenna exclusion is local X9.200..25.900,
Y19.800..22.500. Preserve it and the connected bottom GND plane. This does not
establish RF clearance to the upper PCB, case, battery foil or fasteners.

Switch centers are local X9.525/28.575/47.625 and Y9.525/28.575: **19.05 pitch**.
The switchboard has no mounting holes. Its J1 anchor is (28.575,33.150), 180°,
on the bottom; sockets and electronics also mount on the bottom.

## Printed case

[case/case.FCStd](../case/case.FCStd) is the source of truth. The controller and
battery stay level; the plate, switchboard and key assembly tilt 4° rear-high.
The plate has 12 mm tabs, 14 mm switch openings, a 1.7 mm main thickness and
1.6 mm switch-clip rims. The case uses native editable FreeCAD features.

The upper shell has a 1.75 mm main wall and a 7.05 mm flat bezel around the
square-cornered opening. At rest the modeled keycap skirts sit 1.0 mm below
the flat bezel and 0.2 mm above the lower edge of the inner bevel, measured
normal to the plate. Preserve this recess when adjusting the case height.
The lower chassis carries the controller, USB guide,
power button track and four separate lower gasket supports. The outer wall
extends 0.3 mm below the floor. Both adjacent walls support each insert mount
along its full height. The four screws have 2 mm nominal engagement through
the chassis.

The case uses seven M2×4 screws, seven CNC Kitchen M2×3 inserts and four
feet. Eight 8 × 6 × 2 mm foam pads are modeled at 1.5 mm installed thickness.
There are no separate case-joint foam pads or nylon spacers. A removable bottom
liner needs relief around solder, wires and posts.

Known CAD issue: foam references overhang the plate tabs by 0.25 mm; case support
is 48 mm² per pad but plate contact is 46 mm². Correction and physical fit remain
pending. See [case printing/export instructions](../case/README.md).

## Validation limits

Controller V2 passes configured DRC, connectivity, schematic parity and ERC.
The earlier prototype verified USB and Studio communication. Controller V2
seating, spring contact, USB fit, battery-only operation/charging, the corrected
switchboard, foam fit and RF range still need physical validation. Battery
reporting is a voltage estimate with unverified
module divider calibration. The XIAO model is an older placeholder, the switch
model is faceted, and the FFC model has no opening-latch motion.
