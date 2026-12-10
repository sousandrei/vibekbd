# vibekbd v1 - JLCPCB file package

Generate with `task pcb:export`; outputs are in `build/jlcpcb/`.
PCB sources are in `pcb/controller/` and `pcb/switchboard/`.

CURRENT BOARD REVISION - 2026-12-10
The active switchboard at pcb/switchboard/ contains the same-face (Type A)
FFC correction, previously called switchboard-v2. The original manufactured
opposite-face-cable design is local-only in pcb/archive/switchboard-v1/.
The export task always selects the canonical controller and switchboard;
archives are not exported. Controller J1 pin N maps to switchboard pin 11-N:
  GND: controller 1/10 -> switchboard 10/1
  3V3: controller 9 -> switchboard 2
  ROW0/ROW1: controller 8/7 -> switchboard 3/4
  SR_DATA/SR_CLK/SR_LATCH: controller 4/3/2 -> switchboard 7/8/9
Use the matching same-face cable and verify continuity with power removed.
Do not treat the original board/cable combination as interchangeable.

Two separate PCB designs/orders. Quantities in the BOM/CPL are per PCB.
Choose the PCB/assembly batch quantity in the order; it is not fixed here.

For PCB fabrication, upload these two ZIPs as separate designs:
  build/jlcpcb/controller-gerbers.zip
  build/jlcpcb/switchboard-gerbers.zip
Each ZIP contains nine Gerbers plus separate PTH/NPTH drill files.

For JLC component assembly, also upload the matching files from:
  build/jlcpcb/assembly/<board>-bom.csv
  build/jlcpcb/assembly/<board>-cpl.csv
Keep BOM/CPL outside the fabrication ZIP. They are not needed for bare PCBs.
Raw layers, drawings, reports and hashes are kept only in .cache/jlcpcb/;
there is no need to upload those individual files.

PCB settings for both designs:
  Rigid FR-4, 2 copper layers, 1.6 mm finished thickness, 1 oz outer copper.
  Budget prototype quote: lead-free HASL, black or green mask, white silk.
  Check acceptance of HASL for the 0.5 mm-pitch FFC assembly; ENIG remains
  an optional flatter finish if required by JLC's assembly review.
  Castellated holes: NO on BOTH boards. Edge plating: NO. Gold fingers: NO.
  Confirm production file: YES; inspect the processed outline/window/drills.
  Do not choose 2 oz without rechecking socket annular rings/other clearances.
  No impedance control specified; no blind/buried vias.
  Gerbers: RS-274X, Protel extensions, metric 4.6; separate metric decimal
  Excellon PTH and NPTH drills; unmirrored manufacturing layers.
  Origin is each board's bottom-left outline corner. CPL uses X right/Y up,
  mm; bottom X is NOT negated. All fabrication files share this origin.

CONTROLLER
  58 x 35 mm, rounded outer corners R1 mm.
  Assemble TOP only: J1 C5343257, J2 C177225, SW1 C221660 (3 placements).
  DO NOT assemble U1 (XIAO), H1-H3 or BT_REF1.
  U1 is manually soldered. Its underside battery contacts connect using TWO
  short insulated wires to the carrier's bottom-side B+ and GND solder lands.
  H1-H3 are holes; BT_REF1 is a drawing/model, not a purchased PCB part.

  ORDINARY INTERNAL ROUTED WINDOW - NO PLATING:
  5 x 3.872823 mm overall, R0.5 internal corners. No drills intersect it.
  Package coordinates: X14.07..19.07, Y15.727177..19.6 mm.
  Two B.Cu-only solder lands, 1.4 x 1.6 mm, no holes and no paste:
    U1 pad 28 B+ = BAT_SWITCHED, at X15.572512 / Y21.0 mm.
    U1 pad 29 GND, at X17.572512 / Y21.0 mm.
  Minimum land-to-window clearance is 0.6 mm; 0.6 mm gap between lands.
  The two old 0.8 mm castellated drills are REMOVED. The current 22 PTH
  drills are ordinary 0.3 mm vias; five NPTH holes remain (mounting/alignment).
  Target single-side Economic assembly. No castellation-driven Standard-PCBA
  requirement remains. Any normal assembly rails/panel needs are for JLC's
  quote review; this package is a single board, not a pre-made panel.
  After tacking XIAO side pads, solder wires through the window to the actual
  module battery contacts. B+ is switched positive, NOT raw BAT_POS. Keep
  insulation intact between joints, avoid the antenna area and prevent the
  case/liner from pressing on wires. Verify continuity/polarity before power.

SWITCHBOARD
  57.15 x 38.10 mm, rounded outer corners R1 mm.
  Assemble BOTTOM only: J1 C5343257, U1 C5947, C1 C49678,
  D1-D6 C81598 (9 placements). Target single-side Economic assembly.
  DO NOT assemble MX1-MX6; six genuine Kailh sockets are hand soldered.
  Preserve project-local socket pads: 3.4 mm copper around 3.0 mm PTH.
  Mechanical switches/keycaps are installed later; not factory PCB parts.

STENCIL / ASSEMBLY REVIEW
  Paste Gerbers include only factory-populated footprints: paste apertures
  on the manually installed XIAO/socket footprints are suppressed in the
  EXPORT COPY only. Copper/mask/silkscreen/holes remain as designed.
  Native KiCad footprint origins and rotations are used in the CPL; no
  guessed JLC library-specific rotations or body-center offsets are applied.
  In JLC's placement preview, check ALL 12 placements against the pads,
  especially FFC contact row/mouth/MP tabs, Molex polarity, slide-switch
  orientation, SOIC pin 1 and diode cathodes. FFC footprint origin is the
  signal-row center, not body center; verify/correct library model alignment
  and any required pickup offset in the assembly preview/engineering review.
  Do not mirror the bottom CPL again. Assembly.svg for switchboard is already
  mirrored for a human looking at the bottom; machine files are unmirrored.

REVIEW STATUS
  Configured DRC, connectivity, schematic parity and ERC are checked by the
  exporter. Original five disabled checks and intentional controller U1
  library-mismatch exclusion remain; no extra rules disabled for this export.
  File set, BOM/CPL membership, coordinates, drill counts and ZIP integrity
  are checked locally. Independent CAM review and JLC's actual assembly
  preview/engineering acceptance are still required before payment/release.
  Battery charging/polarity, RF range and physical prototype behavior remain
  untested. No external design upload, quote request or order was performed.

Sources / current design:
  docs/DESIGN.md and docs/FABRICATION.md in the source repository.
  https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9
  https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad
  https://jlcpcb.com/capabilities/pcb-assembly-capabilities
