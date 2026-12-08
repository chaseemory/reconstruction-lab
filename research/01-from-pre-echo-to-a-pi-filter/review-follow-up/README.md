# Evidence for the oversampling review response

The [rebuttal](REPORT.md) gives the decisions. The [submitted review experiments](../independent-review/README.md) remain the record of what the reviewer ran. This directory contains the replay, independent tests and native follow-up measurements.

## Mac reproduction

Use a scratch copy of the complete repository and research tree at the reported base revision. Run the commands from the repository root. Use an Apple Silicon host for the NEON binaries. The Python environment needs NumPy, SciPy and mpmath. MPFR, a C compiler, FFmpeg and Rust are also required. The [original reproduction guide](../REPRODUCE.md) identifies the input trumpet recording and dependency versions. Set `TRUMPET` to its local Ogg file. The coefficient and review scripts overwrite their own data outputs on a rerun.

```sh
D=research/01-from-pre-echo-to-a-pi-filter/review-follow-up
R=research/01-from-pre-echo-to-a-pi-filter
export CONTOUR_RESPONSE_LIB="$TMPDIR/contour-response.so"
cc -O3 -shared -fPIC -I/opt/homebrew/include -L/opt/homebrew/lib \
  "$R/filter-design/response.c" -lmpfr -o "$CONTOUR_RESPONSE_LIB"
export CARGO_TARGET_DIR="$TMPDIR/contour-review-mac"
RUSTFLAGS='-C target-cpu=native' cargo build --release --locked \
  --manifest-path "$R/independent-review/kernels/Cargo.toml"
BIN="$CARGO_TARGET_DIR/release/review-kernels"
python3 "$D/filter_check.py" "$TRUMPET"
python3 "$D/direct_pack.py"
python3 "$D/replay.py" "$BIN"
python3 "$D/packed_checks.py" > "$D/mac-cross.sha256"
python3 "$D/packed_checks.py" --tile > "$D/mac-tile-cross.sha256"
python3 "$D/crop_check.py"
python3 "$D/edges.py"
python3 "$D/boundaries.py" "$BIN" "$TRUMPET"
QUANTIZE_RS="$PWD/crates/contourd/src/quantize.rs" rustc --edition=2024 -O \
  "$D/quantizer.rs" -o "$TMPDIR/contour-review-quantizer"
"$TMPDIR/contour-review-quantizer" > "$D/dither-by-phase.csv"
python3 "$D/startup.py"
```

`filter_check.py` generates six canonical coefficient banks, residual tails, SHA-256 digests, fixed-guard continuous enclosures and 20 matched pairs of perturbed shapes. `direct_pack.py` stores the directly rounded 4× bank as 2,048 little-endian (sum, difference, half-phase coefficient) triples. The canonical `.f64` files contain complete causal prototypes. The `.tail` files record the high-precision value minus its canonical rounded coefficient. `replay.py` redirects the submitted scripts' absolute scratch and binary paths in a temporary tree. `packed_checks.py` also builds a disposable stream executable, verifies irregular callbacks and writes the integer-derived input used for the Mac/Pi digest comparison.

The survey command is `python3 "$D/program_peaks.py" "$MUSIC_FOLDER" "$BIN"`. It decodes local stereo recordings at native 44.1/48 kHz. For each excerpt it retains 4,096 real source frames on either side, aligns phase zero to the source, measures stereo peaks and counts output frames with either channel above unity. Source clipping uses strict greater-than-unity and the FFT sink over counter uses a 10⁻¹² margin. Counts for the cross-checked excerpts agree with the streaming executable. The table contains anonymous file indices and timing, with no filenames, audio or tags. A different local collection produces a different sample.

## Physical Pi reproduction

Use an isolated copy with the same source layout on an AArch64 Raspberry Pi 4, Linux userspace performance counters available, and MPD reporting stopped. The harness uses CPU 2 for the main thread and CPU 1 for the optional helper. Leave the system at ordinary priority. All invocations below use simulated device pacing and leave ALSA to the installed service. The generator creates sibling scratch crates within the copied research tree. Unset any previously exported `CARGO_TARGET_DIR` so the runners can locate their binaries.

