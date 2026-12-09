# Reproduce the stability and precision frontier

Start in this directory on the M1. Use the same NumPy, SciPy, mpmath, Matplotlib and C++ toolchain as Part I, plus the header-only Boost.Multiprecision binary floating-point backend. The native SIMD kernel targets AArch64. Keep the chapter's source, coefficients and results in place. All new output is written here or to private scratch. The music measurements additionally use the private post-PEQ caches from Part I. No music or per-sample music residuals belong in the public archive.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p /tmp/ix3
c++ -O3 -std=c++17 -I/opt/homebrew/include meter.cpp -o /tmp/ix3/meter
python3 study.py
python3 shelves.py
python3 practical3.py
python3 stability.py
python3 checks.py
python3 attribution3.py
python3 runtime3.py
python3 highmeter.py
python3 robustness3.py
python3 endurance3.py
```

The historical banks are loaded from the original chapter. The practical design search writes its own SOS coefficients for inspection. The high-order native experiments build the original FP64 kernel in a temporary directory with a larger section capacity. The route for the ordinary compact and deep physical controls remains the previously built Part II binary.

## Physical setup

Use the [Part II staging instructions](../pi4/README.md#reproduce) for the native Pi and Mac fixtures. Export the exact same per-case input words on both machines. Run the guarded hour driver from the Pi staging root with only the research user and audio group privileges needed by ALSA. It checks MPD and the SMSL hardware node, samples live PCM state, and stops if music resumes. Each completed run writes its own JSON and compressed per-block trace. The driver skips a run with an existing completion record. Use a fresh scratch directory for independent replications.

```sh
# Mac. PREV is the Part II Mac fixture prepared with the Contour DSP revision.
python3 layout.py /tmp/ix3/layout "$PREV"
python3 stage3.py /tmp/ix3/pi "$PREV/inputs"
```

Copy the generated layout.cpp, kernel.cpp, eq directory, tap files and JSON plans into the Pi fixture's part-iii directory. Place hours.py and host_trials.py there. Keep part-iii alongside the historical inputs, banks, crates and interpolate.o. The three-worker baseline uses the original capture-pipeline. Both layout experiments use a generated scratch Rust wrapper around the same Contour bell implementation. The original hour plan requested one hour for every case. The archived experiment completed both 32-bit hours; the requested duration for 24-bit was subsequently reduced to 5–10 minutes. To replicate the final cohort use the explicit duration flags described below. Run the physical fixture from its staging root on an available SMSL.

```sh
python3 part-iii/hours.py --rate 768000 --bits 32 --seconds 3600
python3 part-iii/hours.py --rate 705600 --bits 32 --seconds 3600
python3 part-iii/hours.py --rate 768000 --bits 24 --seconds 386
python3 part-iii/hours.py --rate 705600 --bits 24 --seconds 300
cargo build --release --offline --manifest-path part-iii/eq/Cargo.toml -j 1
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -shared -fPIC part-iii/kernel.cpp -o part-iii/native.so
cp bench.cpp counters.hpp part-iii/
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread part-iii/bench.cpp -o part-iii/bench
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread part-iii/layout.cpp interpolate.o -Lpart-iii/eq/target/release '-Wl,-rpath,$ORIGIN/eq/target/release' -lpeq_ix -lasound -o part-iii/layout
python3 part-iii/host_trials.py
```

Copy the hour completion JSONs, compressed hour traces and telemetry.jsonl to private scratch on the Mac and run `python3 hour_stats.py "$OBSERVED"`. The published data retain the 10 µs work histograms and exact percentiles, extremes and counts. The original compressed native block traces can be retained privately. Only aggregate data and code hashes are shared for copyrighted signals.

## Evidence index

| Question | Evidence |
|---|---|
| How does the 40 kHz ceiling change the frontier? | [Single-group frontier](frontier.csv) · [Two-shelf frontier](shelves.csv) · [Target costs](accuracy-targets.csv) |
| Which designs remain attractive with limits on order and pole radius? | [Refined candidates](bounded-search.csv) · [Canonical stored SOS](bounded.json) |
| What bounds apply to stored sections? | [Invariant bounds](stability.csv) · [Section input and state limits](section-bounds.csv) · [Pole and zero coordinates](roots.csv) |
| How do numerical implementations differ? | [Runtime spectra](arithmetic.csv) · [Signed injection replay](injection.csv) · [Independent quadrature and guard bounds](verification.csv) |
| Can the meter resolve deeply suppressed noise? | [Injected signals](reference-meter.csv) · [High-precision native-output spectra](reference-runtime.csv) · [Wide-input threshold tests](wide-input.csv) |
| What happens at overload or in quiet passages? | [Event measurements](clip.csv) · [Sliding projections](recovery.csv) · [Linearity](robustness.csv) · [Conditional moments](conditional.csv) · [Bounded-innovation excitation](innovation-stress.csv) |
| What happens over continuous playback? | [M1 endurance](endurance.csv) · [Periodic error estimates](endurance-checkpoints.csv) · [Hour playback driver](hours.py) |
| What happens downstream? | [Low-pass models](downstream-linear.csv) · [Nonlinearity components](downstream-imd.csv) |

### Additional numerical controls

Run the direct optimizer after the bounded search. Generate its saved recipes before starting the following matched comparisons.

```sh
python3 free_sos.py
python3 conditioning.py
python3 free_qual.py
python3 invariant.py
python3 guard.py
python3 fir3.py
python3 precision_filter.py
python3 fixed3.py
python3 edge_meter.py
python3 leakage.py
python3 selective.py
python3 robustness3.py --free
python3 endurance3.py --bounded
python3 endurance3.py --free
python3 lines3.py
python3 lines3.py --free
python3 line_recheck.py
python3 rng_grid.py
python3 adverse.py
python3 overload3.py
python3 recovery_time.py
python3 dac_model.py
python3 figures.py
```

The actual Standard/Intense overload test reuses the Lab VI native fixture and the Part I PEQ wrapper. Python’s exact integer loop has variable-width storage. High-precision FFT jobs can take several minutes. Computationally heavy jobs can run concurrently once their input recipes are complete. [Multi-seed edge convergence](edge-convergence.csv) · [Candidate-shaped leakage calibration](candidate-meter.csv) · [Constrained direct designs](free-sos.json) · [Mixed-grid integer arithmetic](fixed-frontier.csv) · [Bound-approaching input signals](adversarial-input.csv) · [Reset equivalence and recovery time](recovery-time.csv)

For the full Pi cohort, run `python3 free_qual.py --stage /tmp/ix3/pi "$PREV/inputs"` in place of the smaller `stage3.py` plan. This exports the extra +36 dB banks for the extended-arithmetic control. Copy `build-host.sh`, `wide_bench.cpp`, `extended.cpp`, `wide_perf.py` and `dd_identity.py` alongside the staged files. The build script compiles the complete native fixture. `after-hours.sh` is the historical launcher for four fully traced hour records. The shortened experiment invoked the build and host trials following the five-minute drain. The `collect.py` helper downloads completed records into private scratch with host-key checking. Compare `dd_identity.py` on both native targets. Analyze the new accepted words with `python3 captured3.py "$OBSERVED/captures"` after placing the matching bank text files in `$OBSERVED`. [Native layout implementation](layout.py) · [Wide arithmetic benchmark](wide_bench.cpp)

For the matched 262,144-frame summaries across all four rates, run `python3 matched.py`. Run `python3 music3.py` with the original private post-PEQ caches and `python3 rng_grid.py` for the exact finite-dither model. Preserve the original and reordered coefficient arrays when repeating numerical controls. The main stationary values use the long high-precision transform. The short-window PSD columns in the same records serve as ultrasonic and edge-leakage diagnostics.

The full physical build also needs `cache.hpp` (copied by `layout.py`) and `stream_compare.py`. Generate the M1 reference digests using the same stage directory and bank files as the Pi. The following commands assume the M1 native and extended libraries have already been built by the numerical experiments and the wide benchmark executable has been built with the same architecture-specific optimization settings as the native benchmark.

```sh
python3 dd_identity.py /tmp/ix3/extended.so /tmp/ix3/pi "$PREV/inputs" /tmp/ix3/dd-m1.json
python3 stream_compare.py /tmp/ix3/pi /tmp/ix3/native.so /tmp/ix3/extended.so /tmp/ix3/stream-m1.json whole
python3 captured3.py "$OBSERVED/captures"
python3 hour_stats.py "$OBSERVED"
python3 hardware_results.py "$OBSERVED" /tmp/ix3
python3 audit3.py --physical
```

The hour summaries preserve every stage's per-block counts and record the SHA-256 fingerprint of each original compressed trace. Digest comparisons cover the exact input words and all output codes across block boundaries. The published-cohort audit checks that the historically interrupted case really is marked incomplete. An independently drained rerun can be compared numerically using the reducers. The physical capture reducer also repeats its primary 65,536-point measurement with a 131,072-point transform. A single fine-resolution segment has greater statistical uncertainty.

`python3 endurance3.py --overnight` extends each historical deep rate/depth configuration to eight continuous simulated hours. `python3 endurance3.py --overnight --free` extends each direct order-48 16× configuration to two hours. These independent seeds and output filenames preserve the first cohort. Run `python3 hardware_figure.py` after the hour and layout reducers for the physical performance figure.


The original 768 kHz/24-bit process was already playing when the scope changed. Its ALSA hardware pointer and per-thread CPU ticks were read immediately before termination. The driver writes complete block traces on exit after drain, so the interrupted record has no end-of-run XRUN count or work percentiles. A fresh 386-second replication will drain normally. Preserve the actual live-stop record when comparing historical outcomes. [Durations and source of each counter](playback-durations.csv)

The Part II cleanup can leave the Pi with only the analytical fixtures. For the full native identity cohort, stage the two private post-PEQ excerpts `inputs/music-0.f64` and `inputs/music-6.f64` from the original Mac fixture under owner-only access on the research host. The expected input digests are in the case manifest and checked before processing. Archive only digests and aggregates for these excerpts.


### Consolidated hardware evidence

[Operating points](operating-points.csv) join the matched numerical and native trials. [Physical captures](capture-accuracy.csv), [duration and trace availability](playback-durations.csv), [trace SHA-256 fingerprints](hour-traces.csv), [worker layouts](layouts.csv), [streaming digests](cross-platform.csv), [isolated CPU and PMU results](worker.csv), and [Pi extended-arithmetic throughput](wide-perf.csv) retain their original measurement units. Local per-block traces and the live-stop snapshot are archived in `raw-hours/`. The public repository carries their fingerprints, exact quantiles and complete 10 µs histograms.
