# Does a million-tap filter reconstruct a between-sample transient more accurately?

**In the 65,537-tap filter’s preserved band, the million-tap filter reduced the mathematical approximation error, but delivered no consistent improvement in FP64 waveform or timing accuracy.** Across 916 matched cases on the M1, median RMS error with outside-in Accelerate was **1.280 × 10⁻¹⁷** and **1.282 × 10⁻¹⁷** of full scale, respectively. The million-tap filter improved RMS error in 411 cases and increased it in 505. Median absolute peak displacement moved from **0.0208 to 0.0190 attoseconds**. Both kernels’ largest measured sample-to-sample difference between lengths was **3.33 × 10⁻¹⁶** of full scale. These are descriptive statistics for the tested stimuli and shifts. [Paired measurements](transient_reconstruction/paired.csv) · [Metric distributions](transient_reconstruction/matched-summary.csv)

**The extra taps bought 126.34 Hz of verified passband at the top of the 48 kHz input spectrum.** That made an enormous difference to a deliberately edge-heavy transient. With its highest line at 23,990 Hz, the 65,537-tap filter produced a 0.165 full-scale peak waveform error and displaced the central crest by 686 ns. The million-tap filter reproduced the same burst to 2.49 × 10⁻¹⁶ of full scale, with a crest displacement below 0.01 attoseconds. At 23,999 Hz even the million-tap filter had substantial error. The measured attenuation of the original components and the residual spectral images accounted for the displacement. [Waveform and residual plots](transient_reconstruction/waveforms.png) · [Independent response predictions](transient_reconstruction/response-prediction.csv)

## What was compared

All renders used direct FP64 time-domain polyphase convolution at 48 → 768 kHz on the M1. The main length sweep retained Kaiser β=36 to match the previously validated Mac banks. Each prototype is a single symmetric sinc centered at 24 kHz. Only the known group delay was removed. The table gives full input-history span and delay, and the verified band edges of the rounded canonical coefficients. Each non-copy phase uses K taps. The remaining phase copies the corresponding input. The 65,537-tap design has the same temporal span as the earlier 16,385-tap 4× filter. [Coefficient hashes](transient_reconstruction/bank-sha256.txt) · [Independent passband and stopband verification](transient_reconstruction/tight-bands.csv)

| Prototype taps | K | Span / delay (ms) | Pass edge (Hz) | Stop edge (Hz) | Stop rejection at least (dB) |
|---:|---:|---:|---:|---:|---:|
| 513 | 32 | 0.667 / 0.333 | 6,750.00 | 41,250.00 | 327.26 |
| 4,097 | 256 | 5.333 / 2.667 | 21,843.75 | 26,156.25 | 325.56 |
| 16,385 | 1,024 | 21.333 / 10.667 | 23,460.94 | 24,539.06 | 326.13 |
| 32,769 | 2,048 | 42.667 / 21.333 | 23,730.47 | 24,269.53 | 327.20 |
| **65,537** | **4,096** | **85.333 / 42.667** | **23,865.23** | **24,134.77** | **326.12** |
| 262,145 | 16,384 | 341.333 / 170.667 | 23,966.31 | 24,033.69 | 326.58 |
| **1,048,577** | **65,536** | **1,365.333 / 682.667** | **23,991.58** | **24,008.42** | **325.32** |
| 1,572,865 | 98,304 | 2,048 / 1,024 | 23,994.38 | 24,005.62 | 326.53 |

The main sweep used nine independently synthesized pulse shapes, including unequal pairs, asymmetric attacks, a quiet pulse 80 dB below the main pulse, and a transient over background content. The highest Fourier lines were exactly 5, 10, 15, 20, 22 or 23.5 kHz. A common-band comparison required an extra 48000/K Hz of clearance below each included filter's verified edge. Periodic signals had exact extended history. Separate nonperiodic sinc² and modulated sinc² pulses retained the true analytical tails throughout the FIR support. For a 23.5 kHz isolated sinc² pulse offset by 44/256 input intervals, the two long filters’ peak errors were 1.02 × 10⁻¹⁶ and 1.22 × 10⁻¹⁶ FS. [Signal definitions and methodology](transient_reconstruction/README.md) · [Isolated pulses and filter-relative edge sweeps](transient_reconstruction/isolated.csv)

