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

## Implementation decision

The four profiles are intended for implementation in Attokin and Contour at both depths, including Deep at 24 bits. TPDF is the default. Gentle is a practical option. Deep and Rontist are experimental options for controlled comparison. [Profile names and provenance](../../../references/QUANTIZER-PROFILES.md)

- **TPDF** retains the lowest broadband residual and needs no feedback state. Keep it as the 24- and 32-bit default.
- **Gentle** is the lowest-cost optional source-protection mode at either depth. Its measured 768 kHz, 32-bit historical crest RMS increased by 5% from flat while protected-source crest RMS fell by 79%.
- **Deep** serves experiments prioritizing the reconstructed source band. Use the exact rate- and depth-specific order-32 bank. The full-band cost is higher at 24 bits, where the stationary broadband residual reaches −132.20 dBFS.
- **Rontist** is the rate-specific order-17 Hump 2 bank. Carry it forward for controlled comparisons prioritizing full-band slope timing. Its crossing, broadband and downstream costs remain visible at both depths.

At 768 kHz and 32 bits the warmed M1 kernels consumed 0.32%, 1.03%, 3.22% and 2.01% of one core respectively. Block partitioning, scalar/SIMD code identity, isolated channel overload and replay passed. A cold switch into Deep took up to 14.51 ms across the tested configurations to meet the projected recovery criterion. Prewarming from the actual preceding samples recreated the continuously warm destination codes. Use pre-rendered intervals and exclude the splice from scored listening comparisons. Cross-platform implementation, transport packing and application scheduling still need formal verification and integration testing. [State and rail certificates](implementation/rail-certificates.csv) · [Switching trials](switch-recovery.csv) · [Native costs](native-cost.csv) · [Oracle and reference vectors](implementation/README.md)

[Measurement methods](METHODS.md) · [Reproduce or inspect a single case](REPRODUCE.md) · [Coverage audit](coverage.csv) · [Checkpoint history](PROGRESS.md) · [All figures](figures/)
