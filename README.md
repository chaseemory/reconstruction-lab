# Reconstruction Lab

**How accurately can we reconstruct the waveform between audio samples, what does that accuracy cost, and where do the returns from additional computation end?**

This project began with a relatively modest question about pre-echo in digital reconstruction filters. Purifi showed how passband ripple can create faint copies of a transient before and after it. We wanted to see how far we could push those echoes down with an oversampling filter that could run on a Raspberry Pi 4 for Contour. [Purifi’s pre-echo article](https://purifi-audio.com/blog/tech-notes-1/dac-filters-pre-echo-26)

What followed was a somewhat disproportionate investigation into windowed-sinc interpolation, million-tap filters, SIMD optimization, the limitations of double precision, and eventually exact wide-integer convolution using floating-point matrix hardware. At various points, the limiting factor was computational throughput, coefficient representation, accumulation order, output rounding, and our increasingly unreasonable expectations of reconstruction accuracy.

[Research index](research/README.md) · [Reproduce the experiments](REPRODUCE.md) · [Coefficient catalog](coefficients/README.md) · [Original research brief](research/oversampling/BRIEF.md)

## 1. From pre-echo to a filter the Pi could run

We settled on a **single-stage, Nyquist-centered Kaiser-windowed sinc** after comparing windows, transition widths, passband ripple and stopband rejection. The centered sinc gave us an exact copy of every original sample at its delayed output position. It also reached roughly 320 dB of stopband rejection at the same preserved edge with about half the taps of a design whose stopband started at Nyquist. Input tones very close to Nyquist still produced image energy in the transition. [Window and transition study](research/oversampling/phase1_filter_design/FINDINGS.md)

Purifi’s smooth pulse has very little energy near the band edge, so it barely excites the usual ringing. On that probe, two matched Kaiser designs had **15–16.5 dB less peak pre-echo** than their equiripple counterparts at essentially the same peak ripple. On a burst near the preserved edge, that advantage nearly vanished. Where the ripple falls in frequency and where the input has energy both matter. [Broadband pre-echo measurements](research/oversampling/FINAL_REPORT.md#broadband-pre-echo) · [Review and follow-up](research/oversampling/OPUS_REBUTTAL.md)

![Matched equiripple and Kaiser filters show different broadband pulse residuals at similar peak passband ripple](research/oversampling/phase4_optimization/matched-echo.png)

On the **Pi 4**, the revised NEON kernel ran the 16,385-tap stereo 48 → 192 kHz filter on one worker with 128 active EQ bands. In a five-minute trial, P99 compute time was **357 µs in a 667 µs block interval**. Native profiling caught a redundant check in the tap loop that the Mac timings had missed. On the **M1**, Accelerate used AMX matrix instructions for FP64 convolution. At 1,048,577 taps, summing from the small outer taps inward brought peak error down from **5.09 × 10⁻¹⁴ to 2.81 × 10⁻¹⁶ of full scale**. One worker computed a stereo block in 18.09 ms against a 21.33 ms playback interval in the matched timing series. [Pi measurements](research/oversampling/FINAL_REPORT.md#post-review-addendum) · [M1 length sweep](research/oversampling/apple_M1.md) · [AMX and accumulation order](research/oversampling/apple_M1_AMX.md)

At this point, a Raspberry Pi reconstruction project had somehow acquired a million-tap filter.

## 2. What a million taps actually bought

Once the M1 could run it, we tested whether a million taps made intersample transients more accurate. Across **916 matched cases** inside the 65,537-tap filter’s verified passband, the longer filter improved the mathematical approximation below the rounding floor. Realized FP64 waveform and timing accuracy showed no consistent improvement.

| Measurement | 65,537 taps | 1,048,577 taps |
|---|---:|---:|
| Median waveform RMS error in the common passband, as a fraction of full scale | 1.280 × 10⁻¹⁷ | 1.282 × 10⁻¹⁷ |
| Worst crest displacement in the common passband | 1.82 attoseconds | 1.29 attoseconds |
| Verified passband edge at 48 kHz | 23,865.23 Hz | 23,991.58 Hz |
| Group delay at 48 kHz | 42.67 ms | 682.67 ms |

The extra taps bought **126.34 Hz of verified passband**. On a burst reaching 23,990 Hz, the shorter filter moved the crest 686 ns early. The million-tap filter held it within 0.01 attoseconds of the reference and cut peak waveform error from 0.165 to 2.49 × 10⁻¹⁶ of full scale. Independent response calculations traced the shorter filter’s shift to spectral images in the transition. [Transient reconstruction report](research/oversampling/TRANSIENT_RECONSTRUCTION.md) · [Analytical references and timing validation](research/oversampling/transient_reconstruction/README.md)

![Waveforms and magnified reconstruction residuals in the common passband and near Nyquist](research/oversampling/transient_reconstruction/waveforms.png)

## 3. One prototype for 2×, 4×, 8× and 16×

With the same support in input time, taking every eighth, fourth, second or first coefficient of a 16× master gave **bit-identical dense taps** to independently generating each factor. Each factor retained the exact original-sample copy and the same normalized passband edge. Packed sums and differences needed their own check. A dense β=36.03125 master gave at least **327.43 dB** of rejection across all four factors after offline packing. Directly rounding a β=36 packed companion from high precision reproduced the existing 4× deployment bank byte for byte. [Canonical coefficient study](research/oversampling/CANONICAL_KERNEL_REUSE.md)

## 4. The shortest filter that makes FP64 the bottleneck

The million-tap result suggested a new question. **How few taps could we get away with before the filter itself became the main source of error?**

We searched filter lengths and window parameters and verified the bounds over continuous frequency intervals using the coefficients the kernel actually reads. To preserve **20 kHz at 44.1 kHz input**, the shortest design found at the −320 dB coefficient target had **3,841 taps at 16×**. The **4,097-tap** design met −330 dB passband-error and stopband-leakage bounds across all four factors and put finite-filter error below arithmetic error on the exact-edge probe. It used **93.75% fewer folded products** than the 65,537-tap reference and about **10% of one Pi core** in a one-minute stereo 48 → 768 kHz trial, with zero late blocks. [Minimum-cost study](research/oversampling/minimum_cost/README.md) · [Bandwidth versus tap count](research/oversampling/minimum_cost/FRONTIER.md)

![Minimum-cost filter length and arithmetic frontier](research/oversampling/minimum_cost/frontier.png)

The 4,097-tap design gave nearly the same median waveform error as the long reference on the exact-edge probe. The 3,841-tap design still showed a small, repeatable error penalty on some in-band waveforms. Across the shortened profiles, shared-dither tests against the long reference found zero differing in-band 24-bit codes in both the independent quantizer and Contour’s device quantizer. [Matched transient and dither measurements](research/oversampling/minimum_cost/README.md#transients-echo-and-the-output-floor)

## 5. How much bandwidth fits on one Pi 4 core?

In paced stereo 48 → 768 kHz trials on one physical Cortex-A72 core, **98.09% of input Nyquist** took **51.75% CPU** and **98.85%** took **84.64%**. That extra **182.4 Hz** cost nearly 33 percentage points of a core. The 99% design missed 148 deadlines in a 20-second trial, and a concurrent Rust build caused the otherwise qualified 98.09% configuration to fall behind. We timed standalone interpolation from each scheduled release and independently checked accuracy at the exact passband edge. All four qualified designs kept effective coefficient passband error and stopband leakage below −330 dB at 2×, 4×, 8× and 16×. [Single-core bandwidth study and native traces](research/oversampling/pi4_bandwidth/README.md)

| Metric | Light | Standard | Intense |
|---|---:|---:|---:|
| Prototype taps at 16× | 4,097 | 19,777 | 65,537 |
| Preserved Nyquist bandwidth | 90.703% | 98.09% | 99.4385% |
| Passband edge at 44.1 kHz | 20,000 Hz | 21,629 Hz | 21,926 Hz |
| Passband edge at 48 kHz | 21,769 Hz | 23,542 Hz | 23,865 Hz |
| Maximum passband amplitude error | −330.26 dB | −330.07 dB | −325.36 dB |
| Maximum stopband leakage | −330.26 dB | −330.68 dB | −325.36 dB |
| Group delay at 48 kHz | 2.67 ms | 12.88 ms | 42.67 ms |
| Pi 4 compute demand at 16× | 10.1% | 51.75% | 167% |

CPU percentages use one core as the reference. Light and Standard were measured in paced streaming trials. Intense was measured in an unpaced compute benchmark. [Profile definitions](research/oversampling/arithmetic_vi/METHODS.md) · [Matched hardware cost](research/oversampling/minimum_cost/README.md#what-the-hardware-can-do)

![Measured CPU cost and release-to-finish latency](research/oversampling/pi4_bandwidth/pi-streaming.png)

We later ran Standard on the Pi through a USB DAC at 768 kHz with 30 output-rate FP64 EQ bands, one moving band and a spectrum viewer. In a 90-second Contour application trial, playback and drain completed with **zero underruns**. The separate FIR worker and ALSA/EQ worker together used about **1.10 core-equivalents**.

The original objective had been achieved. Naturally, we kept going.

## 6. Why accurate samples can still shift a transient

Differentiation amplifies high-frequency residuals, and a shallow crest can move a long way for a tiny change in slope. We isolated coefficient rounding, runtime arithmetic and output rounding with an exact dot-product reference and a separately rounded ideal waveform. Compensating just four of Standard’s 618 folded rows lowered the worst historical crest displacement from **1.95 to 1.12 attoseconds** for **8.3% more warmed M1 CPU time**. It reduced arithmetic RMS in all 1,527 expanded in-band cases. A deliberately shallow held-out crest moved farther, from **1.52 to 1.84 femtoseconds**. [Arithmetic study and timing limits](research/oversampling/arithmetic_vi/README.md)

For waveform error `e` and reference waveform `x`, crossing displacement is approximately `−e/x′`, crest displacement is `−e′/x″`, and maximum-slope displacement is `−e″/x‴`. Small denominators make those features sensitive to tiny errors. Even rounding the ideal waveform directly to FP64 left worst-case displacements of **0.762 attoseconds** at a crest and **39.4 attoseconds** at a maximum-slope point in the historical cases. [Measurement definitions and correctly rounded controls](research/oversampling/arithmetic_vi/METHODS.md)

![Derivative-weighted residual energy and timing error attribution](research/oversampling/arithmetic_vi/timing-mechanism.png)

## 7. Beyond Binary64

Wider arithmetic exposed the finite filter again, so we retuned it at Standard’s bandwidth. A 23,841-tap filter with **66-bit inputs, 88-bit coefficients and 88-bit output** used exact integer convolution. We split the inputs and coefficients into 22-bit digits, then used Accelerate to compute twelve digit-pair dot products per phase. A bound on each coefficient column guaranteed that every product and partial sum was an exactly representable integer in FP64. Integer recombination kept the full sum until the final rounding. [Exactness proof and architecture](research/oversampling/beyond_binary64/ARCHITECTURE.md)

That design took all three historical timing features below **−330 dB relative to the 48 kHz input sample interval**, reducing the worst crest displacement to **14.4 yoctoseconds**. It cost **6.59×** as much warmed M1 CPU time as outside-in FP64 and met all 1,875 block deadlines in a 20-second compute trial. Q80 went further in a short render-ahead trial, sustaining a modeled queue with at least 110 ms in reserve. Q96 fell behind. Rounding the ideal waveform directly showed how much precision the timing metrics could require on their own. The tested −330 dB maximum-slope target needed 72 signed fixed-point bits, while waveform RMS needed 55. [Beyond Binary64 results](research/oversampling/beyond_binary64/README.md) · [Precision thresholds](research/oversampling/beyond_binary64/precision-thresholds.csv) · [Full numerical comparison](research/oversampling/beyond_binary64/architecture-comparison.csv)

![Measured timing and derivative error against warm M1 cost](research/oversampling/beyond_binary64/cost-frontier.png)

All of the following designs preserve 98.09% of input Nyquist. The table shows the worst per-case waveform RMS and normalized crest timing errors in each cohort.

| Implementation | 16× taps | Waveform RMS error | Normalized crest timing error | Relative warmed M1 CPU cost |
|---|---:|---:|---:|---:|
| FP64 Standard | 19,777 | −327.5 dBFS | −260.6 dB | 1× |
| Q66 × Q88 | 23,841 | −401.0 dBFS | −363.2 dB | 6.59× |
| Q80 | 26,913 | −459.1 dBFS | −403.4 dB | 9.32× |
| Q96 | 36,097 | −555.8 dBFS | −496.6 dB | 18.48× |
| Q128 diagnostic | 48,417 | −745.0 dBFS | −690.5 dB | — |

The first four rows use the matched 141-case historical cohort. Q128 uses a separate 14-case diagnostic cohort and is not a directly matched comparison. No native M1 runtime cost is reported for that Q128 configuration. [Numerical and cost results](research/oversampling/beyond_binary64/README.md)

In the separate 14-case Q128 diagnostic, one independently verified crest displacement was **6.1981 × 10⁻⁴⁰ seconds**. Independent multiprecision root evaluation differed by about 5.8 × 10⁻⁵³ seconds. That displacement belongs to the mathematical waveform. We had run out of useful SI prefixes long before running out of mathematical questions. [Diagnostic data](research/oversampling/beyond_binary64/deep-summary.csv) · [Independent root checks](research/oversampling/beyond_binary64/root-validation.csv)

## 8. Ordinary Decibels

Six conventional DAC filter models put the extreme-precision work in context. On 20 kHz transients, two sharp filters with matched magnitude responses moved the worst tracked crest by **0.34 ns** in linear phase and **19.3 µs** in minimum phase under the same DC-delay convention. On real music, actual SoX VHQ and Standard differed on **0.125% of 24-bit codes** with a 20 kHz source limit and **94.66%** with the excerpts’ original bandwidth. The measured differences depend on how much of the source falls in the transition. [Ordinary Decibels](research/oversampling/ordinary_decibels/README.md) · [DAC datasheet survey](research/oversampling/ordinary_decibels/SURVEY.md) · [Eight-path comparison](research/oversampling/ordinary_decibels/comparison.csv)

## What actually reaches the DAC?

After investigating waveform errors spanning hundreds of decibels, we returned to integer PCM. We applied identical TPDF dither draws to each render before quantizing it.

| Implementation | Different 24-bit codes vs. outside-in FP64 | Different 32-bit codes vs. outside-in FP64 |
|---|---:|---:|
| FP64 four-row compensation | 0 | 6 |
| Mixed Q66 × Q88 | 0 | 8 |
| Ideal analytical reconstruction | 0 | 8 |

Each comparison contains **209,190,912 paired quantization draws per format** from 1,024 dither realizations over the same periodic in-band signals and offsets. Every changed 32-bit code differed by one step. The mixed-width and analytical renders changed exactly the same eight codes, four upward and four downward. Four-row compensation matched the analytical reference on five of those eight changes and changed one additional code. The transition-region burst from the million-tap study produced far more differences at 24 bits. [Paired PCM results](research/oversampling/beyond_binary64/dither-summary.csv) · [Individual code changes](research/oversampling/beyond_binary64/dither-locations.csv) · [Million-tap quantization tests](research/oversampling/transient_reconstruction/quantization.csv)

### A more practical problem

Intersample overshoot matters rather more in an actual playback chain. Even after a 2 dB pad, flat 4× reconstruction pushed 13 stereo frames above full scale across seven of 91 complete recordings. [Whole-track headroom and limiter study](research/oversampling/CLIPPING_HEADROOM_FOLLOWUP.md)

For ordinary Contour playback, we’d keep the FP64 windowed-sinc interpolator. After working through every stage from the mathematical filter to the final dithered samples, we could put a number on what wider arithmetic bought us and what made it to PCM.

**We spent an extraordinary amount of computational effort establishing exactly how much computational effort we didn't need to spend.**

The research was worth doing anyway.

## Working in the lab

Run `python3 tools/check_banks.py` from the repo root to verify the archived coefficient hashes and rebuild the two canonical layouts in temporary storage. The study directories contain the reference generators, native kernels, timing traces and per-case error data. Some historical reruns require the original Contour checkout or the target hardware. [Reproduction guide](REPRODUCE.md) · [Research index](research/README.md) · [Import record](references/IMPORT.md)

Released under [GPL-3.0-or-later](LICENSE).
