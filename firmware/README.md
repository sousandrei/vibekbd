# vibekbd v1 firmware

Prototype ZMK configuration for the six-key (two rows, three columns) PCB. Build validation does not establish that the Plus module, matrix, Bluetooth, battery circuit or sleep/wake behavior works on physical hardware. No device is flashed automatically.

## Requirements and isolation

Use an existing Docker engine with Docker Compose and [Task](https://taskfile.dev/). Both are already installed on this development machine. Start Docker/Colima before running tasks.

The Dockerfile uses the official `zmkfirmware/zmk-dev-arm:4.1-branch` image, pinned by digest. It provides the ARM Zephyr SDK, Python/west, CMake, Ninja and build dependencies; nothing is installed globally on macOS. Our wrapper only copies the build script. ZMK and Zephyr are downloaded from their upstream Git repositories using `config/west.yml`. That manifest pins eight repositories by commit: ZMK, Zephyr, CMSIS, Nordic HAL, Mbed TLS, LVGL, Nanopb and ZMK Studio messages. These provide the firmware, RTOS/build system, ARM core headers, chip drivers and Bluetooth cryptography. LVGL is required for upstream ZMK Kconfig definitions even though no display code is enabled. It is an explicit subset of the resolved upstream manifest for this target, rather than downloading every platform supported by Zephyr. Revisit the subset when adding features or changing ZMK versions.

Only `firmware/.build/` is mounted writable into the build container. `firmware/config/` and `firmware/module/` are mounted read-only at `/workspace/config` and `/vibekbd`; the rest of the repository is not mounted. The shield lives in a Zephyr module (`module/boards/shields/vibekbd/`), not the deprecated `config/boards/` layout. Source dependencies, intermediate files, the resolved manifest and firmware artifacts live under `.build/` and are ignored by Git. Docker keeps the toolchain image in its own cache. The first setup needs network access and several GB; subsequent builds reuse the downloads.

## Commands

Run from the repository root:

```sh
task build           # Set up automatically, then compile
# task firmware:build is an alias for the same command
```

`task build` prepares the Docker wrapper, initializes the workspace if needed and downloads dependencies when the manifest changes or repositories are missing. The first build and builds after a manifest change start clean. Subsequent builds reuse compiled output in `firmware/.build/build/vibekbd` and rebuild only what changed. `task` with no arguments also builds. `task firmware:shell` opens a temporary container for diagnosis.

The build container is one-off: it exits and is removed after completion (`docker compose run --rm`). Artifacts are written directly to the host through the shared `.build/` directory, so no copy-out step or continuously running container is needed. The Docker engine/Colima must run during a build and can be stopped afterward. Cached images and dependencies remain available.

Outputs:

- `firmware/.build/artifacts/vibekbd-v1.uf2`: bootloader firmware file.
- `firmware/.build/artifacts/vibekbd-v1.elf`: ELF for debugging.
- `firmware/.build/artifacts/SHA256SUMS`: UF2 checksum.
- `firmware/.build/build/vibekbd/zephyr/zephyr.dts`: resolved hardware configuration.
- `firmware/.build/build/vibekbd/zephyr/.config`: resolved Kconfig configuration.
- `firmware/.build/manifest-frozen.yml`: exact dependency revisions from setup.

The build target is `xiao_ble//zmk`, the upstream ZMK variant for the XIAO nRF52840. The Plus has no separate target in the selected source revision. Our connected D0–D10 pins use the common XIAO mapping; compatibility with the actual Plus and installed UF2 bootloader still needs a hardware test.

## PCB mapping

The saved controller and switchboard PCB pads were inspected when preparing this configuration. No hardware nets were changed. The active switchboard is now the same-face FFC revision at `pcb/switchboard/`; the cable maps controller pin N to switchboard pin 11−N. The table below numbers the **controller** connector. MCU and shift-register signal assignments are unchanged; see [PCB compatibility notes](../pcb/README.md).

| Signal | Controller J1 pin | XIAO | nRF52840 | Destination |
| --- | --- | --- | --- | --- |
| SR_LATCH | 2 | D7 | P1.12 | 595 RCLK, pin 12 |
| SR_CLK | 3 | D8 | P1.13 | 595 SRCLK, pin 11 |
| SR_DATA | 4 | D10 | P1.15 | 595 SER, pin 14 |
| ROW0 | 8 | D0 | P0.02 | D1–D3 cathodes |
| ROW1 | 7 | D1 | P0.03 | D4–D6 cathodes |

QA/QB/QC (595 package pins 15/1/2) drive COL0/COL1/COL2 and map to shift-register GPIO indices 0/1/2. Rows use active-high inputs with pull-downs and `col2row` diode direction. OE is grounded and SRCLR is tied to 3V3 in hardware. CS uses D7, not the D9 pin shown in ZMK's generic example. SPI mode 0 shifts data on rising clock edges; the active-low CS rises at the end of the transfer to latch the outputs. D9 is the default SPI MISO pin but is not connected to our board interface. ROW2/ROW3 and the remaining 595 outputs are unused in this six-key configuration.

Matrix initialization priority is 80, after the SPI bus and 595 driver (75). Battery reporting is enabled using the XIAO onboard voltage-divider sensor. Deep sleep remains disabled pending power/wake testing. This does not disable the physical charger; its battery compatibility/current still needs separate validation. Interrupt-based matrix scanning remains enabled; runtime power and wake behavior are not measured.

## Test keymap

```text
MX1: Q    MX2: W    MX3: E
MX4: A    MX5: S    MX6: Fn
```

Hold Fn to access the connection controls. Fn+Q, Fn+W and Fn+E select Bluetooth profiles 0, 1 and 2. Fn+A clears the selected Bluetooth pairing. Fn+S restores USB preference with automatic Bluetooth fallback and unlocks ZMK Studio. Fn on its own sends no keystroke.

After a successful build, test USB enumeration and all six key positions first, then simultaneous keypresses, Bluetooth pairing/reconnection and power behavior on hardware. Confirm the Plus bootloader and module revision before flashing; follow the steps below. Do not erase or replace the bootloader as part of normal bring-up.

## Upstream references

- [ZMK container setup](https://zmk.dev/docs/development/local-toolchain/setup/container)
- [74HC595 configuration](https://zmk.dev/docs/hardware-integration/shift-registers)
- [Matrix scan configuration and diode direction](https://zmk.dev/docs/config/kscan)
- [XIAO ZMK board definition at our selected revision](https://github.com/zmkfirmware/zmk/tree/bb2d711d192f3cca83dff69fe1fc5119418a0102/app/boards/seeed/xiao_ble)
- [Seeed XIAO nRF52840 series](https://wiki.seeedstudio.com/XIAO_BLE/)

## Verified build — 2026-11-14

The pinned six-project manifest was downloaded and the firmware build succeeded using the module layout in a fresh native ARM64 Docker container (Zephyr 4.1.0, SDK 0.16.9, GCC 12.2.0, west 1.5.0). Flash usage is **204,412 bytes of 788 KiB**; RAM usage is **52,596 bytes of 256 KiB**. The generated UF2 is **409,088 bytes**, with nRF52840 family ID `0xADA52840` and application start address `0x27000`. Its 799 UF2 block headers and trailers were checked.

The resolved build enables USB, BLE, the 595 GPIO driver and interrupt-based matrix scanning. Driver initialization order is SPI 50 → 595 75 → matrix 80. The resolved devicetree retains the two rows, three shift-register columns and six-position transform described above. Build scripts pass Bash syntax checks and the Compose configuration validates.

One upstream warning remains: Zephyr marks `KSCAN` deprecated, while the selected ZMK matrix driver still uses it. This was not suppressed. The custom shield uses the current module layout and produces no deprecated `config/boards` warning. This historical build report predates the successful prototype flashes and user-confirmed key operation. Studio, charging and current consumption still require live validation.

The single-command `task build` path was verified with automatic setup, and its `task firmware:build` alias was checked for dependency-cache reuse.

## Automatic output and power switch

USB is the default preferred output. When a USB HID connection is ready, keystrokes use USB. Otherwise they use the selected Bluetooth profile if it is connected. Bluetooth remains enabled during USB operation for automatic fallback. Bluetooth profile selection changes the wireless host independently of the output preference.

If a previous firmware saved a Bluetooth preference, press Fn+S once to restore USB preference. Charge-only USB sources and suspended hosts still need physical fallback testing.

The physical switch disconnects the battery path. With the switch OFF, USB can still power the module and keyboard. Without USB and with the switch OFF, the keyboard has no power. Battery charging requires the switch ON.

ZMK Studio uses the pinned Nanopb and Studio message dependencies already present in the local cache. LittleFS, Segger and TinyCrypt remain outside the manifest; this build uses NVS settings and Mbed TLS.

## Battery power and percentage

The carrier connects J2 pin 1 (BAT_POS) through SW1 pins 2→1 to U1 pad 28 (BAT_SWITCHED/B+). J2 pin 2 and U1 pad 29 are GND. The two bottom wire lands must be joined to the XIAO underside battery contacts; mounting the module on its side pads alone does not connect B+. Check the actual pack's connector polarity. The switch must be ON for battery operation and charging; USB can power the module with it OFF.

`CONFIG_ZMK_BATTERY_REPORTING=y` enables the onboard sensor and Bluetooth Battery Service, normally updated every 60 seconds. The selected XIAO board definition uses ADC AIN7/P0.31, an active-low open-drain enable on P0.14 and the upstream 1 MΩ/510 kΩ divider model. No extra carrier ADC wire is required. The percentage is an estimate from voltage, not a measured fuel-gauge capacity; compare it with a multimeter on the actual module. The linked Plus schematic lists a 499 kΩ lower divider resistor, so the exact module revision/resistor values can affect calibration. Charging/USB can also affect the estimate. Battery percentage is reported over Bluetooth; USB HID alone does not expose it through this implementation.

The 2026-12-04 saved controller schematic and PCB agree on the power path and passed configured DRC, unconnected and schematic parity checks (0/0/0). This does not verify physical solder joints, pack polarity, charging current or battery-only runtime. See [ZMK battery reporting](https://zmk.dev/docs/features/battery) and [Seeed board documentation](https://wiki.seeedstudio.com/XIAO_BLE/).

## ZMK Studio and Bluetooth identity

The 2026-12-04 build passed with 228,888 bytes flash and 63,726 bytes RAM; its 458,240-byte UF2 passed validation. It was flashed successfully and a read-only Studio device-info handshake passed over USB. Browser editing/unlock and the advertised Bluetooth name still need live confirmation. A repeat build reused the cache (`ninja: no work to do`).

Studio support is enabled with the `studio-rpc-usb-uart` snippet and a six-key 3×2 physical layout. Connect over a USB data cable, open [ZMK Studio](https://zmk.studio/) in Chrome or Edge, select the keyboard's Studio serial port, and press Fn+S to select USB output and unlock editing. The normal Studio lock and automatic relocking remain enabled. The native Studio app also supports Bluetooth on macOS.

Studio changes are saved on the keyboard. Once edited in Studio, later `.keymap` file changes need **Restore Stock Settings** in Studio to take effect. Preserve an Fn binding and a Studio unlock binding when editing.

The Bluetooth name is `vibekbd XXXXXXXX`: eight uppercase hexadecimal digits from the low 32 bits of the nRF52840 factory DEVICEID, read using Zephyr's HWINFO driver. It is assigned after saved Bluetooth settings load, so old generic names cannot overwrite it at startup. The same firmware image works on all boards and reflashing preserves each board's name. This is a practical distinguishing suffix, not a guarantee against all possible 32-bit collisions. USB retains its product name and hardware serial number. A live macOS scan confirmed that advertisements use `vibekbd 14BE065D` while the cached peripheral name and Nearby Devices list still show `vibekbd v1`. The Mac can retain this stale name even after unpairing; forgetting alone is not guaranteed to refresh its display name. The firmware does not reset Bluetooth identity/bonds to force a cache refresh.

For Bluetooth re-pairing, clear the bond on **both** sides: forget the keyboard in macOS, select its keyboard profile using Fn+Q/W/E (profiles 0/1/2), press Fn+A to clear that selected profile, then pair again. Forgetting only on macOS leaves the keyboard holding the old bond and rejecting a new pairing on that occupied profile. A normal firmware flash preserves saved pairings; it is not a bond reset. Other profiles are unaffected by Fn+A.

References: [Studio setup](https://zmk.dev/docs/features/studio), [Bluetooth controls](https://zmk.dev/docs/keymaps/behaviors/bluetooth).

## Flashing the XIAO

The standard UF2 workflow uses the existing bootloader; no programmer or Arduino installation is needed. The flash helper uses the host's Python 3 standard library.

1. Connect the XIAO nRF52840 Plus using a **USB data cable**. The carrier's battery switch can be OFF while USB powers the module.
2. Quickly press the XIAO's small reset button **twice**. A bootloader drive should appear in Finder, commonly `NRF52BOOT`; the exact volume name can vary.
3. Run `task flash` (alias `task firmware:flash`) from the repository root. It runs the incremental build, checks the UF2 family and application addresses, and finds exactly one mounted drive whose `INFO_UF2.TXT` identifies a XIAO nRF52840. It then copies the UF2 to that drive.
4. The bootloader should reboot into ZMK and the drive should disappear. Verify USB keyboard enumeration and key operation. The switchboard must be connected to test the six switches; a bare XIAO can only test boot/enumeration and Bluetooth.

If no drive is found, check the cable and double-reset again. If multiple XIAO bootloader drives are found, disconnect the others. Unsupported or missing bootloader identities are rejected rather than guessed from a volume name. The bootloader ID identifies the XIAO nRF52840 family; it does not independently verify that the physical module is the Plus variant. A successfully copied file does not prove that the application booted.

`python3 firmware/flash.py --dry-run` validates the existing firmware and connected target without writing it. Alternatively, after `task build`, drag `firmware/.build/artifacts/vibekbd-v1.uf2` onto the bootloader drive in Finder. This replaces the application firmware and does not intentionally erase the bootloader or saved pairings/settings.

The helper's target selection and UF2 rejection checks pass with temporary fake volumes (`python3 -m unittest discover -s firmware/tests -v`). A dry run against this machine found no XIAO bootloader drive and stopped without writing; subsequent prototype flashes succeeded and the user confirmed key operation.

Sources: [ZMK UF2 flashing](https://zmk.dev/docs/user-setup), [Seeed's Plus bootloader/UF2 workflow](https://wiki.seeedstudio.com/getting_started_1.47_inch_touch_display_nrf52840/).