The evaluation used a 12.288 MHz analytical lattice, 256-bit reference evaluation, and separate high and low reference limbs. Independent 80-decimal evaluation agreed within 2.92 × 10⁻³³ FS over a complete off-grid test period. Eight offsets exercised aligned, half-sample and off-grid features. Four 23.5 kHz shapes also swept 128 uniformly spaced offsets across one input interval, plus an odd master-grid offset. The paired statistics include these dense sweeps, so their shapes receive extra weight. [Reference check](transient_reconstruction/reference-check.json) · [Full experiment](transient_reconstruction/common.csv.gz)

## Inside the common passband

| Measured quantity, outside-in Accelerate | 65,537 taps | 1,048,577 taps |
|---|---:|---:|
| Worst absolute sample error (FS) | 2.59 × 10⁻¹⁶ | 2.73 × 10⁻¹⁶ |
| Median relative RMS error | 1.12 × 10⁻¹⁶ | 1.14 × 10⁻¹⁶ |
| 95th percentile / worst absolute peak displacement (as) | 0.225 / 1.82 | 0.222 / 1.29 |
| Worst rising zero-crossing displacement (as), 828 valid pairs | 0.0103 | 0.0111 |
| Worst half-height width error (as) | 0.0406 | 0.0383 |
| Worst 10–90% rise / 90–10% decay error (as) | 0.0488 / 0.0579 | 0.0612 / 0.0592 |
| Worst two-crest separation error (as), 169 pairs | 3.10 | 1.41 |
| Worst pointwise derivative error on output grid (FS/s) | 3.96 × 10⁻¹⁰ | 3.67 × 10⁻¹⁰ |
| Worst displacement of maximum rising slope (fs) | 0.205 | 0.260 |

The largest 65,537-tap crest displacement was 8.75 × 10⁻¹⁴ of one input interval. A maximum-slope location is more sensitive to high-frequency error than a crest or a steep zero crossing. Outside-in NEON gave the same practical result with different accumulation and packing. Median RMS error went from 1.31 × 10⁻¹⁷ to 1.37 × 10⁻¹⁷ FS and worst sample error from 2.66 × 10⁻¹⁶ to 2.88 × 10⁻¹⁶ FS. [All peak amplitude, local, integrated, pre/post, threshold and derivative measurements](transient_reconstruction/common.csv.gz) · [Length sweep figure](transient_reconstruction/length.png)

Fractional position changed which filter had the smaller residual. Across the uniform sweep of the asymmetric 23.5 kHz pulse, the observed peak errors ranged from about 1.02 to 2.39 × 10⁻¹⁶ FS for 65,537 taps and 0.79 to 2.28 × 10⁻¹⁶ FS for one million. At original sample positions both returned the identical rounded input. Even an adversarial choice of spectral phases designed to align the canonical coefficient differences at the halfway output branch produced a predicted difference of 8.66 × 10⁻¹⁷ FS and identical FP64 outputs at that target sample. [Fractional-position and phase plots](transient_reconstruction/fractional-position.png) · [Adversarial case](transient_reconstruction/aligned-adversary.json)

**A real improvement exists before rounding.** For a 23.5 kHz edge-rich packet displaced by 44/256 input intervals, high-precision convolution gave the following component maxima. Each stage uses the previous stage's output as its baseline. Component peaks can occur at different times.

| Prototype | Finite filter on analytical input | Coefficient rounding | Input rounding | Accelerate arithmetic | Realized total |
|---|---:|---:|---:|---:|---:|
| 16,385 | 7.48 × 10⁻¹² | 5.02 × 10⁻¹⁷ | 4.54 × 10⁻¹⁷ | 1.55 × 10⁻¹⁶ | 7.48 × 10⁻¹² |
| 32,769 | 1.47 × 10⁻¹⁷ | 4.20 × 10⁻¹⁷ | 4.54 × 10⁻¹⁷ | 1.69 × 10⁻¹⁶ | 1.83 × 10⁻¹⁶ |
| 65,537 | 7.08 × 10⁻¹⁸ | 3.74 × 10⁻¹⁷ | 4.54 × 10⁻¹⁷ | 1.59 × 10⁻¹⁶ | 1.55 × 10⁻¹⁶ |
| 1,048,577 | 1.07 × 10⁻¹⁹ | 4.08 × 10⁻¹⁷ | 4.54 × 10⁻¹⁷ | 1.36 × 10⁻¹⁶ | 1.45 × 10⁻¹⁶ |

