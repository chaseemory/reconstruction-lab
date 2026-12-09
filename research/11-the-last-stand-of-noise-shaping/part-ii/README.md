# Lab XI, Part II — The Final Four

**Keep flat TPDF as the default at both depths.** Gentle buys 14.09 dB of whole-source-band protection with one biquad. Deep delivers approximately −330 dBFS across the whole source band at both depths, but that leaves measurable timing error even inside the protected band. Rontist improves full-band maximum-slope timing at every tested rate and depth. Its crest result depends on word depth, feature conditioning and measurement bandwidth. [Consolidated results, including unquantized Standard](comparison.csv) · [Exact four-profile implementation](implementation/README.md)

## What the four streams contain

These are integrated stationary RMS predictions in dBFS relative to full-scale peak at 48 → 768 kHz. Paired entries give **24-bit / 32-bit** results. The last column gives full-band waveform, first-derivative and second-derivative power relative to flat TPDF in dB. The native quantizer acts on the same Standard FP64 words in every comparison.

| Profile | DC–20 kHz | DC–24 kHz | Full band | Peak NTF gain | J₀ / J₂ / J₄ |
|---|---:|---:|---:|---:|---:|
| TPDF | −157.33 / −205.49 | −156.54 / −204.70 | −144.49 / −192.66 | 0 dB | 0 / 0 / 0 |
| Gentle | −172.63 / −220.80 | −170.62 / −218.79 | −143.70 / −191.87 | +1.97 dB | +0.79 / +1.00 / +0.97 |
| Deep, 24-bit | −330.79 | −330.00 | −132.20 | +12.64 dB | +12.29 / +12.64 / +12.64 |
| Deep, 32-bit | −330.79 | −330.00 | −184.20 | +8.78 dB | +8.46 / +8.78 / +8.78 |
| Rontist | −177.15 / −225.32 | −176.55 / −224.71 | −140.66 / −188.82 | +13.81 dB | +3.84 / −0.88 / −1.92 |

Deep's native whole-source measurements were **−329.973 and −330.000 dBFS** at 705.6 kHz and **−329.984 and −329.975 dBFS** at 768 kHz, in 24/32-bit order. Each 95% seed-bootstrap interval includes −330. The estimate uses 16 independent stereo seeds per configuration. Shorter spectral windows admit enough noise from just beyond the source edge to shift the result by several tenths of a decibel. The measured means support the design target within the stated uncertainty. [Independent meter and intervals](source-meter.csv) · [Absolute measured densities](figures/density.png) · [Continuous responses at 705.6](figures/ntf-705600.png) and [768 kHz](figures/ntf-768000.png) · [Integrated bands and moments](spectral.csv)

At 24 bits, Deep moves enough noise above the source band to bring full-band error to −132.20 dBFS at 768 kHz. The SMSL manual quotes 132 dB balanced-output SNR but gives no bandwidth or weighting for that figure. A meaningful scale comparison needs both the voltage reference and the integration conditions. [Digital residuals and representative analog line outputs](../../../references/DAC-NOISE.md)

## How much of Standard survives?

These RMS displacements are relative to the analytical input waveform on the historical **141-case, 768 kHz, 32-bit** cohort. Each column compares corresponding features accepted for all five waveforms. The protected-source projection rolls off below 24 kHz. The full-band measurement retains frequencies through 384 kHz.

| Delivered waveform | Full rising crossing | Full crest | Full maximum slope | Protected-source crest |
|---|---:|---:|---:|---:|
| Standard before quantization | 1.04 zs | 0.424 as | 32.33 as | 13.45 zs |
| TPDF | 53.06 fs | 1.379 ps | 206.15 ps | 25.21 fs |
| Gentle | 62.83 fs | 1.449 ps | 222.28 ps | 5.41 fs |
| Deep | 147.70 fs | 3.801 ps | 605.92 ps | 16.36 zs |
| Rontist | 98.44 fs | 1.135 ps | 162.55 ps | 2.11 fs |

