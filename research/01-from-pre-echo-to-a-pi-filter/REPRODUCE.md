# Reproduce the research

Run from research/01-from-pre-echo-to-a-pi-filter in a checkout of Contour at 4fbdee3f47909a27c6fa2483ff5b2731603118e6. The research crate is a separate workspace. Source and raw precision and timing data live alongside one another. Rebuild instructions below use the file formats and executable names used by the experiments.

## Mac filter generation and verification

The development host was an Apple M1 MacBook Air, Darwin arm64, with Homebrew Rust 1.99.1 (LLVM 23.1.3), NumPy 2.5.4, SciPy 1.18.1, mpmath 1.3.0, Matplotlib 3.11.2, FFmpeg and MPFR. Use one Python environment containing these modules. The original Mac used its existing Python 3.10 mpmath for generation and the newer scientific Python for FFTs and SciPy. For the scripts needing both, it appended the pure-Python mpmath search path after importing the main interpreter. Seeded generators and binary coefficient files are included.

```sh
cd filter-design
cc -O3 -shared -fPIC -I/opt/homebrew/include -L/opt/homebrew/lib response.c -lmpfr -o /tmp/contour-os-response.so
python3 sweep.py
python3 generate.py
python3 validate.py
python3 enclose.py
python3 order.py
python3 alternatives.py
python3 ceiling.py
python3 fixed_guard.py
python3 temporal.py
python3 transition.py
python3 reuse.py
python3 fixtures.py /tmp/contour-os-fixtures
```

Set `CONTOUR_RESPONSE_LIB` to use an absolute shared-library path of your choice. The default is `/tmp/contour-os-response.so`. The [review-response reproduction guide](review-follow-up/README.md) covers the β=36 verification and new native experiments.

On Linux use the installed MPFR headers and linker location. response.c calls MPFR's cospi and sinpi. sweep.py uses a SciPy FFT for initial selection. generate.py evaluates the windowed sinc at 80 decimal digits and rounds once. response.c implements the independent 192-bit direct evaluation and the 160-bit FFT used by the enclosure and temporal probes.

## Kernels, music and correctness

```sh
cd convolution
RUSTFLAGS='-C target-cpu=native' cargo build --release --locked
curl -L --fail --silent --show-error https://librosa.org/data/audio/sorohanro_-_solo-trumpet-06.ogg -o /tmp/contour-os-trumpet.ogg
python3 accuracy.py make /tmp/contour-os-signals /tmp/contour-os-trumpet.ogg
python3 ../filter-design/program_signals.py /tmp/contour-os-trumpet.ogg
python3 fir_checks.py
python3 tone_floor.py
python3 dither.py
target/release/signal ../filter-design/coefficients/L4-N16385-B35.f64 4 /tmp/contour-os-signals/signals.f64 s4 32 /tmp/contour-os-signals/mac35-4-16385-s4.raw
python3 accuracy.py check /tmp/contour-os-signals mac35 16385 4 s4
```

