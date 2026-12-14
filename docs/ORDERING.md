# JLCPCB ordering

Save both projects and run `task pcb:export`. Upload these ZIPs as **separate designs**:

- `build/jlcpcb/controller-gerbers.zip`
- `build/jlcpcb/switchboard-gerbers.zip`

Each ZIP contains nine Gerbers and separate PTH/NPTH drills. For factory
assembly, also upload the matching `<board>-bom.csv` and `<board>-cpl.csv`
from `build/jlcpcb/assembly/`. BOM quantities are per board; choose the order
quantity in JLC's form. Do not upload individual cached layers or reports.
Buy the [controller V2 socket strips, round pins and BAT+ spring contact](FABRICATION.md#controller-v2-pin-buying-list)
separately for hand assembly.

The current switchboard requires the [same-face FFC mapping](DESIGN.md#board-interface),
not the earlier manufactured board's pinout. The exporter checks this mapping.

## Order settings

| Setting | Controller | Switchboard |
| --- | --- | --- |
| Finished dimensions | 58 × 35 mm | 57.15 × 38.10 mm |
| Material / layers / thickness | FR-4 TG135 / 2 / 1.6 mm | Same |
| Copper | 1 oz | 1 oz |
| Finish | Lead-free HASL budget quote; ENIG if assembly review requires | Same |
| Mask / silk | Black or green / white | Same |
| Vias | Tented, 0.3 mm minimum drill | Same |
| Outline tolerance | ±0.2 mm | ±0.2 mm |
| Castellations / edge plating / gold fingers / blind slots | No | No |
| Electrical test / production-file confirmation | Yes / Yes | Yes / Yes |
| Target PCBA / side | Economic / top | Economic / bottom |
| Factory placements | J1, J2, SW1 | J1, U1, C1, D1–D6 |
| Parts selection / placement confirmation | By customer / Yes | Same |

JLC may require rails/tooling; preserve the finished dimensions and choose
rail removal if rails would otherwise remain on the delivered boards.
Check HASL acceptance for the 0.5 mm FFC connector. See [selected parts](FABRICATION.md).

## Final review

Review the processed outline and plated/non-plated holes, including the
controller socket rows and BAT+ contact. Check every
assembly placement against pads: FFC contact row/mouth/tabs, Molex polarity,
switch orientation, SOIC pin 1 and diode cathodes. CPL uses native KiCad
rotations and footprint origins; the FFC origin is the signal-row center, not
the body center. Verify any JLC library/pickup offset rather than guessing it.
Do not mirror the bottom CPL again. Stencil paste excludes the hand-installed
XIAO and sockets. They must also remain excluded from factory placement.

Local checks cover DRC/ERC, connectivity/parity, file sets, profiles/drills,
BOM/CPL membership and ZIP integrity. They do not replace CAM, placement or
physical prototype review. No upload or order is automated.
