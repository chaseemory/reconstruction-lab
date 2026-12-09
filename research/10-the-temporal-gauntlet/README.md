# Reconstruction Lab X — The Temporal Gauntlet

> **Historical recommendation.** The candidates carried forward into the Lab XI search document the decision at this stage. Lab XI Part II supersedes that selection with TPDF, Gentle, Deep and Rontist. [Final comparison](../11-the-last-stand-of-noise-shaping/part-ii/README.md) · [Current implementation package](../11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

**How much of Standard’s transient timing survives conversion to integer PCM?** At 48 → 768 kHz, Standard’s full-band RMS crest displacement was **0.424 attoseconds** on the historical 141 cases. Delivering 32-bit PCM raised it to **1.38 picoseconds with flat TPDF, 4.34 ps with the retuned inverse Chebyshev, and 11.9 ps with direct order 48**. After applying the same strictly supported audible-band projection to the ideal, Standard and PCM, Standard and several shaped outputs all measured **0.0123 as** to three significant figures. The same PCM words support both findings. [Timing distributions](timing-summary.csv) · [Measurement conventions](METHODS.md)

We ran the archived 19,777-tap Standard outside-in kernel and the native split-FP64 quantizers on the Mac. Seventeen candidates cover both 16× rates and both significant word depths. The survey includes 1,647 stimulus/offset combinations per rate, the original 141 cases, four held-out signals, isolated pulses, seven private music excerpts and an independent 256-seed challenge. There were 1,833,560 case/seed/depth/view observations in the main and protected-band archives. These include repeated views of the same stream. The admitted streams had zero clips and arithmetic faults. [Candidate manifest and coefficient hashes](manifest.csv) · [Reproduce or inspect an individual result](REPRODUCE.md)

## What reaches the integer stream

The following RMS figures measure **delivered minus analytical** on the 48 kHz historical cohort. The waveform reference is full-scale peak. Timing columns use corresponding features at 32 bits. Each stochastic design gets the same three dither seeds. Failed or absent correspondences are counted separately. The archive also gives signed quantization-only and interpolation-only results, tail quantiles and the worst individual case. [Waveform and spectral moments](waveform-summary.csv) · [Feature statistics](timing-summary.csv) · [Correspondence counts](topology.csv)

| Output | Full waveform, 24-bit dBFS | Full waveform, 32-bit dBFS | Rising zero, 32-bit fs | Crest, 32-bit ps | Maximum slope, 32-bit ps |
|---|---:|---:|---:|---:|---:|
| Standard before PCM | −330.6 | −330.6 | 0.00000103 | 0.000000424 | 0.0000323 |
| Nearest, undithered | −149.3 | −197.4 | 31.3 | 0.789 | 111 |
| Flat TPDF | −144.5 | −192.6 | 53.1 | 1.38 | 206 |
| Retuned inverse Chebyshev | −134.5 | −182.7 | 169 | 4.34 | 689 |
| Lower-gain inverse Chebyshev | −130.5 | −182.3 | 180 | 4.94 | 805 |
| Compact elliptic | −129.4 | −181.1 | 220 | 5.47 | 858 |
| Historical deep inverse Chebyshev | −128.1 | −176.3 | 364 | 9.50 | 1,542 |
| Reach 400R | −128.4 | −176.6 | 342 | 10.9 | 1,603 |
| Direct order 48, unity guard | −127.1 | −175.3 | 424 | 11.9 | 1,765 |

Nearest rounding achieved the lowest broadband RMS on this cohort, with deterministic, signal-dependent error. Flat TPDF achieved the lowest broadband RMS among the dithered choices. Retuning bought a useful intermediate point. The exact archived 768 kHz bank predicts **−182.676 dBFS broadband and +10.351 dB peak gain** at 32 bits. It is search record 39. Record 3 is its 705.6 kHz counterpart. At 705.6 kHz and 32 bits the lower-gain design edged out the retune on crest RMS, **5.38 vs. 5.82 ps**, while their maximum-slope RMS values both rounded to 0.838 ns. At 768 kHz and 24 bits, full-band crest RMS was **0.361 ns flat, 1.12 ns retuned, 2.50 ns historical deep and 2.83 ns direct order 48**. [Stored-bank predictions](predictions.csv) · [Paired seed uncertainty](paired-seed-intervals.csv)

![Full-band and projected timing distributions for the archived candidates](figures/distributions.png)

## Where bandwidth changes the answer

These 768 kHz measurements use the same central PCM words in every view. The protected audio projection is nearly flat up to 19.1 kHz, rolls off smoothly, and is exactly zero from 20 kHz upwards. The protected source projection translates the same edge treatment to 24 kHz. The literal 20 kHz column retains every in-band Fourier bin, including DC, in the periodically repeated observation. The methods also report the softer edge and the corresponding 22.05 kHz source projection for the other family. [Projection definitions and convergence](METHODS.md) · [Results at both rates and depths](waveform-summary.csv)

| Output | Literal 20 kHz, 32-bit dBFS | Protected 20 kHz, 32-bit dBFS | Protected source, 32-bit dBFS | Protected 20 kHz, 24-bit dBFS | Protected source, 24-bit dBFS |
|---|---:|---:|---:|---:|---:|
| Standard before PCM | −336.5 | −336.7 | −335.9 | −336.7 | −335.9 |
| Flat TPDF | −205.1 | −205.4 | −204.5 | −157.2 | −156.4 |
| Retuned inverse Chebyshev | −220.9 | −336.7 | −286.5 | −311.7 | −238.3 |
| Historical deep | −216.4 | −336.7 | −335.6 | −336.7 | −299.6 |
| Reach 400R | −218.2 | −336.7 | −335.9 | −336.6 | −310.5 |
| Direct order 48, unity guard | −214.5 | −336.7 | −217.3 | −336.7 | −169.1 |

Three effects explain the change in ranking.

- **The record boundary matters.** Repeating a finite dither stream creates an endpoint discontinuity. The literal brick-wall projector spreads it into the central waveform. For the deep 32-bit design, literal 20 kHz crest RMS was **0.85 fs**. With long surrounding history and the protected edge it was **0.0123 as**. Both quantities are measurable. Neither can be inferred from a stationary in-band noise figure alone. [Record-length controls](boundary.csv) · [Guard and transition controls](protected-convergence.csv)
- **The source band extends above 20 kHz.** Direct order 48 raised protected-source crest RMS from Standard’s **0.0134 as to 9.58 fs** at 32 bits. Reach 400R measured **0.0136 as** and historical deep **0.0141 as**. The order-48 guard shelf occupies frequencies the interpolator preserves. Tightening its guard improved source-band waveform RMS from −217.3 to −228.4 dBFS, still far from Standard. Likewise, Reach 14 and Ensemble 31 gave similar full-band crest RMS (7.49 and 7.56 ps), but their protected-source waveform errors were −335.8 and −234.5 dBFS. [Actual NTFs and measured noise](figures/spectra-1.png) · [Bandwidth comparisons](figures/bandwidth.png)
- **Once Standard dominates, additional suppression has little leverage.** At 32 bits the guarded 20 kHz quantization RMS fell below one tenth of interpolation RMS on **100%** of historical case/seed pairs for historical deep and Reach 400R, and **86%** for the retune. At 24 bits the retune still contributes appreciably. Its protected-audio crest RMS was **0.105 as**, versus **0.0123 as** for Standard. A single stationary −330 dBFS threshold cannot specify total error across depths, filters and measurement bandwidths. [Per-stage crossover](stage-crossover.csv)

The analogue low-pass models pass appreciably more ultrasonic noise. Among shaped candidates, Ensemble 31 had the lowest historical waveform RMS on the modeled 40 kHz second-order filter at 32 bits (−200.7 dBFS). Flat TPDF measured −201.8 dBFS. Historical deep and Reach 400R exchanged places on crest timing as the bandwidth changed. Reach 400R measured **0.412 ps** through that model versus **0.573 ps** for historical deep, despite its larger full-band crest displacement. These are digital calculations using specified transfer functions. [Rankings by view and stage](rankings.csv)

The large reduction in crest and maximum-slope displacement under common protected-band projection shows how much of the full-band displacement can arise from ultrasonic residuals. When a linear transfer rejects a residual component, that component can no longer move a feature in its output. A true delay or a change in phase within the occupied audible band can survive the same transfer. Filtering also changes the analytical feature's local slope or curvature, so any comparison must locate the feature again in both waveforms. [Lab XI Part II compares RMS, median and maximum for all four profiles](../11-the-last-stand-of-noise-shaping/part-ii/README.md#where-does-temporal-fidelity-matter)

## Predicting a displaced feature

The derivative rule for a Fourier transform and first-order perturbation of a simple root already predict the hierarchy. The experiment asks how far those predictions carry when we can inspect the actual continuous roots. A stationary moment predicts an RMS scale over draws at a given geometry. A local perturbation uses the signed residual at one feature to predict its shift on one draw. A large rank correlation alone tests neither feature identity nor the tail on shallow features.

A rising zero responds to the local error divided by the local slope. A crest responds to the first derivative of the error divided by curvature. The time of maximum slope responds to the second derivative divided by the third derivative of the reference. This makes high-frequency residuals increasingly costly. On the held-out 768 kHz, 32-bit full-band signals, Spearman rank correlation across the 15 dithered choices was **0.979** for crossing error against waveform power M0, **0.975** for crest error against first-derivative power M2, and **0.982** for maximum-slope error against second-derivative power M4. Waveform power alone gave 0.914 and 0.932 for the latter two. M2 also gave 0.986 for maximum slope. The existing banks do not cleanly separate M2 from M4. [Held-out rank tests](rank-correlations.csv) · [Prediction errors and first-order checks](prediction-check.csv)

Conditioning limits what those correlations can predict. For example, the local first-order estimate for Reach 400R’s held-out full-band maximum slopes had a relative RMS discrepancy of 0.216 at 32 bits. At 24 bits the historical deep design matched only **181 of 228** held-out full-band main crests. Forty-one were missing from the predefined interval and six had the wrong orientation. Restricting the historical 768 kHz full-band comparison to features matched by every candidate retained all 423 seeded crests at both depths. It retained all 423 maximum slopes at 32 bits and 348 at 24 bits. On those 348, retuned and historical deep gave 70.1 and 99.7 ns RMS maximum-slope displacement. An unresolved case or an erased projected feature never counts as a small timing error. [Common-feature comparison](common-features.csv) The 256-seed fixed-case comparison separates dither variation from stimulus variation. [Root statuses](topology.csv) · [Seed results](independent-seeds.npz) · [Conditioning and perturbation plots](figures/conditioning.png)

## Echoes, music and numerical limits

On the broadband pulse at 768 kHz and 32 bits, single-stream full-band RMS was −340.5 dBFS for Standard, −192.7 for flat TPDF and −176.2 for historical deep. Coherently averaging 32 deep-shaper seeds reduced the residual to −191.3 dBFS, close to the 15.05 dB expected for incoherent noise. An individual PCM stream retains the larger floor on both sides of the event. The archive separates pre/post peaks, integrated energies, time envelopes and the coherent component. [Echo results](coherent-echo.csv) · [Echo and timing frontier](figures/echo-frontier.png) · [Complete-history isolated pulses](isolated.csv)

On the 768 kHz private excerpts, median channel RMS quantization error was −192.7 dBFS for flat TPDF, −182.7 for retuned, −176.3 for historical deep and −176.6 for Reach 400R. Through the 40 kHz model those levels became −202.1, −196.4, −192.6 and −197.4 dBFS. Music is compared with the actual Standard stream. The analytical cases supply the independent continuous reference. [Per-excerpt measurements](music.csv)

The signed interpolation and quantization residuals reproduce the delivered residual, including their power cross term. Four historical features over all 141 cases replayed within **1.25 × 10⁻²⁹ s** of their earlier signed displacements. Independent 84- and 104-decimal-digit full-waveform roots, exact dyadic subtraction, mixed-band injections and high-precision direct band projection check different parts of the measurement. On the 32-bit direct-projection fixture, the largest equivalent crest disagreement was **9.35 × 10⁻²⁹ s**, and the maximum-slope disagreement **1.60 × 10⁻²⁶ s**. Resolution depends on word depth, geometry and derivative order. Tiny differences between tied, interpolation-limited totals do not establish a further gain in timing bits. [Resolution by metric](resolution.csv) · [Historical replay](historical-replay.csv) · [Independent roots](absolute-roots.csv) · [Independent projection](high-projection.csv)

## What Lab XI should optimize

The following was the recommendation at the end of this stage. [Current four-profile selection](../11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

Carry **flat TPDF, the retuned and lower-gain inverse Chebyshevs, historical deep, and Reach 400R** forward as distinct controls. Keep direct order 48 as the stress case for bandwidth and endpoint sensitivity. If the objective is accurate full-band transients subject to preserving Standard in-band, constrain the incremental quantizer error under both an audible and a source-band projection. Then compare feasible designs on **M0, M2 and M4** and on held-out feature displacement divided by its predicted sensitivity. Predeclare the frequency bands, stimulus distribution and allowable increment before optimization. The three moments have different units and different predictive roles. The measured correlations support a Pareto comparison first; they cannot identify unique scalar weights or predict the worst shallow crest. [Measured versus moment predictions](figures/moments.png) · [Per-stimulus comparison with Standard](figures/relative-to-standard.png) · [Cumulative spectral powers](figures/spectra-2.png)

The [methods](METHODS.md), [reproduction guide](REPRODUCE.md) and [lossless per-observation records](records/) support independent comparisons using different thresholds, cohorts or feature acceptance rules.
