#!/usr/bin/env bash
set -euo pipefail
cd /workspace
if [[ ! -d .west ]]; then
    west init -l config
fi

# Refresh dependencies only on first build, a manifest change, or missing repos.
manifest_hash=$(sha256sum config/west.yml | cut -d ' ' -f 1)
if [[ ! -f .manifest.sha256 ]] || \
   [[ "$(cat .manifest.sha256)" != "$manifest_hash" ]] || \
   ! west manifest --freeze > /dev/null 2>&1; then
    west update --narrow --fetch-opt=--filter=tree:0
    west manifest --freeze > manifest-frozen.yml
    printf '%s\n' "$manifest_hash" > .manifest.sha256
fi
# Each task uses a fresh container, so register Zephyr in this container too.
west zephyr-export
west build -p always -s zmk/app -d build/vibekbd -b xiao_ble//zmk -- \
    -DZMK_CONFIG=/workspace/config -DZMK_EXTRA_MODULES=/vibekbd -DSHIELD=vibekbd
mkdir -p artifacts
cp build/vibekbd/zephyr/zmk.uf2 artifacts/vibekbd-v1.uf2
cp build/vibekbd/zephyr/zmk.elf artifacts/vibekbd-v1.elf
sha256sum artifacts/vibekbd-v1.uf2 > artifacts/SHA256SUMS