For the B31 summation controls, change the coefficient file and use mac or pi as the output tag. For the B35 native files use beta35. The last three arguments to signal are the kernel, a comma-separated cycle of positive input-block sizes, and the destination. It flushes the FIR through the last complete phase group. A centered bank with N=LK+1 produces L−1 final zero samples after the last nonzero possible output. The sample reference uses exact input and coefficient doubles. The saved CSV includes hashes of complete signal intervals as well as selected independent high-precision comparisons. Raw music is regenerated from its published source. [Recording attribution](https://librosa.org/doc/1.0.0/auto_tutorials/01-intro/01-load.html)

## Physical A72

Use the dedicated user-owned Pi research directory. The measured copy contained crates/contour-dsp, crates/contourd/src/quantize.rs, research/01-from-pre-echo-to-a-pi-filter/convolution, the phase3 Python drivers, final coefficient files, and the generated fixtures directory. Build there on the native OS. Existing Cargo dependencies sufficed offline.

```sh
RUSTFLAGS='-C target-cpu=cortex-a72' cargo build --release --locked --offline -j2 --manifest-path research/01-from-pre-echo-to-a-pi-filter/convolution/Cargo.toml
ln -sfn research/01-from-pre-echo-to-a-pi-filter/convolution/target/release/interp-lab interp-lab
ln -sfn research/01-from-pre-echo-to-a-pi-filter/convolution/target/release/isolated isolated
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/matrix.py screen
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/matrix.py secondary
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/iterate.py wings
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/iterate.py paced
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/counters.py
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/queue.py queue
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/queue.py envelope
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/finalists.py sliding
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/finalists.py final s4 s4
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/soak.py 16385
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/limits.py
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/recovery.py
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/finalists.py single-core s4 s4
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/recovery.py same-length
python3 research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/recovery.py aggressive
```

The drivers expect fixtures/L-N.bin, for example fixtures/4-16385.bin. Run them sequentially. Matrix and soak drivers query the existing loopback MPD status and stop for active playback. They touch no PCM endpoint. The long-run result filenames are static, so use a fresh output directory for another run. Use the archived per-cohort patches when reproducing source-specific timings. Terminal output and environment traces use physical core numbers 1 and 2, the normal scheduler, a 1.5 GHz governor setting and a 64-frame or 32-frame input quantum at 2× or 4×.

## Data conventions

- **Time columns** are microseconds unless labeled otherwise. CPU columns are CPU seconds divided by simulated audio seconds. They can exceed one for a single thread if the configuration cannot keep up. The historical worker column name mentions warm-up. Only screen and secondary include warm-up CPU. All later datasets reset the worker clock at the first measured block.
- **screen.csv** uses N=8193 for centered and strict fixtures. Join screen-environment.jsonl by row position to distinguish them. Later phase-specific rows use the centered coefficient file identified by their driver.
- **paced** releases one input block per quantum. Its misses column counts completion after that quantum. **queue, envelope, final, single-core, soak, recovery and same-length** release period-sized bursts. Use late_at_2period and late_at_20ms for modeled queue deadlines. Their inherited misses column still compares each response from burst release with a single quantum and is unsuitable as an underrun count.
- **Period model** uses P=max(128, floor(Fout/500)), with deadlines at (2P+jB)/Fout for output block j of B frames. The steady-state comparison uses 20 ms instead of 2P/Fout. The existing PCM can negotiate other periods. The model tests CPU scheduling and buffer assumptions.
- **PMU** rows are whole userspace-process counts, including setup, for 2,000 blocks of 32 input frames. Divide by 64,000 input or 256,000 output stereo frames. Counters reported 100% active time. Instruction tests execute 32 million test instructions.
- **Echo and numerical** levels use digital peak one or the probe reference indicated. Power ratios use 10 log10 and amplitude ratios 20 log10. Peak-to-peak ripple and absolute deviation from unity are stored separately. A lower bound on attenuation is positive in dB. Image level is signed dB.

## Rebuild tables and figures

From optimization, run `python3 accumulation.py`, `python3 frontier.py`, `python3 envelopes.py`, `python3 peq.py`, `python3 summarize.py`, and `python3 figures.py` after collecting the corresponding inputs. envelopes.py independently reconstructs the queue excursions from all four compressed traces and checks the counts and worst reserve against the native recorder. The archived per-cohort patches identify changes to scheduling and kernel code across iterations. [Benchmark revisions](pi4-benchmarks/revisions/README.md)

## Additional native controls

With the final release binaries on PATH, the lane experiment runs `interp-lab fixtures/4-8193.bin 4 48000 32 KERNEL SPLIT 500 0 0` for s4, output-lanes and phase-lanes, with single and channel splits, three times. Its headerless rows have the first 21 fields of final.csv. For compact versus circular history, run `taskset -c 2 history fixtures/4-N.bin` for N of 2,049, 16,385 and 65,537 three times. It prints length, layout, time per block and checksum. For underflow, run `taskset -c 2 denormal fixtures/4-16385.bin`. Its columns give initial FPCR, flush setting, input bit pattern, µs, copied output bits and interpolated output bits. For frozen-input timing, isolated takes coefficient file, factor, input frames per block, kernel and block count. It prints length, factor, block size, kernel, iterations, µs per block and checksum.

The accuracy corpus is regenerated once and used on both machines without transcoding. To reproduce the native variable-block comparison, render each finalist with signal twice using block patterns `32` and `1,5,7,31,67`, then compare the output files byte for byte, including the flush. Repeat the 192-bit check for β=36 on the Mac using the mac36 tag. Building the research crate with Cargo tests runs the imported production quantizer tests. fir_checks.py supplies the separate impulse, arithmetic-order, signed-zero copy and flush assertions.
