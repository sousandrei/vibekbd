#!/usr/bin/env python3
"""Export the two saved PCBs for JLCPCB without modifying hardware sources.

Run with KiCad's pcbnew Python module (see docs/WORKFLOW.md).
CSV outputs are machine interchange files, not formatted workbooks.
"""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from zipfile import ZipFile, ZIP_DEFLATED

import pcbnew

ROOT = Path(__file__).resolve().parent.parent
PCB = ROOT / "pcb"
CLI = os.environ.get("KICAD_CLI", "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli")
FFC = "FFC_XUNPU_FPC-0.5FX-10PWBH10_1x10_P0.5mm_BottomContact"
# Procurement selections reviewed in docs/FABRICATION.md. No substitutions inferred
# from generic schematic values. Tuple: comment, LCSC code, exact footprint.
PARTS = {
    "controller": {
        "J1": ("XUNPU FPC-0.5FX-10PWBH10", "C5343257", FFC),
        "J2": ("Molex 532610271", "C177225", "Molex_PicoBlade_53261-0271_1x02-1MP_P1.25mm_Horizontal_JLC"),
        "SW1": ("C&K JS102011SAQN", "C221660", "SW_SPDT_CK_JS102011SAQN"),
    },
    "switchboard": {
        "J1": ("XUNPU FPC-0.5FX-10PWBH10", "C5343257", FFC),
        "U1": ("Nexperia 74HC595D,118", "C5947", "SOIC-16_3.9x9.9mm_P1.27mm_JLC"),
        "C1": ("100nF 50V X7R 10% YAGEO CC0805KRX7R9BB104", "C49678", "C_0805_2012Metric_JLC"),
        **{f"D{i}": ("ST(Semtech) 1N4148W", "C81598", "D_SOD-123_JLC") for i in range(1, 7)},
    },
}
OMIT = {
    "controller": {"U1", "H1", "H2", "H3", "BT_REF1"},
    "switchboard": {f"MX{i}" for i in range(1, 7)},
}
# Bottom-left outer outline corner in native KiCad coordinates; Y increases down.
BOARDS = {"controller": (123.6, 102.0, 58.0, 35.0, "top"),
          "switchboard": (96.915, 92.8, 57.15, 38.1, "bottom")}

