# Reconstruction Lab VI · How much transient error comes from FP64 arithmetic?

**Compensating the four innermost folded rows improved Standard’s reconstruction for an 8.3% increase in warmed M1 CPU time.** On the 141 cases used to reproduce the previous 16× results, worst crest displacement fell from **1.952 to 1.118 attoseconds**, worst zero-crossing displacement from **10.75 to 9.12 zeptoseconds**, and worst maximum-slope displacement from **180.0 to 113.2 attoseconds**. Compensating every row cost 11.18× baseline and gave a *larger* worst crest displacement than compensating four rows. Prefer the four-row method when improved sample accuracy justifies the measured M1 cost. Retain the previously qualified outside-in kernel for Pi operation pending physical measurements of the alternative. [Consolidated data](comparison.csv) · [Measured cost](cost.csv)

**A universal −330 dB timing specification is untenable for this reconstruction.** Even rounding the independent analytical waveform straight to FP64 gave 0.762 as worst crest displacement and 39.4 as worst maximum-slope displacement on the same cases. At 48 kHz, −330 dB relative to an input interval corresponds to 0.000659 as. A nearly flat independent crest produced errors three orders of magnitude above the historical worst. Each timing observation depends on the local derivatives of the signal and the spectrum of the residual. These are displacements in a specified mathematical waveform. Clock jitter would require a physical clock measurement. [Audited analytical control](analytic-rounding.csv) · [Feature conditioning](conditioning.csv)

## Matched Standard results

Stereo 48 → 768 kHz, 19,777 taps, Kaiser β=36.90625, preserved band through 23,541.6 Hz. The table gives the largest absolute per-case value across seven existing signal/band combinations at 19 positions and eight exact-edge positions. Different entries can have different worst cases. Waveform and arithmetic errors use fractions of full scale. Derivative errors use the RMS of the analytical signal’s derivative of the same order. RN(dot) is the correctly rounded convolution of the stored packed coefficients and FP64 input. RN(signal) rounds the ideal analytical samples directly. [Worst-case stimuli and positions](summary.csv) · [All units, including seconds and timing bits](comparison.csv)

| Metric | Outside-in | Four rows | Full compensation | RN(dot) | RN(signal) |
|---|---:|---:|---:|---:|---:|
| Worst-factor passband error / stopband leakage, dB | −330.07 / −330.68 | same | same | same | — |
| Projected broadband pre/post-echo, dB | −346.74 | same | same | same | — |
| Exact-edge finite FIR / effective coefficient RMS, dBFS | −351.84 / −339.62 | same | same | same | — |
| Arithmetic RMS / peak, ×10⁻¹⁷ FS | 3.91 / 27.78 | 3.04 / 17.90 | 1.33 / 5.55 | 1.33 / 5.55 | — |
| Waveform RMS / peak, ×10⁻¹⁷ FS | 4.22 / 28.01 | 3.55 / 19.61 | 2.27 / 16.71 | 2.27 / 16.71 | 1.37 / 5.55 |
| Relative first derivative RMS, ×10⁻¹⁴ | 1.279 | 1.037 | 1.031 | 1.031 | 0.722 |
| Relative second derivative RMS, ×10⁻¹² | 1.958 | 1.566 | 1.550 | 1.550 | 1.091 |
| Crest, as | 1.952 | 1.118 | 1.412 | 1.412 | 0.762 |
| Crest, normalized dB / bits | −260.57 / 43.28 | −265.41 / 44.08 | −263.38 / 43.75 | −263.38 / 43.75 | −268.73 / 44.64 |
| Zero crossing, zs | 10.75 | 9.12 | 9.09 | 9.09 | 0.941 |
| Zero crossing, normalized dB / bits | −305.75 / 50.78 | −307.17 / 51.02 | −307.20 / 51.02 | −307.20 / 51.02 | −326.90 / 54.30 |
| Maximum-slope time, as | 179.98 | 113.19 | 118.36 | 118.36 | 39.40 |
| Rise / decay duration error, zs | 59.03 / 78.47 | 45.95 / 40.26 | 45.52 / 40.60 | 45.52 / 40.60 | 31.11 / 20.47 |
| Half-height width, zs | 45.01 | 22.25 | 21.79 | 21.79 | 13.10 |
| Paired crest separation, as | 2.012 | 1.524 | 1.504 | 1.504 | 0.618 |
| Different integer codes vs outside-in, 24 / 32 bits¹ | 0 / 0 | 0 / 6 | 0 / 6 | 0 / 6 | 0 / 5 |
| M1 CPU cost relative to outside-in² | 1.000× | 1.083× | 11.177× | offline | offline |
| Physical Pi 4 occupancy, previous qualification | 51.75% | deferred | deferred | — | — |

