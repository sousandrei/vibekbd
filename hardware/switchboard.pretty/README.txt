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
