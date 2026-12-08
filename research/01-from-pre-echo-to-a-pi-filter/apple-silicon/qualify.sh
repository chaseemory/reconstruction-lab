#!/bin/bash
# Run from the repository root after building the binaries and the 80-digit reference.
set -eu
src=research/01-from-pre-echo-to-a-pi-filter/apple-silicon
banks=${1:-/tmp/contour-m1-qualified}
ref=${2:-/tmp/contour-m1-16x-banks}
mkdir -p "$banks"
for k in 4096 65536 73728 81920 98304; do
    /tmp/contour-m1-coeff "$k" "$banks/k$k.f64" "$banks/k$k.bank"
done
cmp "$banks/k4096.f64" "$ref/k4096.f64"
cmp "$banks/k4096.bank" "$ref/k4096.bank"
(cd "$banks" && shasum -a 256 *.bank *.f64) > "$src/qualified-sha256.txt"