```sh
unset CARGO_TARGET_DIR
R=research/01-from-pre-echo-to-a-pi-filter
D="$R/review-follow-up"
export RUSTFLAGS='-C target-cpu=cortex-a72'
python3 "$D/prepare.py"
cargo build --release --locked --offline -j2 --manifest-path "$R/review-timing-scratch/Cargo.toml"
cargo build --release --locked --offline -j2 --manifest-path "$R/independent-review/kernels/Cargo.toml"
python3 "$D/pi_run.py"
python3 "$D/prepare_detail.py"
cargo build --release --locked --offline -j2 --manifest-path "$R/review-detail-scratch/Cargo.toml"
python3 "$D/detail_run.py"
python3 "$D/rate_followup.py"
python3 "$D/kernel_counters.py"
python3 "$D/tile_check.py"
python3 "$D/tile_controls.py"
```

| Evidence | Contents |
|---|---|
| [Isolated FIR](pi-isolated.csv) and [paced controls](pi-paced.csv) | Four isolated runs per β in A–B–B–A order, then two five-minute single-worker trials under the same gesture schedule |
| [Diagnostic runs](pi-detail.csv) and [slow-block timing](dual-stages-stages.csv) | Directly rounded kernel, full-profile edits, and the instrumented 16,385-tap helper repeat |
| [Instruction mixtures](pi-issue.csv) and [history compaction](pi-history.csv) | Fixed-count independent vector instructions under the userspace PMU, plus alternating compaction intervals with an identical output checksum |
| [Low-rate 2× runs](pi-low-rates.csv) | Both low-rate lengths at each input rate, 6,000 blocks per row |
| [Mac digest](mac-cross.sha256) and [Pi digest](pi-cross.sha256) | SHA-256 of each kernel's complete stereo output, including tail, on identical bytes and ragged callbacks |
| [Fresh-prepare simulation](startup-model.csv) | The first 2,000 measured work intervals from the five-minute β=36 control drive an ideal continuously draining 4,224-frame buffer, with no decode or page-fault delay except the stated injection |

On the Mac, run `python3 "$D/trace_check.py"` after retrieving the native logs to reconstruct all eight queue maxima, over-budget counts and stage summaries. `python3 "$D/figure.py"` rebuilds the comparison figure with Matplotlib. The [kernel counters](pi-kernel-counters.csv) include harness setup and all seven 700-block loops per driver invocation. The [recorded environment](pi-run-context.json) includes compiler identity, hashes of all three timing binaries and actual PCM and MPD state. The three complementary short native-rate runs are in [pi-other-rates.csv](pi-other-rates.csv).

The final full-tile experiment removes one redundant history-index branch from a scratch copy of the submitted kernel. The diagnostic build, directly rounded coefficients, input and output arithmetic otherwise follow the full-profile harness. On the Mac the exhaustive and coherent outputs must equal their archived JSON values. On the Pi all four callback-size sequences must match the reference digest before timing begins. The longer one-worker timing screen uses the previously enclosed ordinary rounded-tap packing.

The interleaved [same-binary controls and long-filter screen](pi-tile-controls.csv) supplement the [five-minute revised-kernel trace](pi-tile-paced.csv).

The columns through `check_error` follow the [original harness conventions](../REPRODUCE.md). The `late4` column is a legacy name for misses against **two negotiated-model periods**. At 88.2 kHz its reserve is slightly under 4 ms. The modeled full reserve uses the integer frame count for 20 ms. `misses` counts callbacks completing later than one block budget after the simulated release. Burst release makes that metric unsuitable as an underrun count. Per-block gzipped traces are headerless pairs of integer nanoseconds, completion minus release and completion minus start. Row zero is the first measured block. Each stage CSV retains the first ten blocks and blocks with measured work over 600 µs. Stage wall times overlap between threads. Thread CPU and wall clocks include different sampling overheads and should only be compared at a scale larger than that overhead.

In the first preliminary full-profile smoke test, a benchmark assertion required the new revision to be active after one block. Production explicitly keeps the old revision until warmup and crossfade complete. That invalidated the smoke test. The corrected diagnostic harness offers the pending revision until applied and checks completion before the next requested edit. It schedules full-profile edits 500 ms apart, allowing the production quarter-second warmup cap and 20 ms crossfade. Both five-minute gesture controls finished before the preliminary error. Only completed runs appear in the results.
