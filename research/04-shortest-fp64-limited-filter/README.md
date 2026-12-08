# How little interpolation work buys FP64-limited reconstruction?

**The shortest certified 20 kHz design found has 3,841 prototype taps at 16×, or 240 coefficients per interpolated phase.** Its worst effective packed passband error is −320.36 dB and its worst stopband leakage is −320.28 dB across 2×, 4×, 8× and 16×. It eliminates **94.14% of the folded products** of the 65,537-tap reference. On a physical Pi 4, one worker sustained stereo 48 → 768 kHz for one minute, including history updates, using **0.113 of one CPU core**. All 22,500 blocks completed within their 2.667 ms intervals. [Four-factor enclosures](profile-bounds.csv) · [Physical Pi streaming trials](pi4-stream.csv)

**For music playback with a 20 kHz requirement, I would choose the 4,097-tap plain Kaiser β=36.6875.** It costs 6.67% more arithmetic than the 3,841-tap minimum and still saves 93.75% relative to the reference. All four effective banks clear −330 dB. On an adversarial transient concentrated near the pass edge, the finite-filter contribution fell from 2.90 × 10⁻¹⁷ to 1.50 × 10⁻¹⁸ RMS. Right at the exact 20 kHz edge, its median 16× waveform error was 2.60 × 10⁻¹⁷, essentially the 2.62 × 10⁻¹⁷ measured for the long reference. This extra margin serves the stated goal of making numerical arithmetic the limiting factor. [Matched stage attribution](attribution.csv) · [Exact-edge tests](edge-transients.csv)

## Operating points

Each row is one canonical recipe with the same input-time support at all four factors. The error columns give the **worst continuous bound across those factors** after direct high-precision packing. Levels use 20 log₁₀ of linear residual amplitude. A pass error of −320 dB corresponds to a conventional gain deviation of about 8.686 × 10⁻¹⁶ dB. The response has unity intended passband gain with only the known delay removed.

| Profile | Window β and shape | Taps at 2× / 4× / 8× / 16× | Pass / stop error (dB) | Pass → stop at 44.1 kHz (Hz) | Pass → stop at 48 kHz (Hz) | Delay at 48 kHz |
|---|---|---|---:|---:|---:|---:|
| Lowest measured cost | 34.75, polynomial term −1/32 | 481 / 961 / 1,921 / 3,841 | −320.36 / −320.28 | 20,000 → 24,100 | 21,768.71 → 26,231.29 | 2.500 ms |
| 20 kHz, extra numerical margin | 36.6875, plain | 513 / 1,025 / 2,049 / 4,097 | −330.26 / −330.26 | 20,000 → 24,100 | 21,768.71 → 26,231.29 | 2.667 ms |
| 95% of Nyquist | 35, plain | 893 / 1,785 / 3,569 / 7,137 | −320.30 / −320.03 | 20,947.5 → 23,152.5 | 22,800 → 25,200 | 4.646 ms |
| 98% of Nyquist | 35, plain | 2,233 / 4,465 / 8,929 / 17,857 | −320.65 / −320.32 | 21,609 → 22,491 | 23,520 → 24,480 | 11.625 ms |
| Original direct-packed reference | 36, plain | 8,193 / 16,385 / 32,769 / 65,537 | −325.36 / −325.36 | 21,926.18 → 22,173.82 | 23,865.23 → 24,134.77 | 42.667 ms |

The [20-row consolidated table](comparison.csv) gives each factor’s frequency bounds, conventional gain deviation, echo peaks and energy, transient errors, packed storage, input history, working set, arithmetic, group delay at both input rates, native CPU demand and paired output-code counts. [Coefficient files](banks/) · [Bank hashes](banks.sha256)

## Search and limits of the minimum

For factor L, the prototype length is LK+1 with even K. At index j relative to center, let u=2j/(LK). Multiply sinc(j/L) by I₀(β√(1−u²))/I₀(β) and, for the polynomial-Kaiser controls, by (1+a u²). Minimize K subject to |H−1| and |H| over the closed pass and stop bands respectively. Evaluate the response of the FP64 sums and differences that the convolution kernel actually uses. Every original-sample phase is an exact copy delayed by K/2 input frames. The minimum normalized pass edge is exactly 20000/22050 times input Nyquist. The stop edge is its reflection around input Nyquist.

