#!/usr/bin/env bash
# Build both inputs for the universal CoreBluetooth helper.
set -euo pipefail
out="${1:?expected an existing output directory}"
target="${MACOSX_DEPLOYMENT_TARGET:-11.0}"

for arch in arm64 x86_64; do
  swiftc -target "${arch}-apple-macos${target}" macos/CybOSBLEAdvertiser.swift \
    -o "$out/cybOS-ble-$arch" -framework CoreBluetooth
done
