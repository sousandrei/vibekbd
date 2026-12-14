#!/usr/bin/env python3
"""Build the local V2 connector assembly with FreeCAD's Python."""

import FreeCAD
import Part
from pathlib import Path


LOCAL_MODELS = Path(__file__).resolve().parents[1] / "pcb/models/local"
SOCKET_MODEL = LOCAL_MODELS / "mill-max-315-13-107-41-003000.STEP"
OUTPUT = LOCAL_MODELS / "controller-v2-connector-hardware.step"
PITCH = 2.54
ROW_OFFSET = 7.62
MODULE_GAP = 2.48


def cylinder(diameter, bottom, top, x, y):
    return Part.makeCylinder(
        diameter / 2, top - bottom, FreeCAD.Vector(x, y, bottom)
    )


def main():
    # The supplier STEP has the strip along X and mating direction along +Y.
    # Convert to KiCad model coordinates with Z up and its origin on the carrier.
    socket = Part.read(str(SOCKET_MODEL))
    solids = sorted(socket.Solids, key=lambda solid: solid.Volume)
    if len(solids) != 8:
        raise ValueError(f"Unexpected socket geometry in {SOCKET_MODEL}")
    contacts = sorted((solid.BoundBox for solid in solids[:-1]), key=lambda box: box.Center.x)
    if any(abs(last.Center.x - first.Center.x - PITCH) > 0.01
           for first, last in zip(contacts, contacts[1:])):
        raise ValueError(f"Unexpected contact pitch in {SOCKET_MODEL}")
    first_contact = contacts[0]
    body = solids[-1].BoundBox
    socket.rotate(FreeCAD.Vector(), FreeCAD.Vector(1, 0, 0), 90)
    socket.translate(FreeCAD.Vector(-ROW_OFFSET - first_contact.Center.x,
                                    first_contact.Center.z, -body.YMin))

    hardware = []
    for row in (-ROW_OFFSET, ROW_OFFSET):
        strip = socket.copy()
        strip.translate(FreeCAD.Vector(0, row, 0))
        hardware.append(strip)
        for column in range(-3, 4):
            # Full-length round pins with nominal 2.1 mm socket engagement.
            bottom = -body.YMin - 2.1
            hardware.append(cylinder(0.508, bottom, bottom + 6.35, column * PITCH, row))

    # External envelope of 0926-1 at the nominal working height.
    x, y = -5.517823, 0.993988
    hardware.extend([
        cylinder(1.778, -2.032, 0, x, y),
        cylinder(2.159, 0, 0.254, x, y),
        cylinder(1.626, 0.254, 1.55, x, y),
        cylinder(1.499, 1.55, 1.77, x, y),
        cylinder(1.067, 1.77, MODULE_GAP, x, y),
    ])
    Part.makeCompound(hardware).exportStep(str(OUTPUT))


if __name__ == "__main__":
    main()
