PROJECT-LOCAL SWITCHBOARD FOOTPRINTS

These variants keep the upstream hole positions, pad numbering and model
transforms. Changes for this project:
- MX socket PTH copper diameter: 3.3 -> 3.4 mm around unchanged 3.0 mm holes.
  The resulting 0.20 mm annular ring meets JLCPCB 2-layer / 1 oz capability.
- Silkscreen graphic strokes increased to at least 0.15 mm.
- MX socket model is stored project-locally, avoiding KICAD8_3RD_PARTY.
- C1 drawing geometry matches its source exactly (removed 1 nm rounding drift).

MX socket footprint and STEP source: ebastler/marbastlib, installed PCM copy.
https://github.com/ebastler/marbastlib
Upstream license: CERN-OHL-P-2.0.

Other footprint variants derive from the installed KiCad 10 footprint library:
https://gitlab.com/kicad/libraries/kicad-footprints
KiCad library license: CC-BY-SA-4.0 with KiCad libraries exception.
https://www.kicad.org/libraries/license/

Only this project-local library was modified. Global libraries were unchanged.

Shared FFC entry (controller and switchboard), created 2026-11-15:
FFC_XUNPU_FPC-0.5FX-10PWBH10_1x10_P0.5mm_BottomContact
Constructed from the XUNPU recommended PCB land pattern in the project PDF.
10 signal lands: 0.30 x 0.65 mm, 0.50 mm pitch, span 4.50 mm.
Two MP lands: 0.30 x 1.15 mm; centers x=+/-3.135, y=2.810 mm.
Origin is signal-row center. On the unflipped F.Cu footprint, pin 1 is
x=-2.25, pin 10 x=+2.25, and cable entry faces +Y. This documents our
numbering convention; the supplier drawing does not label contact numbers.
The current board pair uses a same-face Type A cable. Verify controller pin N
to switchboard pin 11-N by continuity before applying power.
The low-detail model is a closed-envelope placeholder, not supplier CAD.
Copper under the body is allowed; latch opening and cable service space are
mechanical assembly clearances, not a verified PCB electrical keepout.

Controller Molex entry, added 2026-11-15:
Molex_PicoBlade_53261-0271_1x02-1MP_P1.25mm_Horizontal_JLC
Derived from the installed KiCad 10 Connector_Molex footprint. All pad
positions/sizes/rounding retained; silk strokes increased 0.12 to 0.15 mm.
Original standard KiCad Molex STEP at unit scale. 2 x 0.8 x 1.6 mm signal
lands at +/-0.625,-2.4; 2 x 2.1 x 3 mm MP lands at +/-3.175,0.5 mm.
Use original KiCad library license above. JLC stock/assembly not yet verified.

Controller V2 XIAO_nRF52840_Plus_Socketed:
Two rows of seven plated Ø1.0 mm holes accept the Mill-Max 315 series sockets.
The Ø2.0 mm plated BAT+ contact hole accepts the 0926 series spring contact.
The outline and model references derive from the embedded controller V1 U1.
The plated holes follow the XIAO Plus headers and the V1 module contact datum.
Assembly dimensions and hardware selections are in docs/DESIGN.md and
docs/FABRICATION.md.
