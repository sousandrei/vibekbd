# Embedded enclosure references

The editable enclosure is `case.FCStd`. Its imported reference geometry is
embedded; the original downloads are not needed to open it and are not tracked.
Reference models support assembly visualization and are not dimensional guarantees.

| Reference | Source / provenance |
| --- | --- |
| DSA 1u keycap | [anhthang/dsa-keycap](https://github.com/anhthang/dsa-keycap), revision `efc08d0a025057ede925347e8b07d85971778f2b`, `DSA 1u.step`; MIT notice in [LICENSES.txt](LICENSES.txt) |
| Full-height MX-compatible switch | Gateron G PRO 3.0 `KS-9E10B055NN-Y51.stp`, downloaded 2026-11-15 from the [official CAD index](https://www.gateron.com/pages/3d); source record says redistribution terms have not been verified |
| Controller and switch PCB assemblies | Generated from this repository's KiCad sources and embedded in the assembly; local STEP imports are regenerated inputs |
| PCB component models | See [pcb/models/SOURCES.txt](../pcb/models/SOURCES.txt) and the model dependencies in [WORKFLOW.md](../docs/WORKFLOW.md) |
| Battery and FFC envelopes | Provisional visualization/clearance references; they do not establish pack polarity, RF performance or bend-life limits |

The selected physical switch brand/model was not fully confirmed during the
plate-fit review. The switch reference is not official Cherry CAD. Before making
embedded third-party models available publicly, resolve their recorded provenance
and redistribution status; keeping the downloads ignored does not remove embedded
geometry from the FreeCAD file.
