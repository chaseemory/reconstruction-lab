# Reconstruction Lab

**How accurately can we reconstruct the waveform between audio samples, what does that accuracy cost, and where do the returns from additional computation end?**

*Diminishing returns, undiminished enthusiasm.*

This project began with a relatively modest question about pre-echo in digital reconstruction filters. Purifi showed how passband ripple can create faint copies of a transient before and after it. We wanted to see how far we could push those echoes down with an oversampling filter that could run on a Raspberry Pi 4 for Contour. [Purifi’s pre-echo article](https://purifi-audio.com/blog/tech-notes-1/dac-filters-pre-echo-26)

What followed was a somewhat disproportionate investigation into windowed-sinc interpolation, million-tap filters, SIMD optimization, the limitations of double precision, and eventually exact wide-integer convolution using floating-point matrix hardware. At various points, the limiting factor was computational throughput, coefficient representation, accumulation order, output rounding, and our increasingly unreasonable expectations of reconstruction accuracy.

Much of this investigation ran on a fanless M1 MacBook Air, now affectionately known as the **Rontism Reactor Mark I**. It was purchased for considerably less ambitious purposes.

[Browse the eleven research chapters](research/README.md) · [Reproduce the experiments](REPRODUCE.md) · [Coefficient catalog](coefficients/README.md) · [Original research brief](research/01-from-pre-echo-to-a-pi-filter/BRIEF.md)

### The practical outcome

- A single-stage FP64 windowed-sinc interpolator whose Standard coefficient bank preserves 98.09% of input Nyquist with approximately −330 dB maximum passband amplitude error and stopband leakage.
- Real-time 16× stereo USB playback on a Raspberry Pi 4. The research pipeline ran Standard interpolation and 12 bands of Contour EQ at the output rate. [Physical playback trials](research/09-the-quantizer-strikes-back/pi4/usb-playback.csv)
- Four independently characterized quantization modes at 16×, ranging from ordinary TPDF to approximately −330 dBFS whole-source-band noise shaping at both 24 and 32 significant bits.
- A way to predict timing error from the quantization-noise spectrum and the local shape of a transient, tested on held-out signals. [Predicted and measured displacements](research/11-the-last-stand-of-noise-shaping/part-ii/figures/prediction.png)
- Reproducible experiments exploring numerical accuracy far beyond the requirements of ordinary audio playback.

The implementation is considerably simpler than the investigation that produced it. This README documents how we got there.

## 1. From pre-echo to a filter the Pi could run

We settled on a **single-stage, Nyquist-centered Kaiser-windowed sinc** after comparing windows, transition widths, passband ripple and stopband rejection. The centered sinc gave us an exact copy of every original sample at its delayed output position. It also reached roughly 320 dB of stopband rejection at the same preserved edge with about half the taps of a design whose stopband started at Nyquist. Input tones very close to Nyquist still produced image energy in the transition. [Window and transition study](research/01-from-pre-echo-to-a-pi-filter/filter-design/FINDINGS.md)

Purifi’s smooth pulse has very little energy near the band edge, so it barely excites the usual ringing. On that probe, two matched Kaiser designs had **15–16.5 dB less peak pre-echo** than their equiripple counterparts at essentially the same peak ripple. On a burst near the preserved edge, that advantage nearly vanished. Where the ripple falls in frequency and where the input has energy both matter. [Broadband pre-echo measurements](research/01-from-pre-echo-to-a-pi-filter/README.md#broadband-pre-echo) · [Review and follow-up](research/01-from-pre-echo-to-a-pi-filter/review-follow-up/REPORT.md)

![Matched equiripple and Kaiser filters show different broadband pulse residuals at similar peak passband ripple](research/01-from-pre-echo-to-a-pi-filter/optimization/matched-echo.png)

On the **Pi 4**, the revised NEON kernel ran the 16,385-tap stereo 48 → 192 kHz filter on one worker with 128 active EQ bands. In a five-minute trial, P99 compute time was **357 µs in a 667 µs block interval**. Native profiling caught a redundant check in the tap loop that the Mac timings had missed. On the **M1**, Accelerate used AMX matrix instructions for FP64 convolution. At 1,048,577 taps, summing from the small outer taps inward brought peak error down from **5.09 × 10⁻¹⁴ to 2.81 × 10⁻¹⁶ of full scale**. One worker computed a stereo block in 18.09 ms against a 21.33 ms playback interval in the matched timing series. [Pi measurements](research/01-from-pre-echo-to-a-pi-filter/README.md#post-review-addendum) · [M1 length sweep](research/01-from-pre-echo-to-a-pi-filter/apple-silicon/REPORT.md) · [AMX and accumulation order](research/01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/REPORT.md)

At this point, a Raspberry Pi reconstruction project had somehow acquired a million-tap filter.

## 2. What a million taps actually bought

Once the M1 could run it, we tested whether a million taps made intersample transients more accurate. Across **916 matched cases** inside the 65,537-tap filter’s verified passband, the longer filter improved the mathematical approximation below the rounding floor. Realized FP64 waveform and timing accuracy showed no consistent improvement.

| Measurement | 65,537 taps | 1,048,577 taps |
|---|---:|---:|
| Median waveform RMS error in the common passband, as a fraction of full scale | 1.280 × 10⁻¹⁷ | 1.282 × 10⁻¹⁷ |
| Worst crest displacement in the common passband | 1.82 attoseconds | 1.29 attoseconds |
| Verified passband edge at 48 kHz | 23,865.23 Hz | 23,991.58 Hz |
| Group delay at 48 kHz | 42.67 ms | 682.67 ms |

The extra taps bought **126.34 Hz of verified passband**. On a burst reaching 23,990 Hz, the shorter filter moved the crest 686 ns early. The million-tap filter held it within 0.01 attoseconds of the reference and cut peak waveform error from 0.165 to 2.49 × 10⁻¹⁶ of full scale. Independent response calculations traced the shorter filter’s shift to spectral images in the transition. [Transient reconstruction report](research/02-what-a-million-taps-bought/README.md) · [Analytical references and timing validation](research/02-what-a-million-taps-bought/REPRODUCE.md)

![Waveforms and magnified reconstruction residuals in the common passband and near Nyquist](research/02-what-a-million-taps-bought/waveforms.png)

## 3. One prototype for 2×, 4×, 8× and 16×

With the same support in input time, taking every eighth, fourth, second or first coefficient of a 16× master gave **bit-identical dense taps** to independently generating each factor. Each factor retained the exact original-sample copy and the same normalized passband edge. Packed sums and differences needed their own check. A dense β=36.03125 master gave at least **327.43 dB** of rejection across all four factors after offline packing. Directly rounding a β=36 packed companion from high precision reproduced the existing 4× deployment bank byte for byte. [Canonical coefficient study](research/03-one-prototype-for-2x-4x-8x-and-16x/README.md)

## 4. The shortest filter that makes FP64 the bottleneck

The million-tap result suggested a new question. **How few taps could we get away with before the filter itself became the main source of error?**

We searched filter lengths and window parameters and verified the bounds over continuous frequency intervals using the coefficients the kernel actually reads. To preserve **20 kHz at 44.1 kHz input**, the shortest design found at the −320 dB coefficient target had **3,841 taps at 16×**. The **4,097-tap** design met −330 dB passband-error and stopband-leakage bounds across all four factors and put finite-filter error below arithmetic error on the exact-edge probe. It used **93.75% fewer folded products** than the 65,537-tap reference and about **10% of one Pi core** in a one-minute stereo 48 → 768 kHz trial, with zero late blocks. [Minimum-cost study](research/04-shortest-fp64-limited-filter/README.md) · [Bandwidth versus tap count](research/04-shortest-fp64-limited-filter/FRONTIER.md)

![Minimum-cost filter length and arithmetic frontier](research/04-shortest-fp64-limited-filter/frontier.png)

The 4,097-tap design gave nearly the same median waveform error as the long reference on the exact-edge probe. The 3,841-tap design still showed a small, repeatable error penalty on some in-band waveforms. Across the shortened profiles, shared-dither tests against the long reference found zero differing in-band 24-bit codes in both the independent quantizer and Contour’s device quantizer. [Matched transient and dither measurements](research/04-shortest-fp64-limited-filter/README.md#transients-echo-and-the-output-floor)

## 5. How much bandwidth fits on one Pi 4 core?

In paced stereo 48 → 768 kHz trials on one physical Cortex-A72 core, **98.09% of input Nyquist** took **51.75% CPU** and **98.85%** took **84.64%**. That extra **182.4 Hz** cost nearly 33 percentage points of a core. The 99% design missed 148 deadlines in a 20-second trial, and a concurrent Rust build caused the otherwise qualified 98.09% configuration to fall behind. We timed standalone interpolation from each scheduled release and independently checked accuracy at the exact passband edge. All four qualified designs kept effective coefficient passband error and stopband leakage below −330 dB at 2×, 4×, 8× and 16×. [Single-core bandwidth study and native traces](research/05-bandwidth-on-one-pi4-core/README.md)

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

CPU percentages use one core as the reference. Light and Standard were measured in paced streaming trials. Intense was measured in an unpaced compute benchmark. [Profile definitions](research/06-why-accurate-samples-can-shift-a-transient/METHODS.md) · [Matched hardware cost](research/04-shortest-fp64-limited-filter/README.md#what-the-hardware-can-do)

![Measured CPU cost and release-to-finish latency](research/05-bandwidth-on-one-pi4-core/pi-streaming.png)

We later ran Standard on the Pi through a USB DAC at 768 kHz with 30 output-rate FP64 EQ bands, one moving band and a spectrum viewer. In a 90-second Contour application trial, playback and drain completed with **zero underruns**. The separate FIR worker and ALSA/EQ worker together used about **1.10 core-equivalents**.

The original objective had been achieved. Naturally, we kept going.

## 6. Why accurate samples can still shift a transient

Differentiation amplifies high-frequency residuals, and a shallow crest can move a long way for a tiny change in slope. We isolated coefficient rounding, runtime arithmetic and output rounding with an exact dot-product reference and a separately rounded ideal waveform. Compensating just four of Standard’s 618 folded rows lowered the worst historical crest displacement from **1.95 to 1.12 attoseconds** for **8.3% more warmed M1 CPU time**. It reduced arithmetic RMS in all 1,527 expanded in-band cases. A deliberately shallow held-out crest moved farther, from **1.52 to 1.84 femtoseconds**. [Arithmetic study and timing limits](research/06-why-accurate-samples-can-shift-a-transient/README.md)

For waveform error `e` and reference waveform `x`, crossing displacement is approximately `−e/x′`, crest displacement is `−e′/x″`, and maximum-slope displacement is `−e″/x‴`. Small denominators make those features sensitive to tiny errors. Even rounding the ideal waveform directly to FP64 left worst-case displacements of **0.762 attoseconds** at a crest and **39.4 attoseconds** at a maximum-slope point in the historical cases. [Measurement definitions and correctly rounded controls](research/06-why-accurate-samples-can-shift-a-transient/METHODS.md)

![Derivative-weighted residual energy and timing error attribution](research/06-why-accurate-samples-can-shift-a-transient/timing-mechanism.png)

## 7. Beyond Binary64

Wider arithmetic exposed the finite filter again, so we retuned it at Standard’s bandwidth. A 23,841-tap filter with **66-bit inputs, 88-bit coefficients and 88-bit output** used exact integer convolution. We split the inputs and coefficients into 22-bit digits, then used Accelerate to compute twelve digit-pair dot products per phase. A bound on each coefficient column guaranteed that every product and partial sum was an exactly representable integer in FP64. Integer recombination kept the full sum until the final rounding. [Exactness proof and architecture](research/07-beyond-binary64/ARCHITECTURE.md)

That design took all three historical timing features below **−330 dB relative to the 48 kHz input sample interval**, reducing the worst crest displacement to **14.4 yoctoseconds**. It cost **6.59×** as much warmed M1 CPU time as outside-in FP64 and met all 1,875 block deadlines in a 20-second compute trial. Q80 went further in a short render-ahead trial, sustaining a modeled queue with at least 110 ms in reserve. Q96 fell behind. Rounding the ideal waveform directly showed how much precision the timing metrics could require on their own. The tested −330 dB maximum-slope target needed 72 signed fixed-point bits, while waveform RMS needed 55. [Beyond Binary64 results](research/07-beyond-binary64/README.md) · [Precision thresholds](research/07-beyond-binary64/precision-thresholds.csv) · [Full numerical comparison](research/07-beyond-binary64/architecture-comparison.csv)

![Measured timing and derivative error against warm M1 cost](research/07-beyond-binary64/cost-frontier.png)

All of the following designs preserve 98.09% of input Nyquist. The table shows the worst per-case waveform RMS and normalized crest timing errors in each cohort.

| Implementation | 16× taps | Waveform RMS error | Normalized crest timing error | Relative warmed M1 CPU cost |
|---|---:|---:|---:|---:|
| FP64 Standard | 19,777 | −327.5 dBFS | −260.6 dB | 1× |
| Q66 × Q88 | 23,841 | −401.0 dBFS | −363.2 dB | 6.59× |
| Q80 | 26,913 | −459.1 dBFS | −403.4 dB | 9.32× |
| Q96 | 36,097 | −555.8 dBFS | −496.6 dB | 18.48× |
| Q128 diagnostic | 48,417 | −745.0 dBFS | −690.5 dB | — |

The first four rows use the matched 141-case historical cohort. Q128 uses a separate 14-case diagnostic cohort and is not a directly matched comparison. No native M1 runtime cost is reported for that Q128 configuration. [Numerical and cost results](research/07-beyond-binary64/README.md)

In the separate 14-case Q128 diagnostic, one independently verified crest displacement was **6.1981 × 10⁻⁴⁰ seconds**. Independent multiprecision root evaluation differed by about 5.8 × 10⁻⁵³ seconds. That displacement belongs to the mathematical waveform. We had run out of useful SI prefixes long before running out of mathematical questions. [Diagnostic data](research/07-beyond-binary64/deep-summary.csv) · [Independent root checks](research/07-beyond-binary64/root-validation.csv)

A rontosecond is 10⁻²⁷ seconds; a quectosecond is 10⁻³⁰ seconds. Neither was a unit of time we had anticipated needing in an audio reconstruction project. We call the pursuit of such thoroughly unnecessary numerical temporal precision **Rontism**. It is a research philosophy, not a claim about human hearing.

<a id="8-ordinary-decibels"></a>

## 8. Ordinary Decibels — what conventional reconstruction actually costs

The first seven investigations established how accurately a waveform could be reconstructed, how little computation was needed to reach the FP64 limit, and what lay beyond it. Most of our comparisons, however, were between filters that were already extraordinarily accurate.

We had built a rather elaborate microscope. It was time to put an ordinary reconstruction filter underneath it.

### Eight ways to reconstruct the same input

We surveyed the published digital filter specifications for the ESS ES9039Q2M used in the SMSL RAW-MDA1, the AKM AK4493S, the TI/Burr-Brown PCM1792A and the historical Philips SAA7220. Eight paths cover the main trade-offs.

- **Sharp linear equiripple** — a representative of conventional fast-roll-off linear-phase DAC filters, anchored to the ESS specifications.
- **Sharp minimum phase** — a magnitude-matched minimum-phase counterpart to the sharp linear model.
- **Slow linear** — a shorter, wider-transition Kaiser filter, anchored to the ESS slow-roll-off knee.
- **Slow minimum phase** — the magnitude-matched minimum-phase counterpart to the slow linear model.
- **Sharp two-stage Kaiser** — an alternative solution satisfying the sharp passband and stopband constraints, with a different ripple distribution and delay.
- **Precision linear equiripple** — a representative of the more stringent TI/Burr-Brown sharp-filter specifications.
- **SoX VHQ** — the actual SoX 14.4.2 rate effect, using linear phase and 95% nominal bandwidth.
- **Contour Standard** — our existing 19,777-tap, 16× FP64 outside-in implementation.

The six hardware-inspired designs are **independent software models**. A manufacturer’s passband and stopband limits leave room for different coefficients, delays and impulse responses. We measured the actual SoX and Standard implementations. The comparison ends at the digital output of each path. [Manufacturer survey and model selection](research/08-ordinary-decibels/SURVEY.md) · [Filter construction](research/08-ordinary-decibels/filters.py)

The six representative FIRs operate at 8×. We evaluated their complete native spectra on the same 16× output grid as SoX and Standard, retaining the spectral images through each filter’s native output Nyquist frequency. For linear-phase filters we removed the known constant delay. For minimum-phase filters we removed the group delay at DC, then repeated selected cases with other fixed delay conventions. [Measurement definitions](research/08-ordinary-decibels/METHODS.md) · [Common-grid verification](research/08-ordinary-decibels/lattice-check.csv) · [Full study](research/08-ordinary-decibels/README.md) · [Reproduction guide](research/08-ordinary-decibels/REPRODUCE.md)

### How accurate are the conventional filters?

| Digital path | Gain error through 20 kHz | Stopband leakage | Worst tracked crest | Crest timing bits |
|---|---:|---:|---:|---:|
| Sharp linear equiripple | −70.2 dB | −121.8 dB | 344 ps | 15.89 |
| Sharp minimum phase | −70.2 dB | −121.8 dB | 19.3 µs | 0.11 |
| Slow linear | −13.8 dB | −94.2 dB | 1.50 µs | 3.80 |
| Slow minimum phase | −13.8 dB | −94.2 dB | 9.95 µs | 1.07 |
| Sharp two-stage Kaiser | −124.8 dB | −123.3 dB | 5.11 ps | 21.96 |
| Precision linear equiripple | −120.7 dB | −138.7 dB | 35.8 ps | 19.15 |
| SoX VHQ | −180.9 dB | −180.7 dB | 1.38 ns | 13.88 |
| Contour Standard | −331.6 dB | −333.6 dB | 0.117 as | 47.34 |

Gain error is the maximum absolute magnitude deviation from unity through 20 kHz at 48 kHz input, expressed in relative dB. Stopband leakage starts at each filter’s own stop edge. Each crest value is the largest successfully tracked absolute displacement across 378 matched 20 kHz analytical cases. Timing bits are calculated from the unrounded displacement as `−log₂(|Δt|/Ts)`, with `Ts` equal to one 48 kHz input period. They describe a feature of the reconstructed waveform. SoX’s spectral figures describe its recovered transfer before rounding, while its timing figures come from the executable. Standard’s spectral figures here apply to the 16× bank. [Consolidated numerical comparison](research/08-ordinary-decibels/comparison.csv) · [Frequency bands at 44.1 and 48 kHz](research/08-ordinary-decibels/frequency.csv)

On those analytical cases, median signal-relative waveform RMS error was −74.3 dB for the sharp linear model, −124.3 dB for precision equiripple, −175.5 dB for SoX and −319.8 dB for Standard. The slow linear model reached −45.0 dB at the median and −12.6 dB in its worst case as more signal energy occupied its transition region. [Conventional responses in detail](research/08-ordinary-decibels/conventional.png) · [Transient distributions and worst cases](research/08-ordinary-decibels/transient-summary.csv)

![Magnitude and phase responses of the eight reconstruction paths](research/08-ordinary-decibels/frequency.png)

### What changes when we move the impulse energy earlier?

The sharp linear and minimum-phase models have normalized magnitude responses matching to within 5 × 10⁻⁹ across their native spectrum. Yet the worst tracked crest moved 344 ps for the linear filter and 19.3 µs for the minimum-phase filter, a factor of about 56,000 under the selected alignment. Those maxima occurred on different transients. [Magnitude-match check](research/08-ordinary-decibels/model-uncertainty.csv)

On an 18 kHz asymmetric pulse, removing the minimum-phase filter’s DC group delay left a measured crest shift of 4.253 µs. Applying only its desired-component phase response predicted 4.254 µs. Removing a constant delay fitted across frequencies up to 0.4 times the input sample rate gave −10.03 µs for that same pulse. [Phase and error attribution](research/08-ordinary-decibels/mechanisms.csv) · [Bulk-delay sensitivity](research/08-ordinary-decibels/alignment.csv)

Rise and decay durations, half-height widths and separation between crests reveal changes in shape whatever constant bulk delay we remove. Across the full 1,727-case suite, 19 sharp minimum-phase crests had no eligible root in the prescribed search neighbourhood and another 19 had multiple eligible roots. The timing distributions cover the features we could identify. [Feature validity](research/08-ordinary-decibels/feature-status.csv) · [Independent root checks](research/08-ordinary-decibels/root-checks.csv)

![Transient feature timing distributions](research/08-ordinary-decibels/timing.png)

The minimum-phase filter concentrates impulse energy toward the beginning of its response. To see what happens *before an actual transient*, we measured the residual against the ideal pulse on both sides of its peak.

### Back to Purifi's broadband pulse

We returned to the original question using the same 270 µs broadband pulse construction, projected into the common 14 kHz band where all eight paths remain within ±0.1 dB of unity at 48 kHz input. [Original broadband pulse experiment](research/01-from-pre-echo-to-a-pi-filter/README.md#broadband-pre-echo)

| Digital path | Peak pre-transient residual | Peak post-transient residual |
|---|---:|---:|
| Sharp linear equiripple | −82.1 dB | −82.1 dB |
| Sharp minimum phase | −62.2 dB | −61.5 dB |
| Slow linear | −95.3 dB | −95.3 dB |
| Slow minimum phase | −68.2 dB | −67.8 dB |
| Sharp two-stage Kaiser | −148.7 dB | −148.7 dB |
| Precision linear equiripple | −127.4 dB | −127.4 dB |
| SoX VHQ transfer | −202.7 dB | −202.7 dB |
| Contour Standard | −346.7 dB | −346.7 dB |

The peaks are relative to the ideal pulse peak, measured outside the original pulse width with native image bands included. The minimum-phase sharp model had a larger residual on **both** sides of the pulse than its linear-phase counterpart. SoX’s entry describes its recovered digital transfer before effect-boundary quantization. [Pre/post peaks, energies and residual radii](research/08-ordinary-decibels/echo.csv)

The sharp two-stage Kaiser model produced **66.6 dB less peak pre-echo** than the sharp linear equiripple model, over 2,000 times lower in amplitude. Both satisfy the same sharp passband and stopband limits.

The two designs have different realized ripple and delays. The Kaiser design puts much of its ripple where this particular pulse has little energy. A manufacturer’s peak ripple specification alone could not have predicted the difference. This is what motivated the first experiment.

![Impulse responses, broadband pulse reconstruction and temporal residuals](research/08-ordinary-decibels/time.png)

### Music, occupied bandwidth, and the importance of the transition region

We measured seven lossless stereo excerpts at their original 44.1 or 48 kHz input rate, then repeated the measurements after limiting the source to 20 kHz. The independent reference reconstructs the decoded source PCM. [Music measurements](research/08-ordinary-decibels/music-summary.csv) · [Energy by source band](research/08-ordinary-decibels/source-band-energy.csv)

| Digital path | Original-band music error | 20 kHz music error |
|---|---:|---:|
| Sharp linear equiripple | −50.4 dB | −75.8 dB |
| Sharp minimum phase | −20.3 dB | −20.5 dB |
| Slow linear | −38.6 dB | −40.9 dB |
| Slow minimum phase | −25.6 dB | −26.1 dB |
| Sharp two-stage Kaiser | −51.3 dB | −106.1 dB |
| Precision linear equiripple | −54.3 dB | −125.3 dB |
| SoX VHQ | −43.9 dB | −177.7 dB |
| Contour Standard | −65.3 dB | −319.9 dB |

Errors are pooled RMS residuals relative to the reconstructed signal’s RMS. The original-band reference also depends on how we extend a finite recording. Doubling the enclosing history changed the reference by at most 3.98 × 10⁻⁶ FS RMS. Direct comparisons between each candidate and Standard use identical source histories. [Source-history sensitivity](research/08-ordinary-decibels/music-boundary.csv) · [Direct comparisons with Standard](research/08-ordinary-decibels/music-vs-standard.csv)

Even Standard's original-band error was much larger than its 20 kHz-projected error. Real recordings can contain energy near Nyquist, where even our extremely accurate filter must make the finite-transition compromise. Above-20-kHz energy ranged from 0.0000093% to 0.172% across the measured source channels.

SoX reached −177.7 dB relative to signal RMS on the 20 kHz music. Its two recovered FIR stages gave approximately −181 dB gain error through 20 kHz at 48 kHz input and −181 dB leakage in their stopband. The executable passes signed 32-bit samples across its effect boundaries even with FP64 file I/O. Replaying those conversions around the recovered stages reproduced every tested output code in 15 diagnostic cases. The fixed step consumes a larger fraction of the signal at low levels, which also explains SoX’s higher relative error on the quiet analytical pulse. [Captured SoX stage parameters](research/08-ordinary-decibels/sox-stage-parameters.txt) · [SoX arithmetic and quantization replay](research/08-ordinary-decibels/sox-rounding.csv)

## 9. The Quantizer Strikes Back

Having spent seven chapters reducing reconstruction error to levels of questionable practical significance, and an eighth putting those results in context, we encountered an inconvenient fact: the DAC still expects integers.

The quantizer was not particularly impressed by our attoseconds.

The last conversion in the playback chain changes the scale of the problem. At 768 kHz our existing TPDF quantizer measured **−205.6 dBFS** of integrated DC–20 kHz error at 32 bits. By shaping the final quantization error we measured **−335.8 dBFS at 32 bits and −334.2 dBFS at 24 bits**, relative to the actual FP64 samples arriving from the DSP. The compact designs raised peak ultrasonic noise gain by **12.6 and 16.2 dB**, respectively. Seven lossless excerpts processed through Standard and moving PEQ agreed with the analytical tests. [Quantizer study](research/09-the-quantizer-strikes-back/README.md) · [Measured operating points](research/09-the-quantizer-strikes-back/operating-points.csv) · [Music results](research/09-the-quantizer-strikes-back/music.csv)

That performance depends on both output rate and how noise is measured. Keeping noise below the unshaped density through 40 kHz makes −330 dBFS expensive at 8× and rules out modest-gain solutions at 4×. Clipping or abruptly cutting a record can raise its measured low-frequency error by many tens of decibels. The physical Pi 4 subsequently delivered **581.6 million stereo frames** to an SMSL USB DAC across 705.6 and 768 kHz compact-design trials with zero ALSA underruns. At 768 kHz/32 bits, Standard interpolation, 12 moving/static PEQ bands and quantization used **52.9%, 18.7% and 8.8%** of their respective cores. The USB-bound PCM measured **−335.98 dBFS** relative to its post-PEQ input. [Gain bounds](research/09-the-quantizer-strikes-back/jensen.csv) · [Finite-record measurements](research/09-the-quantizer-strikes-back/finite-record.csv) · [Buffered M1 pipeline](research/09-the-quantizer-strikes-back/pipeline-long-m1.csv) · [Pi playback and captured words](research/09-the-quantizer-strikes-back/README.md#physical-raspberry-pi-4-and-smsl-usb-playback)

Part III reached **−494.79 dBFS** in captured Pi USB output words at 768 kHz and 32 bits with split FP64, a 40 kHz guard and less than +18 dB peak noise gain. The 18th/19th-order shapers recommended at that stage completed one physical hour at each 16× rate with 32-bit PCM and zero ALSA underruns. At 768 kHz the quantizer used 14.17% of one Pi core. The report also locates the 8× limit, bounds every stored feedback state, and measures the additional ultrasonic noise and CPU time needed for a −753 dBFS double-double control. [Stability and the precision frontier](research/09-the-quantizer-strikes-back/part-iii/README.md) · [Physical playback durations](research/09-the-quantizer-strikes-back/part-iii/playback-durations.csv) · [Reproduction and evidence](research/09-the-quantizer-strikes-back/part-iii/REPRODUCE.md)

The original quantization objective was −330 dBFS. Somewhere along the way, this ceased to function as a stopping criterion.

Part IV trades some of that extreme suppression for less noise near the audible band. At 768 kHz, **Reach 400R** holds the historical order and maximum pole radius, lowers integrated 30–40 kHz noise by **12.26 dB**, and measures **−400 dBFS at 32 bits and −352 dBFS at 24 bits**. The report compares the actual spectra, held-out downstream filters and nonlinear mixing at equal total noise power. [Beyond the Guard Band](research/09-the-quantizer-strikes-back/part-iv/README.md) · [Frequency-response overlays](research/09-the-quantizer-strikes-back/part-iv/responses-768000.png) · [Methods and evidence](research/09-the-quantizer-strikes-back/part-iv/REPRODUCE.md)

## 10. The Temporal Gauntlet

How much of Standard’s transient timing survives integer PCM? On the historical 141 cases at 48 → 768 kHz, the pre-quantization waveform had **0.424 as RMS full-band crest displacement**. At 32 bits it became **1.38 ps with flat TPDF, 4.34 ps with the retuned inverse Chebyshev and 11.9 ps with direct order 48**. The deepest in-band shaper moved crests farther in the full-band waveform. Restoring the original source bandwidth changed the ranking again. Reach 400R gave **−335.9 dBFS** of total waveform error under the protected 24 kHz projection, compared with **−217.3 dBFS** for direct order 48. [The Temporal Gauntlet](research/10-the-temporal-gauntlet/README.md) · [Measured distributions](research/10-the-temporal-gauntlet/figures/distributions.png) · [Bandwidth and boundary conventions](research/10-the-temporal-gauntlet/METHODS.md)

On a common, smoothly tapered projection supported strictly below 20 kHz, several 32-bit shapers preserved Standard’s **−336.7 dBFS** waveform RMS and **0.0123 as** crest RMS to the reported precision. The literal brick-wall reconstruction of a short PCM record gave a different answer because its endpoints are part of that waveform. Lab X preserves both results, the signed per-feature shifts, and tests of how well derivative-weighted noise power predicts timing on held-out signals. [Stage crossover](research/10-the-temporal-gauntlet/stage-crossover.csv) · [Held-out moment predictions](research/10-the-temporal-gauntlet/rank-correlations.csv) · [Reproduction and raw evidence](research/10-the-temporal-gauntlet/REPRODUCE.md)

## 11. The Last Stand of Noise Shaping

How much full-band timing accuracy does useful source-band suppression cost? At both 16× rates, a single biquad suppressed the entire source band by **14.09 dB** while keeping each of the three full-band noise moments within **+1 dB** of flat TPDF. On the historical 768 kHz, 32-bit cohort, full-band crest RMS rose from **1.38 to 1.45 ps** and protected-source crest RMS fell from **25.2 to 5.41 fs**. Across the broadly monotonic designs the trade-off was nearly linear, with roughly 15 dB of source suppression available per 1 dB of ideal worst-moment cost. [The Last Stand of Noise Shaping](research/11-the-last-stand-of-noise-shaping/README.md) · [Ideal and verified finite frontiers](research/11-the-last-stand-of-noise-shaping/figures/frontier-source.png) · [Operating points at both depths](research/11-the-last-stand-of-noise-shaping/operating-points.csv)

The log-area noise budget goes back to Gerzon and Craven in 1989. Risbo states their theorem explicitly in his doctoral thesis. We rederived the budget and used it to ask a narrower question: what does source-band suppression cost in waveform and derivative error? [Theory, attribution and limits of the comparison](references/NOISE-SHAPING.md)

### A Brief History of Poorly Specified Objectives

Much of the noise-shaping investigation consisted of discovering the consequences of asking a perfectly competent optimizer the wrong question.

Minimizing audible-band noise produced enormous ultrasonic shelves. Protecting an additional guard band moved noise elsewhere. Penalizing broadband noise improved one aspect of the result without necessarily improving temporal fidelity. Finally, optimizing derivative-weighted error produced a spectral distribution sufficiently unconventional that we initially regarded it as a joke.

None of these outcomes was an optimization failure. The optimizers were rather good at their jobs. The difficulty was deciding what we actually wanted to optimize.

### The Cursed Rontist Noise Hump

Minimizing derivative-weighted quantization error rather than total error power led to a curious result: under a source-band noise constraint, the ideal spectrum concentrates noise immediately above the protected band and then falls toward output Nyquist. What began as a somewhat cursed conceptual sketch turned out to have a legitimate mathematical basis.

![Ideal derivative-optimal spectra above; cumulative waveform and derivative noise power for the realized filters below](research/11-the-last-stand-of-noise-shaping/figures/hump-and-moments.png)

Flat TPDF remained our recommended default, with the single biquad initially nominated as the optional candidate for users who prioritize protected-source fidelity. On the historical 768 kHz, 32-bit cohort, Hump 4 reduced full-band maximum-slope RMS displacement from 206 to 131 ps. It concentrated noise around 27 kHz and raised rising zero-crossing RMS displacement from 53 to 180 fs. [Realized hump responses](research/11-the-last-stand-of-noise-shaping/figures/stored-responses.png) · [Matched timing measurements](research/11-the-last-stand-of-noise-shaping/operating-points.csv) · [Paired seed measurements](research/11-the-last-stand-of-noise-shaping/seed-intervals.csv) · [Reproduce Lab XI](research/11-the-last-stand-of-noise-shaping/REPRODUCE.md)

For Part II we kept Hump 2, the first-derivative design. Across the complete 768 kHz, 32-bit corpus, it beat flat TPDF on full-band maximum-slope timing. Unfortunately for Rontism, flat TPDF won the same comparison after each of the three modeled low-pass filters. Reality remains stubbornly dependent on the system boundary. [Paired results by bandwidth](research/11-the-last-stand-of-noise-shaping/part-ii/rontist-vs-flat.csv)

### Part II — The Final Four

The four frozen quantizers now have matched results for all 1,647 stimulus/offset combinations at each rate and depth. Deep delivered approximately **−330 dBFS over the whole source band** at 24 and 32 bits. On the historical 768 kHz, 32-bit cases, protected-source crest displacement rose from **13.45 zs for unquantized Standard to 16.36 zs with Deep**. Full-band crest RMS was **3.801 ps with Deep and 1.379 ps with flat TPDF**. Rontist (Hump 2) improved full-band maximum-slope RMS on the complete corpus at both depths. It improved complete-corpus crest RMS at 32 bits and worsened it at 24 bits. Flat TPDF remains the default. Gentle is the practical source-protection option. Deep and Rontist are experimental modes for source preservation and derivative fidelity. We intend to implement all four at both depths in Attokin, the shared DSP library intended for these algorithms, and use them in Contour. [The Final Four](research/11-the-last-stand-of-noise-shaping/part-ii/README.md) · [Matched results](research/11-the-last-stand-of-noise-shaping/part-ii/comparison.csv) · [Frozen banks and implementation handoff](research/11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

| Profile | NTF order | Optimization philosophy |
|---|---:|---|
| TPDF | 0 | Minimize broadband quantization noise |
| Gentle | 2 | Modest source-band protection at a small full-band moment cost |
| Deep | 32 | Preserve approximately −330 dBFS whole-source-band quantization accuracy |
| Rontist (Hump 2) | 17 | Reduce full-band derivative error at the expense of waveform error |

![The four frozen noise transfer functions at 768 kHz, at both significant output depths](research/11-the-last-stand-of-noise-shaping/part-ii/figures/ntf-768000.png)

![Measured quantization residual noise densities for the four profiles at 768 kHz and both significant output depths](research/11-the-last-stand-of-noise-shaping/part-ii/figures/density.png)

The first figure shows how each filter shapes noise. The second puts that noise on an absolute scale. The dashed lines predict the density from the stored coefficients, and the solid lines measure it from the delivered PCM. Flat TPDF is 48.16 dB quieter at 32 bits than at 24. Deep uses a different filter at each depth, and its two densities nearly coincide across the source band.

The independent 65,536-point meter put Deep’s integrated source-band error between −330.00 and −329.97 dBFS across both rates and depths. All four 95% intervals across dither seeds included −330 dBFS. Those measurements compare digital PCM with the incoming FP64 samples. [Independent source-band measurements](research/11-the-last-stand-of-noise-shaping/part-ii/source-meter.csv)

At 24 bits the price is visible outside the source band. At 768 kHz, Deep moves whole-source error from flat TPDF’s −156.54 to −330.00 dBFS while raising full-band error from −144.49 to −132.20 dBFS. SMSL quotes an analog signal-to-noise ratio and leaves its measurement bandwidth unspecified. [What those levels mean beside a physical DAC](references/DAC-NOISE.md)

![Predicted versus observed RMS shifts for held-out crossings, crests and maximum-slope features at 768 kHz](research/11-the-last-stand-of-noise-shaping/part-ii/figures/prediction.png)

The upper panels predict timing from the error spectrum and feature geometry. The lower panels use the residual measured at each individual feature. Both are compared with the actual displacements on held-out signals. All four profiles have frozen coefficient banks, native measurements and reference vectors for implementation; physical playback and audibility are separate questions.

#### Where does temporal fidelity matter?

On the same 423 historical crest observations at 768 kHz and 32 bits, unquantized Standard's crest RMS displacement was **424.3 zs full band, 25.49 zs through the 40 kHz low-pass model and 13.45 zs under the protected-source projection**. The reference passed through the same filter each time. When a linear observer rejects the ultrasonic components that moved a crest, their contribution disappears from the waveform it observes. A delay or phase error within the audible band can survive.

Full-band timing describes the complete digital waveform. Preserving source information, preserving the audible waveform and limiting ultrasonic energy provide three distinct reasons to choose a playback quantizer. They can lead to different choices. [Where Does Temporal Fidelity Matter? — matched distributions and bandwidth comparisons](research/11-the-last-stand-of-noise-shaping/part-ii/README.md#where-does-temporal-fidelity-matter)

After investigating noise shapers of up to 96th order, extreme arithmetic precision, mathematical spectral bounds and millions of temporal feature measurements, our recommended default is ordinary TPDF.

We are keeping the other three anyway.

## What actually reaches the DAC?

After investigating waveform errors spanning hundreds of decibels, we returned to integer PCM. We applied the same triangular probability density function (TPDF) dither draws to each render before quantizing it. This lets us count how often a change in the reconstructed waveform crosses a code boundary, and by how many steps.

### Eight integers beyond FP64

| Implementation | Different 24-bit codes vs. outside-in FP64 | Different 32-bit codes vs. outside-in FP64 |
|---|---:|---:|
| FP64 four-row compensation | 0 | 6 |
| Mixed Q66 × Q88 | 0 | 8 |
| Ideal analytical reconstruction | 0 | 8 |

Each comparison contains **209,190,912 paired quantization draws per format** from 1,024 dither realizations over the same periodic in-band signals and offsets. Every changed 32-bit code differed by one step. The mixed-width and analytical renders changed exactly the same eight codes, four upward and four downward. Four-row compensation matched five of those eight corrections and changed one additional code, leaving four discrepancies relative to the ideal reference.

The 1,024 dither realizations reuse the same signals and offsets. The counts tell us how rarely wider arithmetic crossed a final quantization boundary on that cohort. [Paired PCM results](research/07-beyond-binary64/dither-summary.csv) · [Individual code changes](research/07-beyond-binary64/dither-locations.csv)

After developing an exact wide-integer convolution architecture, exploiting floating-point matrix hardware for integer arithmetic, and independently validating the results against arbitrary-precision analytical references, we had successfully corrected eight integers.

Our first guess was zero. The dither model predicted 8.65. This was, technically, a victory.

### Conventional reconstruction gives us lots of different integers

For Lab VIII we compared each path with Standard over **442,368 shared-dither draws** on a separate 20 kHz analytical cohort.

| Digital path | 24-bit codes differing from Standard |
|---|---:|
| Sharp linear equiripple | 83.61% |
| Sharp minimum phase | 97.69% |
| Slow linear | 91.14% |
| Slow minimum phase | 95.22% |
| Sharp two-stage Kaiser | 16.49% |
| Precision linear equiripple | 35.08% |
| SoX VHQ | 0.128% |
| Contour Standard | 0% by definition |

On the historical signals, Lab VIII replayed the first eight dither realizations, giving **1,634,304 paired draws per format**. Standard matched the independent analytical reference at both bit depths on that subset. The full 1,024-realization run above resolved the eight one-step differences. [Analytical PCM counts by cohort and bit depth](research/08-ordinary-decibels/analytical-pcm.csv)

The music comparison puts the code counts alongside their magnitudes. Here are three filters on the same seven excerpts limited to 20 kHz. One LSB is one integer step in the indicated output format.

| Digital path | Different 24-bit music codes | RMS code difference (24-bit LSB) |
|---|---:|---:|
| Sharp linear equiripple | 99.70% | 195 |
| Precision linear equiripple | 42.83% | 0.769 |
| SoX VHQ | 0.125% | 0.0354 |

RMS includes every compared sample, including matching codes. On the same band-limited music, SoX changed 32.69% of 32-bit codes with just 0.573 LSB RMS difference. Nearly one third of the integers changed while the RMS error remained below one step of that format. [Music PCM distributions at both depths](research/08-ordinary-decibels/music-pcm.csv) · [Signed code-difference histograms](research/08-ordinary-decibels/music-pcm-bins.csv)

Restoring the excerpts’ original bandwidth raised SoX’s 24-bit differing-code fraction to **94.66%** and its RMS difference to **7,642 LSB**. The excerpts now exercised the filters’ different upper-band transitions. We saw the same effect in the million-tap study when a burst occupied the extra bandwidth that the longer filter preserved. [Million-tap quantization tests](research/02-what-a-million-taps-bought/quantization.csv)

![Music residual spectra and output-code difference distributions](research/08-ordinary-decibels/music-pcm.png)

These experiments measure digital waveforms and PCM integers. Establishing what listeners can hear, or what appears at a particular DAC’s analog output, requires a different measurement.

### A more practical problem

Intersample overshoot matters rather more in an actual playback chain. Even after a 2 dB pad, flat 4× reconstruction pushed 13 stereo frames above full scale across seven of 91 complete recordings. [Whole-track headroom and limiter study](research/what-actually-reaches-the-dac/README.md)

For ordinary Contour playback, we’d keep the FP64 windowed-sinc interpolator. On the historical in-band signals, switching from FP64 to exact Q66 × Q88 convolution changed eight 32-bit codes by one step each. Changing the phase response or putting recorded music into a different transition band bought us much larger differences. SoX also showed how close an existing high-quality software resampler already comes to ideal when the music stays inside its passband.

## What did we actually accomplish?

We started by investigating the pre-echo of conventional reconstruction filters, developed a computationally efficient interpolator that reaches the limits of double precision, and then proceeded well beyond those limits to understand what they meant.

We developed exact wide-integer convolution, corrected eight 32-bit integers, measured transient displacements for which even the newest SI prefixes were woefully inadequate, and investigated how the final quantizer changes the reconstructed waveform.

We discovered that minimizing waveform error does not necessarily minimize every measure of temporal error, that an extraordinarily low audible-band noise floor can come at the expense of full-band fidelity, and that the optimal distribution of quantization noise depends on which property of the waveform we choose to preserve and where we define the system boundary.

The practical result is remarkably simple: a single-stage windowed-sinc interpolator, a small collection of fixed coefficient banks, and four quantization modes with thoroughly characterized trade-offs.

Our recommended default quantizer is TPDF.

**We spent an extraordinary amount of computational effort establishing exactly how much computational effort we didn't need to spend.**

The research was worth doing anyway.

We make no claim that attosecond, yoctosecond, rontosecond or quectosecond reconstruction accuracy is perceptually necessary. The numerical questions were interesting in their own right, and answering them gave us a better understanding of the algorithms we actually intend to use.

**Complexity in the research. Simplicity in the implementation.**

*Diminishing returns, undiminished enthusiasm.*

## Working in the lab

Run `python3 tools/check_banks.py` from the repo root to verify the archived coefficient hashes and rebuild the two canonical layouts in temporary storage. The study directories contain the reference generators, native kernels, timing traces and per-case error data. Some historical reruns require the original Contour checkout or the target hardware. [Reproduction guide](REPRODUCE.md) · [Research index](research/README.md) · [Import record](references/IMPORT.md)

Released under [GPL-3.0-or-later](LICENSE).
