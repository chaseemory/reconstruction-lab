#!/bin/sh
# From the existing Part II research fixture, after the hour cohort releases the DAC.
set -eu
cargo build --release --offline --manifest-path part-iii/eq/Cargo.toml -j 1
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -shared -fPIC part-iii/kernel.cpp -o part-iii/native.so
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -shared -fPIC part-iii/extended.cpp -o part-iii/extended.so
cp bench.cpp counters.hpp part-iii/
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread part-iii/bench.cpp -o part-iii/bench
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread part-iii/layout.cpp interpolate.o -Lpart-iii/eq/target/release '-Wl,-rpath,$ORIGIN/eq/target/release' -lpeq_ix -lasound -o part-iii/layout
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off part-iii/wide_bench.cpp -o part-iii/wide-bench
