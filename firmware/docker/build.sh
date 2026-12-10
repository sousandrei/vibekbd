#!/usr/bin/env bash
set -euo pipefail
cd /workspace
build_dir=build/vibekbd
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
# Reuse the generated build when its dependencies have the same pinned revisions.
if [[ -f "$build_dir/.manifest.sha256" && -f "$build_dir/CMakeCache.txt" &&
      -f "$build_dir/build.ninja" && "$(cat "$build_dir/.manifest.sha256")" == "$manifest_hash" ]]; then
    west build -d "$build_dir"
else
    west build -p always -s zmk/app -d "$build_dir" -b xiao_ble//zmk -S studio-rpc-usb-uart -- \
        -DZMK_CONFIG=/workspace/config -DZMK_EXTRA_MODULES=/vibekbd -DSHIELD=vibekbd
    printf '%s\n' "$manifest_hash" > "$build_dir/.manifest.sha256"
fi
mkdir -p artifacts
cp "$build_dir/zephyr/zmk.uf2" artifacts/vibekbd-v1.uf2
cp "$build_dir/zephyr/zmk.elf" artifacts/vibekbd-v1.elf
sha256sum artifacts/vibekbd-v1.uf2 > artifacts/SHA256SUMS
