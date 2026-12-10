#!/usr/bin/env python3
"""Export the saved printed case using the installed FreeCAD command line.

No MCP session, GUI, external Python packages or source-file writes are needed.
Only a completely validated set replaces the previous generated output.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent
GENERATOR = "vibekbd-case-export"
PACKAGE = "vibekbd-print-parts-stl.zip"
MANIFEST = "export-checks.json"
# Feature IDs are stable even when labels are changed in the model tree.
# Plate geometry is deliberately exported in its flat Body frame.
PARTS = (
    ("top-case", "MachinedTopBody", 176),
    ("bottom-case", "MachinedBottomBody", 0),
    ("switch-plate", "Body", 180),
    ("power-button", "PowerButtonBody", -90),
)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def freecad_command():
    configured = os.environ.get("FREECAD_CMD")
    if configured:
        candidate = shutil.which(configured)
        if candidate:
            return candidate
        raise RuntimeError("FREECAD_CMD does not identify an executable")
    for candidate in ("FreeCADCmd", "freecadcmd",
                      "/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("Install FreeCAD, or set FREECAD_CMD to its command-line executable")


def worker_export(request):
    """Called inside FreeCAD's Python interpreter by a disposable bootstrap."""
    import FreeCAD as App
    import Mesh
    import MeshPart

    stage = Path(request["stage"])
    doc = App.openDocument(request["snapshot"])
    if doc is None:
        raise RuntimeError("FreeCAD could not open the saved source")
    try:
        # Force the actual native history to rebuild instead of trusting caches.
        for _, name, _ in PARTS:
            body = doc.getObject(name)
            if body is None or body.Tip is None:
                raise RuntimeError("Missing printed part or Body tip: " + name)
            for obj in body.Group:
                obj.touch()
        doc.recompute(None, True, True)
        invalid = [o.Name for o in doc.Objects if "Invalid" in o.State]
        if invalid:
            raise RuntimeError("Invalid source features: " + ", ".join(invalid))

        records = []
        for stem, name, angle in PARTS:
            body = doc.getObject(name)
            shape = body.Tip.Shape.copy()
            if shape.isNull() or not shape.isValid() or len(shape.Solids) != 1:
                raise RuntimeError(stem + " is not one valid solid")
            if not math.isfinite(shape.Volume) or shape.Volume <= 0:
                raise RuntimeError(stem + " has invalid volume")
            shape.rotate(App.Vector(), App.Vector(1, 0, 0), angle)
            bounds = shape.BoundBox
            shape.translate(App.Vector(-bounds.XMin, -bounds.YMin, -bounds.ZMin))
            bounds = shape.BoundBox
            mesh = MeshPart.meshFromShape(
                Shape=shape, LinearDeflection=0.02,
                AngularDeflection=0.12, Relative=False,
            )
            path = stage / (stem + ".stl")
            mesh.write(str(path))
            readback = Mesh.Mesh(str(path))
            if readback.CountFacets == 0 or not readback.isSolid():
                raise RuntimeError(stem + " STL is empty or not closed")
            mesh_volume = abs(readback.Volume)
            if (not math.isfinite(mesh_volume) or mesh_volume <= 0
                    or abs(mesh_volume - shape.Volume) > max(0.5, shape.Volume * 0.01)):
                raise RuntimeError(stem + " STL volume differs from its CAD solid")
            records.append({
                "part": stem, "body": name, "tip": body.Tip.Name,
                "rotation_x_degrees": angle, "valid_single_solid": True,
                "closed_stl": True, "triangles": readback.CountFacets,
                "dimensions_mm": [bounds.XLength, bounds.YLength, bounds.ZLength],
                "solid_volume_mm3": shape.Volume, "mesh_volume_mm3": mesh_volume,
                "stl_sha256": sha256(path),
            })

        with ZipFile(stage / PACKAGE, "w", compression=ZIP_DEFLATED) as archive:
            for record in records:
                name = record["part"] + ".stl"
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.external_attr = 0o644 << 16
                archive.writestr(info, (stage / name).read_bytes(), compress_type=ZIP_DEFLATED)
        with ZipFile(stage / PACKAGE) as archive:
            expected = [stem + ".stl" for stem, _, _ in PARTS]
            if archive.namelist() != expected or archive.testzip() is not None:
                raise RuntimeError("STL ZIP membership or CRC validation failed")
            for record in records:
                name = record["part"] + ".stl"
                if hashlib.sha256(archive.read(name)).hexdigest() != record["stl_sha256"]:
                    raise RuntimeError("ZIP content differs from exported STL: " + name)
        files = [stem + ".stl" for stem, _, _ in PARTS] + [PACKAGE]
        manifest = {
            "generator": GENERATOR, "schema_version": 1,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "source": request["source_display"], "source_sha256": request["source_sha256"],
            "freecad_version": list(App.Version()), "units": "mm",
            "status": "prototype; physical print and assembly validation still required",
            "mesh_settings": {"linear_deflection_mm": 0.02, "angular_deflection_rad": 0.12},
            "parts": records, "package": PACKAGE,
            "files": {name: sha256(stage / name) for name in files},
        }
        (stage / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n")
    finally:
        App.closeDocument(doc.Name)


def check_output(output, source):
    """Refuse to replace a source directory or unrelated user files."""
    if output.is_symlink():
        raise RuntimeError("Output must not be a symlink")
    output = output.resolve()
    if source.is_relative_to(output) or ROOT.is_relative_to(output):
        raise RuntimeError("Output must not contain the source or repository")
    for directory in ("case", "pcb", "firmware", "scripts", "docs", ".git"):
        if output.is_relative_to(ROOT / directory):
            raise RuntimeError("Output must be outside source/documentation directories")
    if not output.exists():
        return
    if not output.is_dir():
        raise RuntimeError("Output exists and is not a directory")
    contents = {p.name for p in output.iterdir()}
    if not contents:
        return
    try:
        manifest = json.loads((output / MANIFEST).read_text())
        if manifest["generator"] != GENERATOR:
            raise ValueError("different generator")
        owned = set(manifest["files"]) | {MANIFEST}
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise RuntimeError("Output is not a managed case export; choose an empty directory") from error
    if contents - owned:
        raise RuntimeError("Output contains unrecognized files: " + ", ".join(sorted(contents - owned)))


def publish(stage, output, source):
    check_output(output, source)
    previous = output.with_name(output.name + ".previous")
    if previous.exists():
        raise RuntimeError("Recovery directory exists; inspect it first: " + str(previous))
    if output.exists():
        output.rename(previous)
    try:
        stage.rename(output)
    except BaseException:
        if previous.exists():
            previous.rename(output)
        raise
    if previous.exists():
        shutil.rmtree(previous)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "case/case.FCStd")
    parser.add_argument("--output", type=Path, default=ROOT / "build/case")
    args = parser.parse_args(argv)
    source = args.source.resolve()
    # Check before resolve so a symlink itself is not silently followed.
    output_arg = args.output.absolute()
    try:
        if not source.is_file():
            raise RuntimeError("Saved CAD source not found: " + str(source))
        check_output(output_arg, source)
        output = output_arg.resolve()
        command = freecad_command()
        output.parent.mkdir(parents=True, exist_ok=True)
        cache = ROOT / ".cache/case-export"
        cache.mkdir(parents=True, exist_ok=True)
        lock = output.with_name("." + output.name + ".export.lock")
        try:
            lock_fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as error:
            raise RuntimeError("Export lock exists; check for a running exporter: " + str(lock)) from error
        try:
            with os.fdopen(lock_fd, "w") as lock_file:
                lock_file.write(str(os.getpid()))
            with tempfile.TemporaryDirectory(prefix="job-", dir=cache) as job_name:
                job = Path(job_name)
                source_bytes = source.read_bytes()
                source_hash = hashlib.sha256(source_bytes).hexdigest()
                snapshot = job / "source.FCStd"
                snapshot.write_bytes(source_bytes)
                stage = Path(tempfile.mkdtemp(prefix=".case-stage-", dir=output.parent))
                try:
                    request = {
                        "snapshot": str(snapshot), "stage": str(stage),
                        "source_display": str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else source.name,
                        "source_sha256": source_hash,
                    }
                    request_path = job / "request.json"
                    request_path.write_text(json.dumps(request))
                    result_path = job / "result.json"
                    bootstrap = job / "run.py"
                    bootstrap.write_text(
                        "import json, runpy, traceback\nfrom pathlib import Path\n"
                        "try:\n"
                        "    module = runpy.run_path(" + repr(str(Path(__file__).resolve())) + ")\n"
                        "    module['worker_export'](json.loads(Path(" + repr(str(request_path)) + ").read_text()))\n"
                        "    Path(" + repr(str(result_path)) + ").write_text(json.dumps({'ok': True}))\n"
                        "except BaseException:\n"
                        "    Path(" + repr(str(result_path)) + ").write_text(json.dumps({'ok': False, 'error': traceback.format_exc()}))\n"
                    )
                    process = subprocess.run(
                        [command, "--user-cfg", str(job / "user.cfg"),
                         "--system-cfg", str(job / "system.cfg"), str(bootstrap)],
                        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT, text=True, timeout=300,
                    )
                    result = json.loads(result_path.read_text()) if result_path.exists() else {}
                    if process.returncode or not result.get("ok"):
                        raise RuntimeError(result.get("error") or process.stdout[-6000:]
                                           or "FreeCAD did not complete the export")
                    if sha256(source) != source_hash:
                        raise RuntimeError("Source changed during export; save and retry")
                    publish(stage, output, source)
                finally:
                    if stage.exists():
                        shutil.rmtree(stage)
        finally:
            lock.unlink(missing_ok=True)
        print("Exported four validated STLs: " + str(output / PACKAGE))
        print("Source SHA-256: " + source_hash)
        return 0
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print("Case export failed: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
