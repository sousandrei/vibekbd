#!/usr/bin/env python3
"""Copy our application UF2 to a mounted XIAO nRF52840 UF2 bootloader."""
import argparse
import os
from pathlib import Path
import re
import shutil
import struct
import sys

FIRMWARE = Path(__file__).resolve().parent / '.build/artifacts/vibekbd-v1.uf2'


def validate_firmware(path):
    data = path.read_bytes()
    if not data or len(data) % 512:
        raise ValueError('Firmware is not a complete UF2 file. Run task build.')
    for offset in range(0, len(data), 512):
        block = data[offset:offset + 512]
        magic0, magic1, flags, address, size, number, count, family = struct.unpack_from('<8I', block)
        if (magic0, magic1) != (0x0A324655, 0x9E5D5157) or struct.unpack_from('<I', block, 508)[0] != 0x0AB16F30:
            raise ValueError('Invalid UF2 block signature.')
        if not flags & 0x2000 or family != 0xADA52840:
            raise ValueError('Firmware is not an nRF52840 UF2.')
        if not 0 < size <= 476 or number != offset // 512 or count != len(data) // 512:
            raise ValueError('Invalid UF2 block sequence or payload size.')
        if address < 0x27000 or address + size > 0xEC000:
            raise ValueError('UF2 writes outside our configured application partition.')
    if struct.unpack_from('<I', data, 12)[0] != 0x27000:
        raise ValueError('Unexpected application start address.')


def is_xiao_bootloader(volume):
    try:
        info = (volume / 'INFO_UF2.TXT').read_text()
    except (OSError, UnicodeError):
        return False
    match = re.search(r'^Board-ID:\s*(.+)$', info, re.MULTILINE | re.IGNORECASE)
    if not match:
        return False
    board_id = re.sub(r'[^a-z0-9]', '', match.group(1).lower())
    return 'xiao' in board_id and 'nrf52840' in board_id


def find_target(roots):
    candidates = []
    for root in roots:
        if root.is_dir():
            candidates.extend(p for p in root.iterdir() if p.is_dir() and is_xiao_bootloader(p))
    candidates = sorted(set(p.resolve() for p in candidates))
    if len(candidates) != 1:
        raise ValueError(f'Found {len(candidates)} XIAO nRF52840 bootloader drives. '
                         'Connect one XIAO with a USB data cable and double-press its reset button, then retry.')
    return candidates[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true', help='Validate firmware and target without copying')
    args = parser.parse_args()
    try:
        validate_firmware(FIRMWARE)
        user = os.environ.get('USER', '')
        roots = [Path('/Volumes')]
        if user:
            roots += [Path('/media') / user, Path('/run/media') / user]
        target = find_target(roots)
        print(f'XIAO bootloader: {target}')
        if args.dry_run:
            print('Checks passed; no firmware copied.')
            return 0
        shutil.copyfile(FIRMWARE, target / 'vibekbd-v1.uf2')
        print('Copied firmware. The XIAO should reboot; verify USB/Bluetooth and key operation.')
        return 0
    except (OSError, ValueError) as error:
        print(f'Flash stopped: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
