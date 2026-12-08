#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
cache=/tmp/contour-canonical
mkdir -p "$cache"
export MPLCONFIGDIR="$cache/mpl"
export XDG_CACHE_HOME="$cache/xdg"
trumpet=${1:-/tmp/contour-os-trumpet.ogg}
if [[ ! -f "$trumpet" ]]; then
    echo "Supply the trumpet Ogg specified in ../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md as argument 1." >&2
    exit 1
fi
if [[ ! -f /tmp/contour-transient/native.so || ! -f /tmp/contour-transient/quant.so || ! -f /tmp/contour-transient/k4096.f64 || ! -f /tmp/contour-os-response.so ]]; then
    bash ../02-what-a-million-taps-bought/run.sh build
fi
python3 build.py
rustc --edition=2024 -O --crate-type cdylib runtime.rs -o "$cache/low.so"
clang++ -O3 -std=c++20 -mcpu=apple-m1 -dynamiclib runtime.cpp -o "$cache/high.so"
python3 study.py
python3 deployment_search.py
python3 guard.py
python3 finalists.py
python3 packed_subset.py
python3 support.py
python3 probes.py "$trumpet"
python3 transients.py
python3 controls.py "$trumpet"
python3 mac16.py
python3 timing_check.py
python3 audit.py
python3 cost.py
python3 summary.py
python3 figures.py
python3 verify.py
shasum -a 256 -c sha256.txt
