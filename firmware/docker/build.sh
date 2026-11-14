#!/usr/bin/env bash
set -euo pipefail
cd /workspace
if [[ ! -d .west || ! -d zephyr || ! -d zmk ]]; then
    echo 'Run task firmware:init first.' >&2
    exit 1
fi
# Each task uses a fresh container, so register Zephyr in this container too.
west zephyr-export
west build -p always -s zmk/app -d build/vibekbd -b xiao_ble//zmk -- \
    -DZMK_CONFIG=/workspace/config -DZMK_EXTRA_MODULES=/vibekbd -DSHIELD=vibekbd
mkdir -p artifacts
cp build/vibekbd/zephyr/zmk.uf2 artifacts/vibekbd-v1.uf2
cp build/vibekbd/zephyr/zmk.elf artifacts/vibekbd-v1.elf
sha256sum artifacts/vibekbd-v1.uf2 > artifacts/SHA256SUMS