# Current switchboard compensates for the measured same-face cable reversal.
# Refuse an obsolete pinout rather than silently exporting a different revision.
J1_NETS = {
    "controller": {"1": "GND", "2": "SR_LATCH", "3": "SR_CLK", "4": "SR_DATA",
                   "5": "ROW3", "6": "ROW2", "7": "ROW1", "8": "ROW0", "9": "3V3", "10": "GND"},
    "switchboard": {"1": "GND", "2": "3V3", "3": "ROW0", "4": "ROW1",
                    "7": "SR_DATA", "8": "SR_CLK", "9": "SR_LATCH", "10": "GND"},
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args, log):
    result = subprocess.run([CLI, *map(str, args)], cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with log.open("a") as f:
        f.write("\n$ kicad-cli " + " ".join(map(str, args)) + "\n" + result.stdout)
    if result.returncode:
        raise RuntimeError(f"KiCad command failed ({result.returncode}); see {log}")


def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = ROOT / ".cache" / "jlcpcb" / stamp
    out.mkdir(parents=True, exist_ok=False)
    sources = [PCB / b / (b + ext) for b in BOARDS
               for ext in (".kicad_pcb", ".kicad_sch", ".kicad_pro")]
    original_hashes = {str(p.relative_to(ROOT)): sha(p) for p in sources}
    manifest = {"generated_utc": stamp, "status": "prepared for review; not released or uploaded",
                "source_sha256": original_hashes, "boards": {}}
    log = out / "export.log"

    for name, (ox, oy, width, height, side) in BOARDS.items():
        print(f"Checking and exporting {name}...", flush=True)
        folder = out / name
        fab = folder / "gerbers"
        review = folder / "review"
        fab.mkdir(parents=True)
        review.mkdir()
        source = PCB / name / (name + ".kicad_pcb")
        drc = review / "drc.json"
        erc = review / "erc.json"
        run(["pcb", "drc", "--format", "json", "--schematic-parity", "--refill-zones",
             "--output", drc, source], log)
        run(["sch", "erc", "--format", "json", "--output", erc,
             PCB / name / (name + ".kicad_sch")], log)
        checks = json.loads(drc.read_text())
        counts = {k: len(checks[k]) for k in ("violations", "unconnected_items", "schematic_parity")}
        counts["erc"] = sum(len(s.get("violations", [])) for s in json.loads(erc.read_text())["sheets"])
        if any(counts.values()):
            raise RuntimeError(f"{name} validation failed: {counts}")

        board = pcbnew.LoadBoard(str(source))
        if any(p.GetProperty() == pcbnew.PAD_PROP_CASTELLATED
               for f in board.GetFootprints() for p in f.Pads()):
            raise RuntimeError(f"Unexpected castellated feature on {name}; review manufacturing options")
        fps = {f.GetReference(): f for f in board.GetFootprints()}
        interface = {p.GetNumber(): p.GetNetname().lstrip("/") for p in fps["J1"].Pads()}
        if any(interface.get(pin) != net for pin, net in J1_NETS[name].items()):
            raise RuntimeError(f"Unexpected {name} J1 pinout; check active revision and cable compatibility")
        if set(fps) != set(PARTS[name]) | OMIT[name]:
            raise RuntimeError(f"Review changed component population on {name}: {set(fps)}")
        for ref, (_, _, expected) in PARTS[name].items():
            fp = fps[ref]
            if str(fp.GetFPID().GetLibItemName()) != expected:
                raise RuntimeError(f"Unexpected footprint for {name}/{ref}")
            if fp.GetLayerName() != ("F.Cu" if side == "top" else "B.Cu"):
                raise RuntimeError(f"Unexpected assembly side for {name}/{ref}")
        paste_layer = pcbnew.F_Paste if side == "top" else pcbnew.B_Paste
        expected_paste = sum(pad.GetLayerSet().Contains(paste_layer)
                             for ref in PARTS[name] for pad in fps[ref].Pads())
        bbox = board.GetBoardEdgesBoundingBox()
        if abs(pcbnew.ToMM(bbox.GetWidth()) - width) > .15 or abs(pcbnew.ToMM(bbox.GetHeight()) - height) > .15:
            raise RuntimeError(f"Board outline changed on {name}; review origin and size")

        # Only the export copy gets a common positive-quadrant manufacturing
        # origin and factory-only stencil apertures. Copper/mask/silk stay intact.
        board.GetDesignSettings().SetAuxOrigin(pcbnew.VECTOR2I(pcbnew.FromMM(ox), pcbnew.FromMM(oy)))
        removed_paste_pads = 0
        for ref in OMIT[name]:
            for pad in fps[ref].Pads():
                layers = pad.GetLayerSet()
                if layers.Contains(pcbnew.F_Paste) or layers.Contains(pcbnew.B_Paste):
                    layers.RemoveLayer(pcbnew.F_Paste)
                    layers.RemoveLayer(pcbnew.B_Paste)
                    pad.SetLayerSet(layers)
                    removed_paste_pads += 1
        with tempfile.TemporaryDirectory(prefix="vibekbd-jlc-") as tmp:
            staged = Path(tmp) / source.name
            pcbnew.SaveBoard(str(staged), board)
            # Refill the export copy; do not save/reload over the source PCB.
            run(["pcb", "export", "gerbers", "--output", str(fab) + "/",
                 "--layers", "F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,B.Paste,Edge.Cuts",
                 "--no-x2", "--no-netlist", "--precision", "6", "--use-drill-file-origin",
                 "--check-zones", staged], log)
            run(["pcb", "export", "drill", "--output", str(fab) + "/",
                 "--format", "excellon", "--drill-origin", "plot", "--excellon-units", "mm",
                 "--excellon-zeros-format", "decimal", "--excellon-oval-format", "route",
                 "--excellon-separate-th", staged], log)
            raw = review / "kicad-positions.csv"
            run(["pcb", "export", "pos", "--format", "csv", "--units", "mm",
                 "--use-drill-file-origin", "--output", raw, staged], log)
            with raw.open() as f:
                positions = {r["Ref"]: r for r in csv.DictReader(f)}
            cpl = []
            groups = {}
            for ref, (comment, code, footprint) in sorted(PARTS[name].items()):
                pos = positions[ref]
                x, y = float(pos["PosX"]), float(pos["PosY"])
                if not (0 <= x <= width and 0 <= y <= height and pos["Side"] == side):
                    raise RuntimeError(f"Unexpected placement coordinate: {name}/{ref} {pos}")
                # Native KiCad CSV rotation: no unverified JLC library offsets.
                cpl.append([ref, f"{x:.6f}", f"{y:.6f}", pos["Rot"], side])
                groups.setdefault((comment, footprint, code), []).append(ref)
            write_csv(folder / (name + "-cpl.csv"),
                      ["Designator", "Mid X", "Mid Y", "Rotation", "Layer"], cpl)
            write_csv(folder / (name + "-bom.csv"),
                      ["Comment", "Designator", "Footprint", "LCSC Part #"],
                      [[c, ",".join(refs), fp, code] for (c, fp, code), refs in groups.items()])
            layer = "F" if side == "top" else "B"
            run(["pcb", "export", "svg", "--output", review / "assembly.svg", "--mode-single",
                 "--layers", f"{layer}.Fab,{layer}.Silkscreen,Edge.Cuts", "--page-size-mode", "2",
                 "--exclude-drawing-sheet", *( ["--mirror"] if side == "bottom" else []), staged], log)

        expected_exts = {".gtl", ".gbl", ".gts", ".gbs", ".gto", ".gbo", ".gtp", ".gbp", ".gm1"}
        gerbers = [p for p in fab.iterdir() if p.suffix.lower() in expected_exts]
        drills = list(fab.glob("*.drl"))
        if {p.suffix.lower() for p in gerbers} != expected_exts or len(drills) != 2:
            raise RuntimeError(f"Unexpected fabrication file set on {name}")
        for p in gerbers:
            text = p.read_text()
            if "M02*" not in text or "%FSLAX46Y46*%" not in text or "%MOMM*%" not in text:
                raise RuntimeError(f"Incomplete Gerber: {p}")
        # Independently inspect the emitted profile endpoints, not just KiCad's
        # source bounding box. These profiles contain lines and quarter-arcs.
        profile = (fab / (name + "-Edge_Cuts.gm1")).read_text()
        graph = {}
        previous = None
        for line in profile.splitlines():
            match = re.fullmatch(r"X(-?\d+)Y(-?\d+)(?:I-?\d+J-?\d+)?D0([12])\*", line)
            if not match:
                continue
            point = (int(match[1]), int(match[2]))
            if match[3] == "1":
                if previous is None:
                    raise RuntimeError("Profile draw has no start")
                graph.setdefault(previous, []).append(point)
                graph.setdefault(point, []).append(previous)
            previous = point
        if not graph or any(len(neighbors) != 2 for neighbors in graph.values()):
            raise RuntimeError(f"Open/branched profile in {name}")
        remaining = set(graph)
        contours = 0
        while remaining:
            contours += 1
            pending = [remaining.pop()]
            while pending:
                for neighbor in graph[pending.pop()]:
                    if neighbor in remaining:
                        remaining.remove(neighbor)
                        pending.append(neighbor)
        if contours != 1:
            raise RuntimeError(f"Unexpected outline/cutout count in {name}")
        xs, ys = zip(*graph)
        if (min(xs), min(ys), max(xs), max(ys)) != (0, 0, round(width * 1e6), round(height * 1e6)):
            raise RuntimeError(f"Wrong Gerber origin/profile dimensions for {name}")
        paste_counts = {ext: len(re.findall(r"D03\*", (fab / (name + ext)).read_text()))
                        for ext in ("-F_Paste.gtp", "-B_Paste.gbp")}
        if sum(paste_counts.values()) != expected_paste:
            raise RuntimeError(f"Stencil pad count does not match factory population on {name}")
        drill_hits = {}
        for p in drills:
            text = p.read_text()
            if "METRIC" not in text or "M30" not in text:
                raise RuntimeError(f"Incomplete/nonmetric drill file: {p}")
            drill_hits[p.name] = sum(line.startswith("X") for line in text.splitlines())
        expected_drills = (33, 5) if name == "controller" else (39, 18)
        if (drill_hits[name + "-PTH.drl"], drill_hits[name + "-NPTH.drl"]) != expected_drills:
            raise RuntimeError(f"Drill count changed on {name}; review manufacturing features")
        if name == "controller":
            pth = (fab / "controller-PTH.drl").read_text()
            if "C0.800" in pth or "CastelletedDrill" in pth:
                raise RuntimeError("Obsolete castellated drill tool in controller export")
            module_pads = {pad.GetNumber(): pad for pad in fps["U1"].Pads()}
            socket_pins = {str(pin) for pin in range(1, 15)}
            if set(module_pads) != socket_pins | {"28"}:
                raise RuntimeError("Unexpected socket or battery contact population on controller U1")
            for number, pad in module_pads.items():
                drill_mm = 2.0 if number == "28" else 1.0
                drill = pcbnew.FromMM(drill_mm)
                if (pad.GetAttribute() != pcbnew.PAD_ATTRIB_PTH
                        or pad.GetDrillSize() != pcbnew.VECTOR2I(drill, drill)
                        or not all(pad.GetLayerSet().Contains(layer) for layer in (pcbnew.F_Cu, pcbnew.B_Cu))):
                    raise RuntimeError(f"Unexpected plated hole on controller U1 pad {number}")
            if module_pads["28"].GetNetname() != "/BAT_SWITCHED" or module_pads["13"].GetNetname() != "/GND":
                raise RuntimeError("Incorrect battery contact or socket ground on controller U1")
        zip_path = folder / (name + "-gerbers.zip")
        with ZipFile(zip_path, "w", ZIP_DEFLATED) as z:
            for p in sorted(gerbers + drills):
                z.write(p, p.name)
        with ZipFile(zip_path) as z:
            if z.testzip() is not None or len(z.namelist()) != 11:
                raise RuntimeError(f"Archive validation failed: {zip_path}")
        manifest["boards"][name] = {
            "size_mm": [width, height], "thickness_mm": 1.6, "copper_layers": 2,
            "native_kicad_origin_mm": [ox, oy], "assembly_side": side,
            "factory_placements": len(cpl), "factory_refs": sorted(PARTS[name]),
            "omitted_refs": sorted(OMIT[name]), "checks": counts,
            "manual_install_pads_removed_from_stencil": removed_paste_pads,
            "drill_hits": drill_hits, "closed_profile_contours": contours,
            "factory_stencil_flashes": sum(paste_counts.values()),
            "j1_pinout": interface,
            "cable": "same-face FFC; controller pin N to switchboard pin 11-N",
        }

    if original_hashes != {str(p.relative_to(ROOT)): sha(p) for p in sources}:
        raise RuntimeError("Hardware sources changed during export; regenerate before using this package")
    shutil.copy2(ROOT / "docs" / "ORDERING.md", out / "ORDER_NOTES.txt")
    manifest["file_sha256"] = {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob("*")) if p.is_file()}
    # Publish a small, stable upload folder only after both boards validate.
    # Raw layers, drawings, logs and reports remain in the ignored cache.
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    public = build / "jlcpcb"
    with tempfile.TemporaryDirectory(prefix=".jlcpcb-", dir=build) as tmp:
        delivery = Path(tmp) / "jlcpcb"
        assembly = delivery / "assembly"
        assembly.mkdir(parents=True)
        for name in BOARDS:
            shutil.copy2(out / name / (name + "-gerbers.zip"), delivery)
            for kind in ("bom", "cpl"):
                shutil.copy2(out / name / f"{name}-{kind}.csv", assembly)
        manifest["upload_file_sha256"] = {
            str(p.relative_to(delivery)): sha(p)
            for p in sorted(delivery.rglob("*")) if p.is_file()
        }
        if public.exists():
            public.rename(Path(tmp) / "previous")
        delivery.rename(public)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    for previous in out.parent.iterdir():
        if previous != out and previous.is_dir():
            shutil.rmtree(previous)
    print(f"Upload ZIPs: {public / 'controller-gerbers.zip'}", flush=True)
    print(f"             {public / 'switchboard-gerbers.zip'}", flush=True)
    print(f"Assembly BOM/CPL: {public / 'assembly'}", flush=True)


if __name__ == "__main__":
    main()
