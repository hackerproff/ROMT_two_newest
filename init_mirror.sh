#!/usr/bin/env bash
set -euo pipefail

MIRROR_DIR="/mnt/hdd_mirror/crates.io"
TOOLCHAINS=("stable" "nightly") 
JOBS=2                     
TIMEOUT=20                 

TARGETS=(
    "x86_64-unknown-linux-gnu"
    "x86_64-unknown-linux-musl"
    "aarch64-unknown-linux-gnu"
    "aarch64-unknown-linux-musl"
    "riscv64gc-unknown-linux-gnu"
    "riscv64gc-unknown-linux-musl"
)


TARGET_ARGS=()
for t in "${TARGETS[@]}"; do
    TARGET_ARGS+=(-t "$t")
done


SPEC_ARGS=()
for s in "${TOOLCHAINS[@]}"; do
    SPEC_ARGS+=(-s "$s")
done

mkdir -p "$MIRROR_DIR"
cd "$MIRROR_DIR"


romt_two_newest toolchain -v -j "$JOBS" --timeout "$TIMEOUT" \
    download "${SPEC_ARGS[@]}" "${TARGET_ARGS[@]}"


romt_two_newest rustup -v -j "$JOBS" --timeout "$TIMEOUT" \
    download -s stable "${TARGET_ARGS[@]}"

if [ ! -d "crates" ] && [ ! -d "git/crates.io-index" ]; then
    romt_two_newest crate init
fi

romt_two_newest crate -v -j "$JOBS" --timeout "$TIMEOUT" \
    --keep-going update


