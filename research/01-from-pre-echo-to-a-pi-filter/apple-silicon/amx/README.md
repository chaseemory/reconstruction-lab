# Reproduce the M1 AMX follow-up

Run from the repository root on the M1. Start with the high-precision banks and MPFR oracle prepared by the [16× benchmark](../README.md). Installations used for the original study, including the extra mpmath import path if needed, also work here. The numerical test reads the same local music collection as the [headroom study](../../../what-actually-reaches-the-dac/REPRODUCE.md). Only anonymous measurements and hashes are retained in this directory.

```bash
d=research/01-from-pre-echo-to-a-pi-filter/apple-silicon/amx
banks=/tmp/contour-m1-qualified
exe=/tmp/contour-m1-amx
clang++ -std=c++20 -O3 -mcpu=apple-m1 -Wall -Wextra -Werror -framework Accelerate -pthread "$d/probe.cpp" -o "$exe"
rustdir=$(mktemp -d)
cp "$d/production.rs" "$rustdir/main.rs"
ln -s "$PWD/crates/contour-dsp/src/oversampling.rs" "$rustdir/oversampling.rs"
ln -s "$PWD/crates/contour-dsp/src/oversampling" "$rustdir/oversampling"
rustc --edition 2024 -C opt-level=3 -C target-cpu=apple-m1 -A dead_code "$rustdir/main.rs" -o /tmp/contour-m1-amx-prod
python3 "$d/timing.py" "$banks"
python3 "$d/residuals.py" "$banks" "$MUSIC_FOLDER"
python3 "$d/wings.py" "$banks"
python3 "$d/residuals.py" "$banks" "$MUSIC_FOLDER" --wings
python3 "$d/streaming.py" "$banks"
for kernel in stride wings; do
    "$exe" "$banks/k65536.bank" "$kernel" 1 1024 64 profile-detail - - 128 2> "$d/$kernel-matrix-mode.txt"
done
python3 "$d/impulse.py" "$banks"
```

Run the commands sequentially. The scripts replace their individual result files. The shell wrapper compiles the actual production source and its embedded coefficients, with no duplicate Rust DSP implementation.

- **Timing** uses six warmup renders, a deterministic shuffle, three repetitions, identical seeded histories across candidates and a 1,024-source-frame stereo block. The hot-input experiment reuses the same input address and contents on each block. The resident matrix-only control deliberately reuses one input and coefficient panel with the same call dimensions and total multiply-add count. It supplies a throughput comparison and produces no meaningful audio.
- **Residuals** use full prehistory and the same segment center at every length. The oracle evaluates the error in the NEON output at 192-bit precision. Each other residual uses its exact difference from the nearby NEON sample plus that oracle residual. Direct per-kernel MPFR checks on noise test this calculation. Each regular block tests 20 source instants, 15 interpolated phases and both channels. All copy phases and all shared 4× production outputs are compared. Peak and RMS in the report use the 256-frame block, one worker and an equal number of samples per signal. A 137-frame block separately tests irregular worker partitions. The last impulse check spans the full impulse and drain with a signed zero in the input.
- **Profiling** adds one in-process sampling thread. Mach thread-state snapshots supply instruction pointers and operand registers. The sampler checks the instruction at each readable pointer, labels its library, then discards addresses. In profile-detail mode, the FP64 FMA operand distinguishes matrix and vector mode and whether the three inputs participate. Registers 29–31 are left unclassified. Worker entry and exit separately collect current logical CPU IDs. CPU IDs were mapped with `ioreg -p IODeviceTree -r -n cpus -w0 -l`. Sampling can miss short-lived threads and provides a time-biased picture of instruction addresses.
- **Streaming** shifts history, supplies new deterministic data, writes the entire output and pays the worker handoff each block. It records untimed-warm process CPU counter differences during the measured interval. The unpaced runs use 32 blocks per repetition. The periodic runs use 375 blocks, eight seconds at this rate, with a fixed release clock. Each runs twice. P and E columns divide the process's measured time in each cluster by elapsed wall time. Mach tick conversion was cross-checked against `getrusage`. The paced maximum includes scheduling lateness and accumulated work. All playback reserves are software models.
