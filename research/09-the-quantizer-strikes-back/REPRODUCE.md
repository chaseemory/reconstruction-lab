# Reproducing the quantizer investigation

Run the scripts in this folder in a disposable checkout. They write the tables and figures beside the source. No step in this guide starts playback. The archived evidence check needs only Python and NumPy.

```sh
python3 audit.py
```

## Design and standalone numerical replay

The measured host was an Apple M1 on macOS 27.2.1, Python 3.15.2, NumPy 2.5.4 and SciPy 1.18.1. Install mpmath, Matplotlib, a C++17 compiler and Python with math.fma for the operation replay. The native microkernels require AArch64 NEON. The Python prototype uses SciPy's private elliptic degree helper; the recorded version and archived coefficient arrays make this dependency explicit. JSON coefficients are binary64-roundtrippable. FFTs are offline measurement tools. The quantizer itself runs directly in time.

```sh
export IX_TMP="$(mktemp -d)"
export MPLCONFIGDIR="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 design.py
python3 measure.py --standalone
python3 certificates.py
python3 fir_frontier.py
python3 optimal_fir.py
python3 fir_runtime.py
python3 practical.py
python3 joint.py
python3 controls.py
python3 diagnostics.py --standalone
python3 precision.py
python3 rounding.py
python3 deep.py
python3 sensitivity.py
python3 boundaries.py
python3 finite_record.py
python3 endurance.py
python3 architecture.py
python3 benchmark.py
python3 summary.py
python3 audit.py
```

Use the archived target and finalist JSONs to skip coefficient search. A standalone replay retains the published production, pipeline and music tables. The main operating-point summary uses target-profile seed 11 for detailed sub-band and state metrics; its primary result averages the five seeds in linear power. The cap18 rows represent the bounded-gain compact-family selection only. Separate FIR searches also produce viable constrained designs. The cost table omits unattained combinations. The sentinel peak ceiling 1000 represents unrestricted screening. Exact zero power is recorded as minus infinity.

## Contour controls and private music

The baseline and PEQ wrappers compile the local Contour source at revision `3e0eee0a08e59e98fe0762c1d17d099bec5a41da` into scratch. Set `CONTOUR_ROOT` to that checkout. The production reference uses `crates/contourd/src/quantize.rs` and the EQ fixture uses the `contour-dsp` crate. The public lab has the research kernel and the wrapper. A production checkout and its cached Cargo dependencies are required to run these controls. Use Apple Silicon, Rust, FFmpeg and the MPFR/GMP setup from the previous reconstruction study.