¹ Separate matched integer cohort, 209,190,912 comparisons per bit depth per method. ² Separate matched hardware cohort. Passband, stopband and broadband echo characterize the common effective coefficient response. Exact-edge stage RMS uses the previous study’s sampled oracle positions. The replay reproduced its −328.95 dBFS outside-in arithmetic RMS and its archived feature displacements. [Certificate](baseline-bounds.csv) · [Echo](baseline-echo.csv) · [Exact-edge attribution](baseline-exact.csv) · [Feature replay](baseline-features.csv)

## Why the timing metrics separate

At a simple crossing the leading displacement is −e/x′. At a crest it is −e′/x″, and at a maximum of rising slope it is −e″/x‴. Differentiation weights residual Fourier amplitudes by angular frequency to the corresponding power. Frequencies up to 384 kHz participate in the continuous reconstruction of the 768 kHz output. A perturbation that barely moves a zero crossing can appreciably move the zero of a second derivative. The reported norm is 20 log₁₀(|Δt|/Ts), with Ts = 1/48,000 s. Timing bits are −log₂(|Δt|/Ts). Both require an identifiable feature. [Estimator and derivative normalizations](METHODS.md)

The worst historical crest and maximum-slope timing both occurred on the 5 kHz background transient shifted by 160/256 input frame. **55.74%** of the waveform residual energy lay above input Nyquist. That share reached **99.52%** after one differentiation and **99.9977%** after two. The baseband and out-of-band contributions to crest displacement were +0.00092 and −1.95251 as. The finite FIR contributed only −0.00013 as. Raw coefficient rounding contributed −0.256 as, direct packing −0.518 as, input rounding +0.012 as, intermediate runtime operations −0.647 as and the final mirror addition −0.542 as. Their signed sum explains the measured displacement. The worst falling zero crossing came from the 20 kHz asymmetric transient at 160/256. The worst rising zero came from the 5 kHz unequal pair at 48/256. [Signed stages and spectra](stages.csv) · [Baseband and image contributions](conditioning.csv) · [Stage covariance](covariance.csv)

![Cumulative derivative-weighted residual energy and signed stage contributions for the worst historical crest](timing-mechanism.png)

Arithmetic residuals also have structure. At that background position, the lag-one correlation of the arithmetic residual changed from 0.418 to 0.023 with four-row compensation. Its RMS fell from 2.39 to 1.25 × 10⁻¹⁷ FS while the fraction of its energy above 24 kHz rose from 65.9% to 92.7%. The strongest line moved from 22.5 to 323 kHz and its share of power fell from 4.40% to 0.80%. The four-row method reduced waveform error much more consistently than it reduced timing error. Holding the same analytical signal and position fixed, raising the interpolation factor from 2× to 16× changed the RN(signal) waveform RMS from 1.32 to 1.26 × 10⁻¹⁷ FS, while relative second-derivative error rose from 2.03 × 10⁻¹⁴ to 1.06 × 10⁻¹². [Per-phase correlations, derivative orders 0–3](stages.csv) · [Per-line spectra](spectra.csv.gz) · [Tones and phase-aligned adversary](tone-and-adversary.csv)

## What generalized

Across **1,527** Standard in-band 16× cases, four-row compensation reduced arithmetic RMS in **all 1,527** and analytical waveform RMS in **1,494**. It improved crest timing in 876, worsened it in 585 and tied in 66 within 3 × 10⁻²⁸ s. The expanded worst crest fell from **1.952 to 1.537 as**. Across 76 separately generated held-out cases, arithmetic RMS improved in all 76 and waveform RMS in 75. The worst held-out crest **grew from 1.524 to 1.835 femtoseconds**. That intentionally shallow feature had curvature magnitude 0.0000150 FS/frame² and conditioning ratio 159.5, versus 0.0461 and 0.285 for the historical crest. The independent root check reproduced the larger displacement. A timing specification should give the observed absolute displacement, the slope or curvature that converts residual to displacement, and an interval where the root remains identifiable. [Paired distributions](paired.csv) · [Medians, tails and worst cases](summary.csv) · [Independent roots](independent-roots.csv) · [Feature availability and exclusions](feature-validity.csv)

