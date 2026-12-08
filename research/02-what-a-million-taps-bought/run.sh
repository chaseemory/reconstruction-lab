#!/bin/bash
# Run from any directory on an Apple Silicon Mac with the research dependencies.
set -euo pipefail
cd "$(dirname "$0")"
cache=/tmp/contour-transient
mkdir -p "$cache"
export MPLCONFIGDIR="$cache/mpl"
export XDG_CACHE_HOME="$cache/xdg"
python3 setup.py
compiler=(-O3 -std=c++20 -mcpu=apple-m1 -I/opt/homebrew/include -L/opt/homebrew/lib)
clang++ "${compiler[@]}" -dynamiclib native.cpp -framework Accelerate -lmpfr -o "$cache/native.so"
clang++ "${compiler[@]}" -dynamiclib transfer.cpp -lmpfr -o "$cache/transfer.so"
cc -O3 -dynamiclib -I/opt/homebrew/include -L/opt/homebrew/lib ../01-from-pre-echo-to-a-pi-filter/filter-design/response.c -lmpfr -o /tmp/contour-os-response.so
clang++ "${compiler[@]}" -ffp-contract=off ddgrid.cpp -lmpfr -o "$cache/ddgrid"
clang++ "${compiler[@]}" bands.cpp -lmpfr -o "$cache/bands"
rustc --edition 2024 --crate-type cdylib -C opt-level=3 -A dead_code dither.rs -o "$cache/quant.so"
if [[ "${1:-all}" == build ]]; then
    exit 0
fi
echo 'k,N,fft_size,pass_hz,stop_hz,expanded_pb_grid_max,expanded_sb_grid_max,stencil_l1,fft_allowance,remainder,pass_continuous_abs_bound,stop_continuous_abs_bound' > bands.csv
for k in 32 256 1024 2048 4096 16384 65536 98304; do
    "$cache/bands" "$k" "$cache/k$k.f64" >> bands.csv
done
python3 tightbands.py
python3 short_control.py
python3 experiment.py common
python3 experiment.py stress
python3 edge.py
python3 mechanisms.py isolated
python3 mechanisms.py attribute
python3 mechanisms.py frequency
python3 predict.py
python3 paired.py
python3 phase.py
python3 validate_timing.py
python3 summarize.py
python3 figures.py
python3 spectrum.py