For the packed Standard filter, set `MINCOST_TMP` and `VI_TMP` to consistent scratch directories and build the following from this chapter in the public checkout. The previously archived SoX taps suffice for the music driver's bank lookup.

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 ../06-why-accurate-samples-can-shift-a-transient/build_vi.py
python3 external.py "$PRIVATE_MANIFEST" ../08-ordinary-decibels
python3 measure.py
python3 diagnostics.py
python3 music_check.py
python3 transitions.py ../08-ordinary-decibels
python3 pipeline.py ../08-ordinary-decibels
python3 pipeline.py ../08-ordinary-decibels --long
python3 summary.py
python3 audit.py
```

The private manifest is the Lab VIII list of stereo lossless files with `path`, `start` in seconds and native `sample_rate`. The music fixture decodes the first 65,536 stereo frames of the requested excerpt, applies a shared 0.45 gain, Standard 16× interpolation and 12 real PEQ bell bands with alternating +1.5/−2 dB gains. One band's frequency moves every eight 512-frame output chunks. The outer 32,768 output frames at each end are discarded to protect the retained region from periodic extension and startup. Verify the input and retained PEQ hashes before comparing residuals. New recordings yield a new cohort. Audio and per-sample music residuals stay in scratch. [Recorded digests](music-sources.csv)

## Worker timing

The native driver runs scalar split (mode 0), conventional full-scale FP64 (1), fixed-point with 40 fractional bits (2) and stereo SIMD split (4). It includes dither and PCM writes, persistent state and thread CPU time. The output buffers move at least 24 bytes per stereo frame, or 18.432 MB/s at 768 kHz before cache effects. The unified research object occupies 2,128 bytes; the hot 32-bit eighth-order path uses four sections, two states per section per channel, four packed coefficients per section and two RNG states. Unpaced timings measure throughput. Paced timings include OS wake-up relative to an absolute release. Darwin's process counters average cycles and instructions across the measured loop, including timer overhead. Frequency and thermal columns are blank when unavailable. Separate no-feedback rows include rounding, dither and output writes. To repeat the dither-only microbenchmark, compile dither_cost.cpp with clang++ -O3 -mcpu=native -std=c++17 -ffp-contract=off and run the executable. [Timing table](bench-m1.csv) · [Raw block times in microseconds](traces-m1.npz)

The scratch three-worker pipeline uses the actual packed FIR, a persistent bank of moving PEQ filters and the stereo quantizer. Two bounded queues connect three native calls dispatched by independent host threads; verification, allocation, transfers and Python scheduling contribute to total latency. Each 128-frame source block produces 2,048 stereo output frames. The producer releases at source rate, and end-to-end completion is judged against the nominal release plus the stated reservoir. Workers are unpinned on macOS. Buffered deadlines model a primed consumer. They do not measure a physical USB stream.

The physical Pi follow-up uses a dependency-free timing harness, per-thread Linux hardware counters, the same packed FIR and Rust PEQ, and a separate ALSA writer. The board sends stereo S32_LE directly to the SMSL. The archive includes per-block traces, observed hardware parameters, sampled temperature and frequency, and independent measurement of the exact integers submitted to ALSA. [Pi reproduction guide and audit](pi4/README.md)

## Evidence map

| Question | Evidence |
|---|---|
| Which numerical targets are feasible at each rate and guard? | [420 rational gain/guard combinations](frontier.csv) · [Order and peak minima by target](order-cost.csv) · [Analytical impossibility bounds](jensen.csv) |
| What are the alternatives to compact IIR? | [Binomial controls](difference-controls.csv) · [Weighted FIRs](weighted-fir.csv) · [Cepstral FIR sweep](fir-frontier.csv) · [Actual FIR PCM and CPU](fir-runtime.csv) · [Gain-budget FIR PCM](budget-fir-runtime.csv) |
| Which operating points should be considered for playback? | [Compact table](operating-points.csv) · [Lower-peak IIR alternatives](low-gain.csv) · [Headroom bounds](verification.csv) |
| How can such small numbers be measured? | [Independent FIR/FFT check](independent-meter.csv) · [Dynamic range injection](sensitivity.csv) · [Deep measurements](deep-meter.csv) · [Finite-record discrepancy](finite-record.csv) |
| What happens on silence, near DC and overload? | [Exact record means](dc-duration.csv) · [Line tests](line-tests.csv) · [Distribution](innovation-histogram.csv) · [Rail probes](production-rails.csv) · [Real intersample overload](overshoot.csv) |
| What changed with precision? | [Native versus high precision](attribution.csv) · [Per-operation replay](operation-errors.csv) · [Coefficient rounding](coefficient-width.csv) · [State rounding](state-width.csv) |
| Did the actual Raspberry Pi feed the SMSL at both 16× rates and depths? | [USB playback](pi4/usb-playback.csv) · [Captured PCM accuracy](pi4/usb-noise.csv) · [Native reproduction](pi4/README.md) |
| What did the M1 actually run? | [M1 native](bench-m1.csv) · [M1 three-worker pipeline](pipeline-m1.csv) · [Long buffered trial](pipeline-long-m1.csv) |

## Part III evidence and reproduction

The stability and precision-frontier extension lives in the same chapter. Its search, native arithmetic controls, measurement fixtures and physical streaming harnesses have their own working directory. [Part III reproduction instructions and evidence index](part-iii/REPRODUCE.md)

## Part IV — Alternative spectral objectives

The targeted M1 experiment includes two 16× rates, six candidate families, analytical and private post-PEQ records, and short native kernel timings. The public archive includes the generators, effective coefficients and a validation script. [Reproduction and evidence index](part-iv/REPRODUCE.md) · [Main report](part-iv/README.md)