For this same packet, pre-crest / post-crest integrated residual energies were 1.55 / 1.59 × 10⁻³⁶ FS²·s at 65,537 taps and 1.65 / 1.76 × 10⁻³⁶ FS²·s at one million.

The million-tap prototype improved the finite-filter error **66-fold** in this case. The runtime reached the numerical floor by 32,769 taps for this stimulus. A separate 1,025-tap β=10 control, verified to at least 100.46 dB rejection, shows why a passband definition needs an error tolerance. On the same 20 kHz edge-rich packet, it gave 4.36 × 10⁻⁶ FS peak error and −37.3 ps crest displacement. The 4,097-tap β=36 filter already reached 1.22 × 10⁻¹⁶ FS on that packet. [Attribution plot](transient_reconstruction/mechanisms.png) · [Signed component samples](transient_reconstruction/attribution-points.csv.gz) · [Conventional control](transient_reconstruction/short-control.csv)

## Where the extra taps made a difference

The following burst has seven phase-coherent lines with 500 Hz spacing and a fixed amplitude distribution. Its central crest is 44/256 of an input interval from the unshifted center, between both sample grids. Peak waveform error is measured over a whole period. Negative time means the reconstructed crest arrived early.

| Upper line (Hz) | 65,537-tap peak error (FS) | Million-tap peak error (FS) | 65,537-tap crest displacement | Million-tap crest displacement |
|---:|---:|---:|---:|---:|
| 23,500 | 1.86 × 10⁻¹⁶ | 1.70 × 10⁻¹⁶ | −0.0061 as | +0.0018 as |
| 23,800 | 2.07 × 10⁻¹⁶ | 2.02 × 10⁻¹⁶ | −0.0055 as | +0.0024 as |
| 23,865 | 2.69 × 10⁻¹⁶ | 3.56 × 10⁻¹⁶ | +0.0010 as | −0.0089 as |
| 23,870 | 6.60 × 10⁻¹⁴ | 2.96 × 10⁻¹⁶ | −0.26 as | +0.0055 as |
| 23,900 | 2.74 × 10⁻⁷ | 2.50 × 10⁻¹⁶ | −1.09 ps | +0.0061 as |
| 23,950 | 0.00588 | 2.18 × 10⁻¹⁶ | −23.3 ns | +0.0004 as |
| 23,990 | 0.16492 | 2.49 × 10⁻¹⁶ | −686 ns | −0.0077 as |
| 23,999 | 0.24250 | 0.11954 | local peak uncertified | −489 ns |

The intersample position mattered even when the peak waveform error barely changed. At 23,900 Hz the shorter filter gave almost zero crest displacement for the aligned and half-sample symmetric bursts, **−1.236 ps at one-quarter sample and +1.236 ps at three-quarters**. Across all 128 offsets its peak waveform error stayed within 2.74216–2.74222 × 10⁻⁷ FS. The million-tap crest displacement stayed below 0.018 attoseconds throughout. Testing just the aligned and halfway peaks would have missed the timing effect. [Dense near-edge shift sweep](transient_reconstruction/edge-shifts.csv) · [Signed timing versus position](transient_reconstruction/fractional-position.png)

The million-tap filter's own peak error rose from 2.87 × 10⁻¹⁶ FS at 23,991 Hz to 4.30 × 10⁻¹³ at 23,992 Hz and 4.44 × 10⁻⁵ at 23,995 Hz. The amount of energy in those last few hertz matters. The table deliberately puts a large fraction of the signal there. [Near-Nyquist figure](transient_reconstruction/near-nyquist.png) · [Fine edge sweep](transient_reconstruction/edge-detail.csv) · [Full stress sweep](transient_reconstruction/stress.csv)

![Analytical and reconstructed waveforms with signed residuals at common and stress bandwidths](transient_reconstruction/waveforms.png)

## Why the peaks moved

