#!/usr/bin/env bash
set -euo pipefail
cd /workspace
if [[ ! -d .west ]]; then
    west init -l config
fi
west update --narrow --fetch-opt=--filter=tree:0
west zephyr-export
west manifest --freeze > manifest-frozen.yml