Deep gives the closest protected-source result of the four. Historical protected-source waveform error rose from −335.89 dBFS for Standard to −328.86 dBFS at 32 bits. Crest displacement rose by 22%, rising-crossing displacement rose from 2.52 to 9.94 zs and maximum-slope displacement rose from 85.43 to 137.43 zs. At 24 bits the corresponding Deep results were 18.61, 8.94 and 148.81 zs for crest, crossing and maximum slope. Across **all 1,647 stimulus/offset combinations** at 768 kHz and 32 bits, protected-source crest RMS rose from 7.31 as for Standard to 26.74 as for Deep. The quiet and near-edge fixtures change the scale of the result. [Preservation by bandwidth](figures/preservation.png) · [Signed interaction and dominance fractions](attribution.csv) · [Individual and common-root distributions](timing.csv)

### Does Rontist's advantage generalize?

The following ratios compare total delivered RMS for Rontist against TPDF over the complete matched population. A value below one favors Rontist.

| Output rate | Depth | Full-band crest ratio | Full-band maximum-slope ratio |
|---|---:|---:|---:|
| 705.6 kHz | 24 | 1.185 | 0.821 |
| 705.6 kHz | 32 | 0.966 | 0.870 |
| 768 kHz | 24 | 1.188 | 0.811 |
| 768 kHz | 32 | 0.961 | 0.792 |

Rontist improved historical crest timing at both depths. Its **complete-corpus crest RMS worsened by about 19% at 24 bits**, even though it won more than half of the paired 768 kHz crests. Large displacements on quiet, poorly conditioned features carry considerable RMS weight. The full-band maximum-slope advantage also reversed after downstream filtering. At 768 kHz and 32 bits its RMS ratios were 1.25, 1.65 and 1.33 through the illustrative 40, 55 and 120 kHz low-pass filters. Local derivative predictions are most reliable for isolated, well-conditioned features. The archive includes missing and ambiguous roots, extra extrema, conditioning and resolution flags. [Paired results](rontist-vs-flat.csv) · [Per-stimulus results](per-stimulus.csv) · [Correspondence counts](correspondence.csv) · [Held-out prediction](figures/prediction.png) · [512- and 2,048-seed controls](seed-comparison.csv)

The 24-bit reversal also shows why a good RMS prediction can coexist with large errors on individual crests. On the complete 768 kHz, 24-bit common crest population (4,583 accepted observations), the stationary moment model predicted **37.46 ns** of incremental Rontist displacement, close to the measured **37.98 ns**. Yet the RMS discrepancy of the signed local first-order predictions was **46.7%** of measured incremental RMS. At 32 bits that discrepancy was **3.35%** on 4,941 accepted observations. The first test compares aggregate scales. The second asks how accurately a perturbation locates each surviving feature. Missing or ambiguous features remain separate outcomes. [Stationary and local predictions](attribution.csv) · [Correspondence counts](correspondence.csv)

## Transients, music and integer differences

The isolated pulse and 32-seed echo probes distinguish the error in one delivered stream from the component that survives coherent averaging. Deep's 32-bit protected-source pulse residual measured about −330 dBFS in an individual-stream RMS measurement and −342 dBFS after coherent averaging. On the 768 kHz unity-EQ music fixture, broadband residual measured −192.66, −191.89, −184.21 and −188.85 dBFS for TPDF, Gentle, Deep and Rontist respectively. The seven original excerpts and their post-PEQ controls are represented by numerical measurements and hashes. The reference for music is the actual incoming FP64 stream. [Echo envelopes](figures/echo.png) · [Isolated pulse figure](figures/isolated-pulse.png) · [Isolated pulse data](isolated-views.csv) · [Music provenance](inputs.csv) · [Measured streams](stream-results/)

For one matched 768 kHz, 32-bit multitone draw (seed 97), TPDF differed from Gentle on 17.88% of codes, Deep on 69.88% and Rontist on 45.35%. RMS differences were 0.423, 1.294 and 0.722 codes respectively. Equalizing broadband power in the illustrative polynomial model still left Rontist's AC noise/noise intermodulation about 4.75 dB above flat. These numerical comparisons support a blinded protocol with matched gain, format, headroom and transport. Audibility remains an experimental question. [Full difference spectra](figures/pairwise.png) · [Source-edge detail](figures/pairwise-source-detail.png) · [Independent-seed controls and code histograms](stream-results/768000-32/) · [Downstream results](figures/downstream.png)

