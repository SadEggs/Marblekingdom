#!/bin/sh
set -eu
: "${BASE_LIB:=/tmp/mk-il2cpp/libil2cpp.so}"
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
OUT=${OUT_DIR:-/tmp/mkbuild}
mkdir -p "$OUT"
clang --target=aarch64-linux-gnu -O2 -ffreestanding -fno-stack-protector \
  -fno-asynchronous-unwind-tables -fno-exceptions -fno-unwind-tables \
  -c "$ROOT/mk_disband.c" -o "$OUT/mk_disband.o"
aarch64-linux-gnu-ld -T "$ROOT/link.ld" -o "$OUT/mk_disband.elf" "$OUT/mk_disband.o"
aarch64-linux-gnu-objcopy -O binary -j .text "$OUT/mk_disband.elf" "$OUT/mk_disband.bin"
cp "$BASE_LIB" "$OUT/libil2cpp.base.so"
BASE_LIB="$OUT/libil2cpp.base.so" OUT_DIR="$OUT" python3 "$ROOT/patch_native.py"