After known delay removal, each input line produces a baseband gain and fifteen possible images. Independently summing those complex contributions predicted the 65,537-tap crest displacement at 23,900 Hz to be **−1.090430091 ps**. The actual FP64 render gave **−1.090430091 ps** at that precision. Baseband attenuation and images each contributed 9.70 × 10⁻⁸ FS RMS. For this symmetric burst, baseband attenuation alone maintained its symmetry about the crest. The image terms displaced it. At 23,990 Hz the two contributions each reached 0.0583 FS RMS and their combined response predicted the observed −686 ns. A linear-phase FIR can preserve group delay while changing the shape or position of a feature. [Frequency-response prediction versus direct convolution](transient_reconstruction/response-prediction.csv) · [Measured error spectrum](transient_reconstruction/spectrum.png)

At a well-conditioned zero crossing the first-order shift is −e/x′. At a crest it is −e′/x″. In the common-band Accelerate trials the first-order and fully solved crest shifts agreed within 4.94 × 10⁻³⁰ s, already below the practical resolution established here. For a signal with summed absolute Fourier amplitudes A, passband error p and stopband amplitude bound s, the canonical filter gives |e| ≤ A(p + 15s) and |e′| ≤ 2πA(Bp + 15 × 384000s) for upper bandwidth B in the preserved band. These use absolute peak FS units and assume analytical input. At A=0.8 the uniform waveform bounds are 6.36 × 10⁻¹⁶ and 6.91 × 10⁻¹⁶ FS for the two filters. Using each occupied frequency gives tighter bounds. Converting one to a timing bound requires a lower bound on local slope or curvature. A flat peak cannot carry the same timing guarantee as a steep crossing. The complete complex response, input and coefficient rounding, and measured arithmetic errors account for the digital timing effects seen here. [Signal-specific bounds](transient_reconstruction/spectral-bounds.csv) · [Timing bounds and feature definitions](transient_reconstruction/README.md)

Continuous time here means the periodic trigonometric interpolant through every actual 768 kHz output sample. The primary estimator solves the feature displacement using analytic derivatives. An independent 80-decimal reconstruction of whole FP64 output sequences checked 133 feature measurements, including the worst common-band peaks, slope times and pair separations. Maximum disagreement was 1.23 × 10⁻²⁹ s for the two long filters and 3.24 × 10⁻²⁰ s for a severely stressed short filter. Known displacements down to 10⁻²⁴ s were recovered. A conservative working floor is about 10⁻²⁸ s for the checked, well-conditioned small displacements, and about 10⁻¹⁹ s for the checked large distortions. The figures describe deterministic digital waveform features. Physical clock jitter and listener response require different experiments. [Independent timing checks](transient_reconstruction/timing-independent.csv) · [Injected shifts](transient_reconstruction/timing-injections.csv)

## What reaches 24-bit output?

On the asymmetric 23.5 kHz transient, the existing 24-bit TPDF quantizer produced **zero differing codes in 6,144 paired outputs** across four shared dither-stream offsets. Dither plus quantization contributed about **5.95 × 10⁻⁸ FS RMS**, roughly half a 24-bit step. With the 23,900 Hz stress burst, **20,551 of 30,720 codes differed**. Total RMS error against the ideal was 1.50 × 10⁻⁷ FS for 65,537 taps and 5.94 × 10⁻⁸ FS for the million-tap filter. Shared draws expose deterministic differences. Independent draws quantify stochastic variation. [24-bit output measurements](transient_reconstruction/quantization.csv)

For scale, 20–21 effective bits correspond to about 122–128 dB ideal full-scale sine SINAD. TI specifies 127 dB typical SNR and −108 dB THD+N for the PCM1792A. ESS lists 127 dB stereo dynamic range and −108 dB THD+N for the ES9081. These figures have different bandwidths and test conditions from the full 768 kHz digital residual. They put the common-band FP64 differences far below representative analog error levels. Whether the narrow near-Nyquist stimulus survives a particular playback chain depends on its analog response. [TI PCM1792A specifications](https://www.ti.com/product/PCM1792A) · [ESS DAC specifications](https://www.esstech.com/products-overview/digital-to-analog-converters/sabre-audiophile-dacs/)

The result applies to Contour’s evaluated windowed-sinc filters, digital output interpretation and stimuli. It gives a direct answer for an intersample transient. **Inside the shorter filter’s verified band, the million-tap design can improve the mathematical approximation below the rounding floor. Its substantial, reproducible advantage appears when a transient has energy inside the additional 126 Hz it preserves.** [Reproduction instructions and raw data index](transient_reconstruction/README.md)