## Where Does Temporal Fidelity Matter?

Unquantized Standard's crest RMS fell from **424.3 zs** over the full output band to **25.49 zs** through LP40 and **13.45 zs** under source protection, on the same 423 historical crest observations. The digital interpolator produced one stream. What changed was the bandwidth in which we located the crest, in both that stream and its analytical reference.

| Measurement boundary | What the comparison preserves |
|---|---|
| Full band | The continuous trigonometric reconstruction of the output words through 384 kHz at 768 kHz output (352.8 kHz in the other family). This includes all representable ultrasonic residuals. |
| LP40 | The same complex second-order 40 kHz Butterworth response on both waveforms, with no separate time alignment. It attenuates ultrasonic noise progressively and retains some of it. The third-order LP55 and fourth-order LP120 provide two other downstream sensitivity checks. |
| Protected source | A common projection with zero gain from source Nyquist (24 or 22.05 kHz) upwards. Its passband rolls off before that edge, so this tests preservation of the protected part of the source spectrum. |
| Protected audio | The same edge treatment at a fixed 20 kHz. It isolates differences available to a linear observer with that bandwidth. It supplies neither a listening threshold nor a model of an individual listener. |

Both protected views use 24,576 output frames of surrounding history per side and a 60 Hz Gaussian transition centered 600 Hz below the edge. These measurements locate features in the projected waveform. A stationary noise spectrum and a sharp cutoff applied to a periodically repeated short excerpt answer different questions. The archive identifies the pre-roll for each view, including the changed stochastic realization on cases newly extended for the protected measurements. [Measurement conventions](METHODS.md#waveforms-time-and-root-validity) · [LP55 and LP120 results](comparison.csv)

### The same five waveforms at four bandwidths

Each cell gives **RMS / median absolute / maximum observed absolute** displacement from the correspondingly filtered analytical feature. The chain is 48 → 768 kHz, native FP64 Standard, unity EQ, then 32 significant bits for the four PCM paths. Standard is the pre-quantization reference. Rontist is Hump 2. The historical 141 stimulus/offset combinations use matched seeds 11, 97 and 541. Standard's deterministic result is repeated for pairing. All five waveforms must have a unique, correctly oriented root in the prescribed interval. The counts apply *within* each feature and view. Protected audio has 57 observations per principal feature with no analytical anchor after projection, leaving 366. No displacement is assigned to those observations. [Root status counts](correspondence.csv)

**Full band**

| Waveform | Rising crossing (n = 423) | Falling crossing (n = 423) | Crest (n = 423) | Maximum slope (n = 423) |
|---|---:|---:|---:|---:|
| Standard | 1.035 zs / 489.1 ys / 4.356 zs | 1.961 zs / 562.5 ys / 10.75 zs | 424.3 zs / 6.223 zs / 1.952 as | 32.33 as / 72.5 zs / 180 as |
| TPDF | 53.06 fs / 3.49 fs / 334.9 fs | 84.77 fs / 4.26 fs / 613.1 fs | 1.379 ps / 36.92 fs / 5.919 ps | 206.2 ps / 482.6 fs / 951.1 ps |
| Gentle | 62.83 fs / 3.628 fs / 361.4 fs | 90.25 fs / 4.213 fs / 608.8 fs | 1.449 ps / 42.12 fs / 6.365 ps | 222.3 ps / 547.7 fs / 1.009 ns |
| Deep | 147.7 fs / 8.588 fs / 957.7 fs | 211.3 fs / 9.977 fs / 1.207 ps | 3.801 ps / 102.9 fs / 20.22 ps | 605.9 ps / 1.162 ps / 2.779 ns |
| Rontist | 98.44 fs / 5.879 fs / 596.5 fs | 126.1 fs / 4.94 fs / 1.058 ps | 1.135 ps / 31.22 fs / 5.363 ps | 162.5 ps / 390.5 fs / 828.9 ps |

**LP40**

| Waveform | Rising crossing (n = 423) | Falling crossing (n = 423) | Crest (n = 423) | Maximum slope (n = 423) |
|---|---:|---:|---:|---:|
| Standard | 789.9 ys / 394 ys / 2.95 zs | 1.929 zs / 404.9 ys / 14.2 zs | 25.49 zs / 564.3 ys / 111.8 zs | 681.2 zs / 2.488 zs / 4.836 as |
| TPDF | 18.15 fs / 987 as / 95.11 fs | 32.46 fs / 1.421 fs / 193.9 fs | 93.14 fs / 1.776 fs / 553.3 fs | 4.683 ps / 11.83 fs / 22.71 ps |
| Gentle | 14.41 fs / 871.4 as / 94.11 fs | 21.72 fs / 846.2 as / 131.5 fs | 92.51 fs / 1.858 fs / 633.2 fs | 5.086 ps / 13.14 fs / 20.47 ps |
| Deep | 30.95 fs / 2.478 fs / 176.9 fs | 50.26 fs / 2.237 fs / 336.6 fs | 247 fs / 5.636 fs / 1.326 ps | 12.48 ps / 35.13 fs / 70.49 ps |
| Rontist | 60.3 fs / 3.003 fs / 323.8 fs | 68.09 fs / 2.492 fs / 476.5 fs | 242.3 fs / 4.559 fs / 1.254 ps | 6.942 ps / 16.88 fs / 48.6 ps |

**Protected source**

| Waveform | Rising crossing (n = 423) | Falling crossing (n = 423) | Crest (n = 423) | Maximum slope (n = 423) |
|---|---:|---:|---:|---:|
| Standard | 2.516 zs / 498.5 ys / 13.23 zs | 3.133 zs / 648.3 ys / 13.23 zs | 13.45 zs / 311.6 ys / 71.36 zs | 85.43 zs / 455.5 ys / 533.3 zs |
| TPDF | 13.27 fs / 1.325 fs / 75.14 fs | 25.18 fs / 2.437 fs / 115.3 fs | 25.21 fs / 1.071 fs / 110.4 fs | 213.5 fs / 1.034 fs / 1.094 ps |
| Gentle | 2.73 fs / 284.3 as / 13.49 fs | 4.847 fs / 347.4 as / 24.3 fs | 5.409 fs / 224.2 as / 25.17 fs | 47.21 fs / 248.3 as / 222.7 fs |
| Deep | 9.937 zs / 1.12 zs / 54.34 zs | 13.56 zs / 905.1 ys / 104 zs | 16.36 zs / 652.5 ys / 79.19 zs | 137.4 zs / 744.3 ys / 853.6 zs |
| Rontist | 1.914 fs / 170.8 as / 9.093 fs | 2.739 fs / 195.3 as / 14.62 fs | 2.109 fs / 81.06 as / 11.71 fs | 13.17 fs / 86.69 as / 71.87 fs |

**Protected audio**

| Waveform | Rising crossing (n = 366) | Falling crossing (n = 366) | Crest (n = 366) | Maximum slope (n = 366) |
|---|---:|---:|---:|---:|
| Standard | 2.827 zs / 1.109 zs / 8.145 zs | 2.98 zs / 1.38 zs / 8.885 zs | 12.34 zs / 977.9 ys / 58.96 zs | 71.64 zs / 1.221 zs / 324.3 zs |
| TPDF | 13.46 fs / 5.658 fs / 60.13 fs | 25.87 fs / 7.321 fs / 109.4 fs | 17.01 fs / 3.475 fs / 76 fs | 147.4 fs / 3.659 fs / 616 fs |
| Gentle | 2.576 fs / 939 as / 15.28 fs | 3.573 fs / 1.267 fs / 14.27 fs | 2.907 fs / 572.1 as / 13.43 fs | 19.26 fs / 645.8 as / 119.3 fs |
| Deep | 8.782 zs / 4.005 zs / 41.4 zs | 11.04 zs / 4.614 zs / 80.33 zs | 15.42 zs / 2.126 zs / 82.99 zs | 89.21 zs / 2.726 zs / 431.9 zs |
| Rontist | 1.88 fs / 613.1 as / 8.188 fs | 2.177 fs / 834.3 as / 10.77 fs | 1.901 fs / 327.2 as / 9.177 fs | 10.24 fs / 344 as / 60.09 fs |

For a comparison with **exactly the same 366 crests in all four views**, Standard's RMS sequence is **456.1 → 27.41 → 14.46 → 12.34 zs**. The reduction survives holding the features fixed. Other features behave differently. Standard's rising-crossing RMS *increased* from 1.035 zs full band to 2.516 zs under source protection on the same 423 observations. [Reproduce the cross-boundary check](temporal_boundaries.py)

![Four log-scale timing panels showing median absolute, RMS and maximum absolute displacement for the five waveforms at each measurement boundary](figures/temporal-boundaries.png)

The [consolidated CSV](temporal-boundaries.csv) retains the archived precision in seconds, accepted and requested counts, seeds and worst-case identifiers for the historical and complete 1,647-case schedules at both rates and depths. Its `total` rows supply the tables. Its `quant` rows measure the signed PCM displacement minus the signed Standard displacement *at each matched feature* before aggregation. For Standard that increment is zero. The source archive also retains individual-profile populations and numerical resolution flags. For example, on the complete 768 kHz, 24-bit full-band comparison, 4,246 rising crossings and 4,583 crests passed the common-root test out of 4,941 requested observations each. Quiet, shallow and near-edge fixtures can change both the admitted population and its tails. [Original timing distributions](timing.csv) · [Stimulus breakdown](per-stimulus.csv) · [Resolution and signed attribution](attribution.csv)

### Which advantages survive filtering?

- **Gentle and TPDF nearly tie on LP40 crest RMS** (92.51 and 93.14 fs). The median favors TPDF (1.776 versus 1.858 fs), as does the maximum (553.3 versus 633.2 fs). Gentle improves both crossing directions on all three statistics. For maximum slope it has a smaller worst displacement and a larger RMS than TPDF. A typical displacement can be much smaller than the RMS. TPDF's full-band maximum-slope median is 482.6 fs, its RMS is 206.2 ps and its largest observed displacement is 951.1 ps.
- **Rontist wins full-band crest and maximum-slope RMS among the four quantizers** on this historical cohort. Through LP40 it loses to both TPDF and Gentle on both features. Under either strict projection it beats both again on all four RMS features, while Deep comes closest to Standard. For example, Rontist's historical crest RMS relative to TPDF is 0.823× full band, 2.60× through LP40, 0.084× under source protection and 0.112× under audio protection. Its lower protected-band noise explains why it can improve on TPDF there even after its full-band derivative advantage has ceased to explain the ranking. The complete-corpus 24-bit crest reversal above is a separate result. [Matched Rontist/TPDF comparisons](rontist-vs-flat.csv) · [Spectral moments by band](spectral.csv)
- **Deep preserves much of Standard's protected crest accuracy at a measurable cost elsewhere.** On the historical source projection its total crest RMS is 16.36 zs, 1.22× Standard's 13.45 zs. Its *incremental* quantizer displacement is 13.25 zs RMS. The signed interaction explains why subtracting the two total RMS values would understate the quantizer contribution. On protected audio the corresponding totals are 15.42 and 12.34 zs. On the full band Deep's 3.801 ps is 2.76× TPDF's crest RMS. [Stage RMS and signed interaction](attribution.csv)

### What a linear observer can retain

Write the delivered waveform as $y=x+e$. Applying a common linear transfer gives $G*y=G*x+G*e$. If $G*e=0$, both the output waveforms and their corresponding features coincide. More generally, for an isolated simple feature, the leading displacements are $-e/x'$ at a crossing, $-e'/x''$ at a crest and $-e''/x'''$ at a maximum slope. In each projected view these expressions use the **filtered residual and the filtered reference** at the reference feature. Each differentiation multiplies a Fourier component by $i2πf$. A small ultrasonic residual can therefore move a full-band derivative feature appreciably. Filtering also changes the reference slope or curvature, and can remove a feature altogether.

Lab VI measured this mechanism before integer quantization. For Standard outside-in at 48 → 768 kHz on the 5 kHz background transient at offset 160/256 of an input frame, **55.74%** of total waveform residual energy lay strictly above input Nyquist. That share rose to **99.5201%** for the first derivative and **99.9977%** for the second. These fractions describe one interpolation residual relative to the analytical waveform. They explain how the full and protected timings can differ so sharply without assigning those same energy fractions to a PCM profile. [Lab VI archived stages, Standard 16× control `outside`](../../06-why-accurate-samples-can-shift-a-transient/stages.csv) · [Derivative-energy calculation](../../06-why-accurate-samples-can-shift-a-transient/metrics.py)

Two signals with the same complex spectrum in a linear observer's passband give that observer the same waveform if it rejects all their differences outside the passband. A genuine delay multiplies occupied in-band components by $e^{-i2πfτ}$ and survives common filtering. Frequency-dependent in-band phase changes can also reshape a transient. In Lab VIII's 18 kHz asymmetric pulse, desired-component phase alone predicted **4.254 µs** of crest displacement for the sharp minimum-phase model after removing DC delay. The measured displacement was **4.253 µs**. That mechanism differs from adding an ultrasonic residual that a later filter rejects. Sensitivity to an interaural delay likewise concerns a timing relationship between signals at the two ears. It supplies no threshold for a single stream's unrestricted crest displacement. [Lab VIII phase controls](../../08-ordinary-decibels/README.md#what-moves-a-transient)

A playback designer can preserve source-band information, protect the audible-band waveform including phase, and limit ultrasonic energy that downstream stages might convert into in-band error. Each objective favors a different spectral distribution. TPDF minimizes total stationary noise under the monic white-innovation model. Gentle trades a small broadband increase for source protection. Deep explicitly pays a larger broadband cost for much closer protected-source fidelity. Rontist shows how optimizing a full-band derivative can change crest and slope timing in opposite directions from a downstream comparison.

Full-band reconstruction describes exactly which digital signal the downstream chain receives. The protected-audio view bears more directly on linear in-band fidelity. Actual DAC processing, amplifiers, transducers and hearing introduce further transfer functions. A nonlinearity before ultrasonic attenuation can generate *new* in-band products. The equal-total-noise polynomial control above tests that mechanism separately. The observed full-band displacements alone establish neither its size in a real device nor perceptual discrimination among the profiles. [Downstream linear and nonlinear controls](figures/downstream.png) · [Underlying model results](stream-results/768000-32/nonlinear.csv)

## Implementation decision

The four profiles are intended for implementation in Attokin and Contour at both depths, including Deep at 24 bits. TPDF is the default. Gentle is a practical option. Deep and Rontist are experimental options for controlled comparison. [Profile names and provenance](../../../references/QUANTIZER-PROFILES.md)

- **TPDF** retains the lowest broadband residual and needs no feedback state. Keep it as the 24- and 32-bit default.
- **Gentle** is the lowest-cost optional source-protection mode at either depth. Its measured 768 kHz, 32-bit historical crest RMS increased by 5% from flat while protected-source crest RMS fell by 79%.
- **Deep** serves experiments prioritizing the reconstructed source band. Use the exact rate- and depth-specific order-32 bank. The full-band cost is higher at 24 bits, where the stationary broadband residual reaches −132.20 dBFS.
- **Rontist** is the rate-specific order-17 Hump 2 bank. Carry it forward for controlled comparisons prioritizing full-band slope timing. Its crossing, broadband and downstream costs remain visible at both depths.

At 768 kHz and 32 bits the warmed M1 kernels consumed 0.32%, 1.03%, 3.22% and 2.01% of one core respectively. Block partitioning, scalar/SIMD code identity, isolated channel overload and replay passed. A cold switch into Deep took up to 14.51 ms across the tested configurations to meet the projected recovery criterion. Prewarming from the actual preceding samples recreated the continuously warm destination codes. Use pre-rendered intervals and exclude the splice from scored listening comparisons. Cross-platform implementation, transport packing and application scheduling still need formal verification and integration testing. [State and rail certificates](implementation/rail-certificates.csv) · [Switching trials](switch-recovery.csv) · [Native costs](native-cost.csv) · [Oracle and reference vectors](implementation/README.md)

[Measurement methods](METHODS.md) · [Reproduce or inspect a single case](REPRODUCE.md) · [Coverage audit](coverage.csv) · [Checkpoint history](PROGRESS.md) · [All figures](figures/)