The broad and neighbor searches screened 5,007 distinct support/window combinations, followed by separate plain-Kaiser and Taylor controls. They swept even lengths, β and the polynomial coefficient a; the [frontier](frontier.csv) covers seven bandwidths and five depths. At the 20 kHz minimum the −300, −320 and −330 dB points used 224, 240 and 256 taps per interpolated phase. That is 7.1% more arithmetic to move from −300 to −320 dB and another 6.7% to reach −330 dB. Keeping the original 99.4385% bandwidth at −320 dB still took 3,972 taps per phase, only 3.0% fewer than the old 4,096. The large savings come from relinquishing the top 1,926 Hz of the old 44.1 kHz passband. The cost also varies with the realized rounding of each recipe. [Bandwidth-by-accuracy table](FRONTIER.md) The 224-bit generator rounds the packed sums and differences directly. A double-double FFT screens the effective taps. Certification independently transforms each factor, encloses inter-bin extrema with the existing order-24 local interpolation and derivative remainder, and cross-checks extremal grid values and both edges by 192-bit direct summation. An 80-decimal independent calculation regenerated every shortlisted coefficient and packed word. The minimum filter’s largest individual phase DC error was 1.54 × 10⁻¹⁶; the largest mean DC error over the four factors was 7.68 × 10⁻¹⁷. The stopband controls the images that account for the variation between branches. The impulse tests and signed-zero copy checks cover the actual runtime kernel. [Search measurements](screen.csv) · [Certification grids and bounds](certifications.csv) · [Independent tests](independent.csv)

At K=238, immediately below the minimum, all 182 variants in the local witness sweep had an in-band violation. The best observed violation was −318.27 dB. At K=236 it was −316.38 dB. A separate fine plain-Kaiser control also checked those lengths and K=240. At K=240, β=34.875 initially looked acceptable on a coarse grid; a finer grid found a −319.83 dB violation. The nine Taylor controls at K=240 achieved at best about −283.7 dB in their worst factor. The small polynomial correction earned its place in the minimum-cost recipe. These comparisons establish local results over the tested windows and parameters. Global optimality over continuous β or other window families remains open. [Neighbor tests](neighbors.csv) · [Violating witnesses](minimum-witness.csv) · [Fine Kaiser controls](kaiser-local.csv) · [Taylor controls](taylor.csv)

![Prototype length versus bandwidth and relative arithmetic cost versus required error depth](frontier.png)

## Transients, echo and the output floor

The waveform comparison used the previous independently synthesized, periodic band-limited signals, 19 fractional positions per ordinary case, a native direct stereo FP64 render, and continuous Fourier feature estimation. The same 95 trials per profile at 16× had occupied frequencies at or below 21.5 kHz at 48 kHz input. The median RMS errors for the minimum, extra-margin and reference designs were **3.13, 2.92 and 2.83 × 10⁻¹⁷** of full scale. Shortening improved the minimum filter’s RMS in only 18 of 95 paired trials. The comparable FP64 scale therefore includes a small, repeatable cost on some waveforms. [Matched comparisons](paired.csv) · [Feature distributions](feature-summary.csv)

On that common set, median absolute crest displacement was 0.0392, 0.0398 and 0.0243 attoseconds, respectively. The minimum filter’s median zero-crossing displacement was 0.000664 as and its maximum-rising-slope timing displacement was 0.484 as. Its median crest displacement is 1.88 × 10⁻¹⁵ of one 48 kHz input interval. Feature conditioning matters: the zero-crossing shift follows −e/x′, while the crest shift follows −e′/x″. The estimator solves for the displacement against the periodic output’s continuous Fourier series. It gates poorly conditioned roots. Independent 80-decimal DFT roots agreed within 4.30 × 10⁻³⁰ seconds on the selected checks. These are mathematical displacements in reconstructed waveforms. [Raw crest, crossing, width, separation and slope measurements](transients.csv) · [Independent root checks](timing-oracle.csv)

The exact-edge experiment placed the top spectral line at the required pass edge, including 200 cycles per 441 input frames at 44.1 kHz. For the minimum filter, finite approximation contributed 1.19 × 10⁻¹⁷ RMS and runtime arithmetic contributed 2.10 × 10⁻¹⁷ at the sampled 16× oracle points. With the 4,097-tap filter those components were 3.41 × 10⁻¹⁸ and 2.15 × 10⁻¹⁷. At 21.5 kHz on the edge-rich stimulus the minimum filter’s finite error actually exceeded its arithmetic error. Across the entire preserved band, the maximum finite-prototype amplitude error was bounded by −321.36 dB for the minimum and −336.45 dB for the extra-margin design. The −320 dB coefficient criterion by itself cannot guarantee arithmetic dominance on every preserved transient. [Continuous stage bounds](spectral-stages.csv) [Exact-edge decomposition](edge-attribution.csv) · [Finite, raw, packing, input and runtime contributions](attribution.csv)

| Temporal result | Minimum | Extra margin | 95% | 98% | Reference |
|---|---:|---:|---:|---:|---:|
| Projected pre/post peak, worst across four factors (dB re ideal pulse peak) | −340.40 | −344.82 | −343.61 | −341.57 | −348.24 |
| Projected residual energy at 16× (FS²·s) | 2.07 × 10⁻³⁷ | 2.19 × 10⁻³⁷ | 2.64 × 10⁻³⁷ | 2.42 × 10⁻³⁷ | 1.74 × 10⁻³⁷ |
| Full-band pre-echo peak at 16× (dB re ideal pulse peak) | −185.15 | −186.18 | −192.54 | −197.85 | −207.12 |

