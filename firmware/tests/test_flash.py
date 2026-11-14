"""Check target selection and UF2 rejection without touching USB hardware."""
import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('flash', Path(__file__).parents[1] / 'flash.py')
flash = importlib.util.module_from_spec(spec)
spec.loader.exec_module(flash)


class FlashChecks(unittest.TestCase):
    def test_rejects_other_uf2_boards_and_ambiguous_xiaos(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, board in [('other', 'nRF52840-Feather-v1'), ('xiao', 'nRF52840-SeeedXiao-v1')]:
                volume = root / name
                volume.mkdir()
                (volume / 'INFO_UF2.TXT').write_text(f'Board-ID: {board}\n')
            self.assertEqual(flash.find_target([root]), (root / 'xiao').resolve())
            (root / 'second').mkdir()
            (root / 'second/INFO_UF2.TXT').write_text('Board-ID: nRF52840-SeeedXiaoSense-v1\n')
            with self.assertRaises(ValueError):
                flash.find_target([root])

    def test_rejects_missing_bootloader(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                flash.find_target([Path(directory)])

    def test_validates_application_and_rejects_bootloader_or_wrong_family(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'test.uf2'
            data = bytearray(512)
            struct.pack_into('<8I', data, 0, 0x0A324655, 0x9E5D5157, 0x2000, 0x27000, 256, 0, 1, 0xADA52840)
            struct.pack_into('<I', data, 508, 0x0AB16F30)
            path.write_bytes(data)
            flash.validate_firmware(path)
            for address, family in [(0, 0xADA52840), (0x27000, 0xE48BFF56)]:
                struct.pack_into('<I', data, 12, address)
                struct.pack_into('<I', data, 28, family)
                path.write_bytes(data)
                with self.assertRaises(ValueError):
                    flash.validate_firmware(path)


if __name__ == '__main__':
    unittest.main()
