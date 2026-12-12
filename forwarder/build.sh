#!/usr/bin/env bash
# Build BlueSkies.nro. Needs DEVKITPRO with devkitA64, libnx and switch-tools.
set -e
cd "$(dirname "$0")"
: "${DEVKITPRO:?set DEVKITPRO}"
CXX="$DEVKITPRO/devkitA64/bin/aarch64-none-elf-gcc"
ELF2NRO="$DEVKITPRO/tools/bin/elf2nro"
CFLAGS="-O2 -ffunction-sections -fdata-sections -march=armv8-a+crc+crypto -mtune=cortex-a57 -mtp=soft -fPIE"
LD_FLAGS="-specs=$DEVKITPRO/libnx/switch.specs -march=armv8-a+crc+crypto -mtune=cortex-a57 -mtp=soft -fPIE"

mkdir -p build
"$CXX" $CFLAGS -I"$DEVKITPRO/libnx/include" -c source/main.c -o build/main.o
"$CXX" $LD_FLAGS build/main.o -L"$DEVKITPRO/libnx/lib" -lnx -o build/BlueSkies.elf
"$ELF2NRO" build/BlueSkies.elf build/BlueSkies.nro --icon="$DEVKITPRO/libnx/default_icon.jpg"
ls -l build/BlueSkies.nro
