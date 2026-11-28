#!/bin/sh
# Compile the C engine into build/libsim_core.so (Linux) or .dylib (macOS)
set -e
mkdir -p build
case "$(uname)" in
  Darwin) OUT=build/libsim_core.dylib ;;
  *)      OUT=build/libsim_core.so ;;
esac
gcc -O2 -Wall -std=c99 -shared -fPIC -o "$OUT" csrc/sim_core.c
echo "BUILD OK: $OUT"
