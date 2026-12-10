# Firmware

ZMK for XIAO nRF52840 Plus, six keys and a 74HC595 matrix. The target is
`xiao_ble//zmk`; the Plus uses the common D0–D10 mapping.

## Build

Install Docker/Compose and Task, start the Docker engine, then run:

```sh
task build
```

The official ZMK build image is pinned by digest. `config/west.yml` pins ZMK,
Zephyr and required modules, including Studio dependencies. The first build
needs network access and several GB; later builds reuse dependencies/compiled
output. No compiler or Python packages are installed on the host. The one-off
container exits after building; Docker need not keep a builder container running.

Only `.build/` is mounted writable. Configuration and the Zephyr module are
read-only; generated sources, dependencies and outputs are ignored by Git.

| Output under `firmware/.build/` | Use |
| --- | --- |
| `artifacts/vibekbd-v1.uf2` | Flashable application |
| `artifacts/vibekbd-v1.elf` | Debug symbols |
| `artifacts/SHA256SUMS` | UF2 checksum |
| `manifest-frozen.yml` | Resolved dependency revisions |
| `build/vibekbd/zephyr/.config`, `zephyr.dts` | Resolved configuration/pin mapping |

`task firmware:shell` opens a temporary diagnostic shell.

## Flash

1. Connect the XIAO using a **USB data cable**; the battery switch may be OFF.
2. Double-press reset to mount its UF2 bootloader drive.
3. Run `task flash`. It builds, checks the UF2 family/application address range
   and copies it to exactly one identified XIAO nRF52840 bootloader drive.
4. The drive disappears on reboot. Check keyboard enumeration and key operation.

For a check without writing, run `python3 firmware/flash.py --dry-run`.
Alternatively, copy the built UF2 onto the bootloader drive manually.
Flashing the application normally preserves pairings and saved settings; it does
not prove the application booted or identify the physical module as Plus.

## Keys and Studio

```text
Q  W  E
A  S  Fn
```

Fn+Q/W/E selects Bluetooth profiles 0/1/2; Fn+A clears the selected bond.
Fn+S selects USB output and unlocks [ZMK Studio](https://zmk.studio/).
Use a USB data cable and select the Studio serial port. Preserve Fn and unlock
bindings when editing. Studio's saved keymap overrides compiled bindings;
use **Restore Stock Settings** to return to the compiled keymap.

USB is preferred when its HID connection is ready; otherwise output falls back
to the connected Bluetooth profile. Bluetooth remains enabled for fallback.
To pair again, forget the device on the host **and** clear its selected keyboard
profile. Clearing one profile leaves the others intact.

The advertised name is `vibekbd XXXXXXXX`, derived from the low 32 bits of the
factory device ID. It is stable across reflashes; hosts can display a stale
cached name even while advertisements contain the new one.

## Hardware and validation

[The design spec](../docs/DESIGN.md#board-interface) defines the MCU/matrix and
current cable mapping. SPI is 200 kHz, COL2ROW, active-high rows with pull-downs;
matrix init priority is 80, after SPI/595 initialization. Battery reporting is
enabled; deep sleep is disabled. Percentage is a voltage estimate, with actual
module-divider calibration still to verify. Charging requires the physical
battery switch ON; USB operation does not.

The build, UF2 validation, prototype flashing and USB Studio handshake have
passed. The corrected switchboard, battery-only operation/charging, runtime and
radio range still need physical validation. Upstream's KSCAN deprecation warning
remains unsuppressed. Run helper tests with
`python3 -m unittest discover -s firmware/tests -v`.

[ZMK Studio](https://zmk.dev/docs/features/studio) ·
[Bluetooth controls](https://zmk.dev/docs/keymaps/behaviors/bluetooth) ·
[Seeed board documentation](https://wiki.seeedstudio.com/XIAO_BLE/)
