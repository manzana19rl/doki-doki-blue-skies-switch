#!/usr/bin/env bash
# Build the Blue Skies shortcut .nro.
# Needs DEVKITPRO with devkitA64, libnx and switch-tools.
#
#   bash build.sh                      # Blue Skies (English), games/doki-doki-blue-skies
#   bash build.sh GAME_ID TITLE OUT    # another language or folder
set -e
cd "$(dirname "$0")"
: "${DEVKITPRO:?set DEVKITPRO}"

GAME_ID="${1:-doki-doki-blue-skies}"
TITLE="${2:-Blue Skies}"
OUT="${3:-BlueSkies.nro}"

CXX="$DEVKITPRO/devkitA64/bin/aarch64-none-elf-gcc"
ELF2NRO="$DEVKITPRO/tools/bin/elf2nro"
NACPTOOL="$DEVKITPRO/tools/bin/nacptool"
CFLAGS="-O2 -ffunction-sections -fdata-sections -march=armv8-a+crc+crypto -mtune=cortex-a57 -mtp=soft -fPIE"
LD_FLAGS="-specs=$DEVKITPRO/libnx/switch.specs -march=armv8-a+crc+crypto -mtune=cortex-a57 -mtp=soft -fPIE"
DEFS=(-DGAME_ID="\"$GAME_ID\"" -DTITLE="\"$TITLE\"")

mkdir -p build
NACP="build/${OUT%.nro}.nacp"
"$NACPTOOL" --create "$TITLE" "manzana19rl" "1.0.0" "$NACP"
"$CXX" $CFLAGS "${DEFS[@]}" -I"$DEVKITPRO/libnx/include" -c source/main.c -o build/main.o
"$CXX" $LD_FLAGS build/main.o -L"$DEVKITPRO/libnx/lib" -lnx -o "build/${OUT%.nro}.elf"
"$ELF2NRO" "build/${OUT%.nro}.elf" "build/$OUT" --nacp="$NACP" --icon="$DEVKITPRO/libnx/default_icon.jpg"
ls -l "build/$OUT"