On Light’s 260 ordinary in-band cases the worst 16× crest moved from 1.75 to 1.66 as. On Intense’s 383 cases it moved from 1.61 to 1.28 as. These sets differ in size and preserved bandwidth. Comparisons within each family use identical inputs and positions. At 23.9 kHz, above Standard’s passband, the tested edge burst gave both kernels 0.02286 FS waveform RMS and about 185 ns worst crest displacement. Arithmetic ordering cannot recover content already attenuated by the filter. [All profile/factor cases](cases/) · [Isolated pulses](isolated.csv)

**Which metrics reached −330 dB?** In the 1,527-case Standard cohort, four-row arithmetic RMS met −330 dBFS in every case. Analytical waveform RMS met it in 1,404 and relative-to-signal waveform RMS in zero. Full compensation brought all waveform RMS values below −330 dBFS. Even rounding the ideal waveform directly reached −330 dB in zero first- or second-derivative RMS cases with the derivative-relative normalization. Some individual well-conditioned crossings do reach that timing threshold. Conditioning, normalization and the output representation each change the answer. [Threshold counts and denominators](target-coverage.csv)

## Cost and delivery

The M1 screen covered 22 native methods. With overlapping three-run baseline ranges, compensating one row gave the best worst-case waveform RMS. Four rows gave the best worst-case RMS under both the +10% and +25% cost ceilings, twelve rows under +50%, and full compensation without a ceiling. The unrestricted winners differed by metric. A four-row variant minimized worst crest, split evaluation minimized worst zero crossing, and twelve-row compensation minimized worst maximum-slope displacement. Full compensation came within 4.63 × 10⁻³³ FS of RN(dot) in the tested mismatch cases. Recovering product and addition tails over the whole FIR buys little additional derivative accuracy. [Cost classes](cost-classes.csv) · [Pareto points, including timing bits](pareto.csv) · [Exceptions to exact rounding](mismatched-roundings.csv)

![Worst-case waveform, derivative and timing errors by M1 cost](accuracy-cost.png)

The Standard stereo loop retired 19,296 instructions/input frame outside-in and 20,910 with four-row compensation. Warm median block times were 265 and 288 µs for 256 input frames. In two ordinary-priority paced M1 trials of 30 seconds each, outside-in completed blocks from scheduled release in 3.45 ms at P99, 13.12 ms at P99.9 and 42.58 ms maximum, with 35 misses in 11,250 blocks. Four rows took 3.33, 8.05 and 22.49 ms respectively, with 36 misses. The deadline was 5.333 ms. Scheduler variation dominates these tails. The Pi’s earlier native outside-in fingerprint matched the Mac replay bit for bit. All 228 profile/factor/method fixtures also matched between M1- and Cortex-A72-scheduled binaries run locally. Physical Pi cost and deadline tails for the new methods remain unmeasured under the requested hold. [Hardware traces](hardware/) · [Paced results](paced.csv) · [Build fingerprints](crossbuild.csv) · [Earlier physical Pi qualification](../05-bandwidth-on-one-pi4-core/README.md)

Shared TPDF produced **zero** 24-bit differences between outside-in and four-row compensation. At 32 bits, four results rose by one code and two fell by one, giving a difference RMS of 7.89 × 10⁻¹⁴ FS. This used 1,024 dither realizations per periodic signal position. The finite comparison quantifies rare threshold crossings. A separate packing control changed 5,294 stored words at 16× and gave a stopband witness of −326.80 dB. Retain direct high-precision packing and the existing banks. [Integer comparisons](codes-summary.csv) · [Differing code locations](dither-locations.csv) · [Packing control](alternate-packed-bounds.csv)

[Measurement and implementation details](METHODS.md) · [Reproduce the study](REPRODUCE.md) · [Decision record](NOTES.md)