Projection here limits the **input** spectrum to the profile’s passband and retains all output images. Full-band measurements let the pulse occupy the transition. The saved table also gives a common 20 kHz-family projection, desired-band and image-only components, pre/post energies, energy radius, a flat-spectrum pulse and the public trumpet recording. [Temporal and program residuals](echo.csv)

At 48 kHz the minimum filter’s first image measured −59.31 dB at 95.35% of Nyquist and −23.31 dB at 97.68%. The corresponding desired gains were −0.0094 and −0.615 dB. At Nyquist the two one-sided gains approach −6.02 dB. High-frequency content moving into this transition explains the larger full-band error. In an actual direct render of the trumpet probe, the minimum and reference filters differed by 1.32 × 10⁻¹⁷ RMS after common-passband projection and 3.44 × 10⁻⁸ RMS on the full-band input. The measured arithmetic residual against a 192-bit convolution oracle was 1.34 × 10⁻¹⁷ RMS on the projected input. [Native program renders](program.csv)

![Worst reconstruction image as the signal approaches Nyquist, and measured accuracy by fractional position](edge-and-phase.png)

Shared-dither experiments record ordinary TPDF results and an additional replay through the actual 24-bit device quantizer. Across the four shortened profiles, 138,240 in-band paired codes from the independent TPDF experiment had zero differences against the reference. The separate device quantizer replay also had zero differences in 341,820 paired in-band codes, with median quantization residual of 5.99 × 10⁻⁸ FS RMS. Finite paired-code agreement applies to the tested signals and seeds. [Transition and imaging](transition.csv) · [Independent TPDF](dither.csv) · [Device quantizer](device-dither.csv)

## What the hardware can do

The folded algorithm uses K(L−1) useful stereo products per input frame and 4K(L−1) bytes of compact coefficients. The tested phase-lane implementation pads one lane at factors ≥4; the comparison table gives actual runtime panel storage. Delay is K/(2 Fin) seconds. For the minimum filter at 16× this means 3,600 useful stereo products per input frame, 14,400 packed bytes, and 3,840 bytes of stereo history. At a 128-frame input block the active lane panel, history/input block and stereo output together occupy 54,016 bytes. The reference uses 61,440 products and 362,496 active bytes on the same basis.

| 48 → 768 kHz, stereo | Pi 4 one worker | Pi 4 two workers | M1 one worker |
|---|---:|---:|---:|
| Lowest product count | 10.4% | 6.2% | 0.9% |
| Extra numerical margin | 10.8% | 6.3% | 1.0% |
| 95% of Nyquist | 19.2% | 12.0% | 1.7% |
| 98% of Nyquist | 47.0% | 26.8% | 4.2% |
| Reference | 167.0% | 88.6% | 18.7% |

Percentages are median **elapsed compute time divided by audio duration** across three unpaced trials. Each high-factor call processed 128 input frames; the study also measured 8, 32 and 256 frames on the minimum filter. Each host used the same outside-in NEON research kernel. The M1 results are for that direct kernel. The Pi ran at a reported 1.5 GHz. At 16× on the minimum filter, the 8-frame Pi control consumed 10.3% of wall time with one worker and 17.1% with two. At 256 frames those figures were 10.9% and 5.4%. The helper split input frames and used persistent synchronization; one worker already left substantial time for other processing. [Pi trials](pi4.csv) · [Pi extra-margin control](pi4-guarded.csv) · [Mac trials](m1.csv) · [Mac extra-margin control](m1-guarded.csv)

In the matched one-minute Pi streaming tests, the 3,841-tap and 4,097-tap filters respectively used 0.113 and 0.101 core, with P99 block times of 322 and 272 µs. Both had zero late blocks. The separately timed, resident-history one-worker medians were 10.4% and 10.8% of the audio interval. The small reversal between these cohorts limits any claim that one takes fewer native cycles. The 95% and 98% profiles used 0.189 and 0.471 core in their 30-second streaming trials. The two-worker minimum trial with resident history had one late block despite its lower median wall time. These are interpolation and scheduling measurements with synthetic stereo input. End-to-end playback qualification would additionally exercise the mixer, EQ, device writes and negotiated output rate. [Streaming results](pi4-stream.csv) · [Matched extra-margin streaming run](pi4-guarded-stream.csv)

![Numerical residuals, hardware occupancy, working memory and group delay for the measured operating points](tradeoffs.png)

[Reproduction instructions](REPRODUCE.md) · [Persistent research notes](NOTES.md)
