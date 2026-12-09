# Physical Pi 4 qualification

> **Historical recommendation.** The compact shapers tested on the physical Pi document the decision at this stage. Lab XI Part II supersedes that selection with TPDF, Gentle, Deep and Rontist. [Final comparison](../../11-the-last-stand-of-noise-shaping/part-ii/README.md) · [Current implementation package](../../11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

The quantizer ran on a 1.5 GHz Raspberry Pi 4 Model B Rev 1.2. The SMSL USB AUDIO device provided the playback clock. Eight ordinary playback runs and twelve numerical capture runs completed without an ALSA XRUN. The tests cover two meaningful boundaries: the integer words accepted by ALSA and the scheduling of the actual USB playback stream. An analog residual, effective analog bit depth or an electrical capture of the USB packets would require separate instrumentation. [Chapter results and recommendation](../README.md#physical-raspberry-pi-4-and-smsl-usb-playback) · [Machine and source fingerprints](host.json)

## What went through the device

Core 1 maintained the input history and ran the existing packed 19,777-tap Standard outside-in FIR. Core 2 ran 12 Contour stereo bell filters with a center-frequency update every 4,096 output frames. Core 3 ran the stereo NEON quantizer, independent per-channel TPDF, significant-bit alignment and a peak check. Core 0 submitted 2,048-frame blocks via blocking ALSA writes. The ordinary Linux scheduler and performance governor were used. Contour continued to own the user's other output; the research executable opened the free SMSL directly. It used the same Contour DSP revision as the M1 experiments. [Source hashes](host.json) · [Native pipeline](usb_pipeline.cpp)

A preallocated ring bounds the distance from the FIR producer to the ALSA consumer. Before the first write, the writer waits for a full software ring. It subsequently runs against the DAC clock. The long runs used 32 software blocks (85.33 ms at 768 kHz) and an actual 16,384-frame ALSA buffer (21.33 ms). The long-run quantizer instrumentation includes the final PCM conversion and peak scan. The USB samples use the real post-PEQ waveform, with peak delivered level below −97 dBFS over all ordinary runs. The separate full-amplitude and music fixtures exercise numerical behavior without playing loud test signals. [Actual negotiated rates, format and alternate setting](usb-negotiated.json) · [Playback measurements](usb-playback.csv)

The per-block trace records each stage's wall time, the monotonic time at quantizer completion and ALSA acceptance relative to writer start, ready inventory and device delay. Thread CPU includes coordination and is divided by audio duration. A queue wait and an ALSA XRUN are different events. The recoverable 60 ms positive control demonstrated that the XRUN counter detects a real playback interruption. Samples accepted around a deliberate XRUN do not establish continuous delivery. Ordinary and capture runs required no recovery. Telemetry samples were taken about once per second. Parts of the isolated campaign overlapped fixture transfer and a low-priority build confined to core 0. The USB campaign began after the isolated worker finished. A short diagnostic build also ran on core 0 during early USB tests. Background services remained active. [Raw block traces](traces/) · [Thermal/frequency observations](usb-telemetry.csv) · [Controlled worker stall](reservoir-control.csv)

## Numerical evidence

- The Pi processed identical binary64 words and seeds with different block partitioning. Every output hash matched the M1, including the original twelve fingerprint cases. The Mac measured the returned Pi integers with both calibrated chapter meters. This cohort uses 262,144-frame records for the analytical and music signals. The seven-excerpt M1 study is broader than the two-excerpt Pi replay. [Code comparisons](numeric-hashes.csv) · [Noise bands](native-noise.csv)
- For each of the three designs at both rates and both depths, the hardware pipeline retained the **first 262,144 stereo post-PEQ frames and their corresponding successful ALSA writes**. No additional quantization occurred in the meter. The 24-bit codes were recovered from the upper 24 bits; all low bits were checked. The M1 reproduced all **6,291,456 channel codes** from those exact post-PEQ inputs. The primary and independent analysis filters agreed to within 0.22 dB across all twelve runs. [Capture runs](capture-runs.csv) · [USB-bound PCM error and hashes](usb-noise.csv)
- Peak gain and the 40 kHz guard are transfer-function properties previously checked on the stored coefficients. The physical follow-up measures the realized spectra and checks coefficient and output identity. At 768 kHz/32 bits the compact, lower-gain and deep designs produced about −181.15, −182.33 and −176.28 dBFS full-band RMS respectively. Lower audible-band error can come with higher total output noise. [Measured bands](usb-noise.csv) · [Shortlisted coefficient evidence](../verification.csv)
- For three clipped frames in the 768 kHz/32-bit near-rail control, the squared segment-window weights at the events ranged from approximately 5 × 10⁻²⁰ to 4 × 10⁻⁵ of the window mean. The sin²⁴ meter and low-pass time-domain meter therefore give very different results on this nonstationary record. The second channel remained below the rail. [Event weights](clip-events.csv) · [Per-channel comparison](clip-meters.csv)

## Reproduce

From this directory, the archived evidence check needs Python's standard library. It validates the hash cohorts, unclipped numerical control comparisons, measured rate and running USB state, trace lengths, maxima, deadline counts and reference fingerprints.

```sh
python3 verify.py
```

For a full replay, first follow the [chapter build and music instructions](../REPRODUCE.md) through generation of Standard lanes, the native reconstruction source, and the scratch Rust PEQ wrapper. Use a fresh private stage directory with the same environment variables. The optional music path contains the authorized private Lab IX FP64 excerpts. Without it, the analytical experiments work independently; the archived cohort check expects the original music cases.

```sh
python3 prepare.py "$STAGE" --contour "$CONTOUR_ROOT"
python3 fixtures.py "$STAGE/inputs" --music "$IX_TMP"
python3 alternatives.py "$STAGE/banks"
```

Copy the staged files to a private folder on a 64-bit Pi. Its dependencies are GNU C++, ALSA development headers, Python 3.10+, Rust with the matching Cargo dependencies available offline, MPD's mpc status client and permission to read per-thread user PMU events. No NumPy or SciPy installation is necessary on the Pi. From the stage directory build:

```sh
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread bench.cpp -o bench
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -shared -fPIC kernel.cpp -o kernel.so
g++ -O3 -std=c++17 -mcpu=cortex-a72 -Drun=fir_run -c interpolate.cpp -o interpolate.o
cargo build --release --offline --manifest-path eq/Cargo.toml -j 1
g++ -O3 -std=c++17 -mcpu=cortex-a72 -ffp-contract=off -pthread usb_pipeline.cpp interpolate.o -L eq/target/release '-Wl,-rpath,$ORIGIN/eq/target/release' -lpeq_ix -lasound -o pipeline
ln -sf pipeline capture-pipeline
ln -sf pipeline reservoir-pipeline
python3 host.py
python3 numeric.py
python3 worker.py
```

The isolated campaign pins the thread to core 3. Its 32 configurations cover 8× and 16×, scalar split FP64, fixed-point with 40 fractional bits, stereo NEON, block size and paced versus unpaced execution. The driver reports user-mode hardware cycles and retired instructions read around the timed loop. CPU occupancy also includes system time. The positive-control and capture instrumentation in the shared USB source is disabled unless its environment variables are set. [Worker results](worker.csv)

For physical runs use an idle SMSL exposed as **hw:CARD=AUDIO,DEV=0**. The calling process needs access to the ALSA audio group. We ran as the research user with that group for this invocation. The py drivers check MPD and device availability before each run. The reservoir experiment deliberately interrupts only its own low-level test stream.

```sh
taskset -c 0 python3 playback.py
taskset -c 0 python3 capture.py
taskset -c 0 python3 reservoir.py
```

Return the native stage's `results`, `returned` and `capture` directories to a private Mac scratch directory, preserving the exact local `inputs` and `banks` from staging. From a disposable research checkout, copy the result CSVs and JSONs here and compressed traces into `traces/`. Set `OPENBLAS_NUM_THREADS=1` and run:

```sh
python3 analyze.py "$STAGE/inputs" "$OBSERVED"
python3 rails.py "$STAGE/inputs" "$OBSERVED"
python3 capture_analysis.py "$OBSERVED/capture" "$STAGE/banks"
python3 verify.py
python3 plot.py
```

The archive contains timings, statistics and digests. Private music, returned per-sample music residuals, generated code binaries and the production DSP source live outside the public research repository.
