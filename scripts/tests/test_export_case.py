"""Failure-safety checks for publication; real FreeCAD exports are checked separately."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[1] / "export_case.py"
spec = importlib.util.spec_from_file_location("export_case", MODULE)
export_case = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export_case)


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.source = self.root / "model.FCStd"
        self.source.write_bytes(b"source")
        self.output = self.root / "out"
        self.stage = self.root / "stage"
        self.stage.mkdir()
        (self.stage / "new.stl").write_bytes(b"new")

    def tearDown(self):
        self.tmp.cleanup()

    def managed_previous(self):
        self.output.mkdir()
        (self.output / "old.stl").write_bytes(b"old")
        (self.output / export_case.MANIFEST).write_text(json.dumps({
            "generator": export_case.GENERATOR, "files": {"old.stl": "hash"},
        }))

    def test_refuses_unmanaged_files(self):
        self.output.mkdir()
        user_file = self.output / "keep.txt"
        user_file.write_text("keep")
        with self.assertRaises(RuntimeError):
            export_case.publish(self.stage, self.output, self.source)
        self.assertEqual(user_file.read_text(), "keep")

    def test_refuses_extra_files_in_managed_output(self):
        self.managed_previous()
        (self.output / "print-settings.3mf").write_bytes(b"keep")
        with self.assertRaises(RuntimeError):
            export_case.publish(self.stage, self.output, self.source)
        self.assertTrue((self.output / "old.stl").exists())

    def test_replaces_managed_set_without_stale_files(self):
        self.managed_previous()
        export_case.publish(self.stage, self.output, self.source)
        self.assertEqual(sorted(p.name for p in self.output.iterdir()), ["new.stl"])
        self.assertFalse(self.output.with_name("out.previous").exists())

    def test_restores_previous_output_when_publish_fails(self):
        self.managed_previous()
        original = Path.rename

        def fail_stage(path, target):
            if path == self.stage:
                raise OSError("simulated publication failure")
            return original(path, target)

        with patch.object(Path, "rename", fail_stage):
            with self.assertRaises(OSError):
                export_case.publish(self.stage, self.output, self.source)
        self.assertEqual((self.output / "old.stl").read_bytes(), b"old")
        self.assertTrue(self.stage.exists())

    def test_rejects_source_directory_as_output(self):
        with self.assertRaises(RuntimeError):
            export_case.check_output(self.root, self.source)

    def test_rejects_symlink_output(self):
        target = self.root / "elsewhere"
        target.mkdir()
        self.output.symlink_to(target, target_is_directory=True)
        with self.assertRaises(RuntimeError):
            export_case.check_output(self.output, self.source)


if __name__ == "__main__":
    unittest.main()
