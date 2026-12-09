# XI. The Last Stand of Noise Shaping

> **Historical recommendation.** The initial single-biquad nomination documents the decision at this stage. Lab XI Part II supersedes that selection with TPDF, Gentle, Deep and Rontist. [Final comparison](part-ii/README.md) · [Current implementation package](part-ii/implementation/README.md)

**Keep flat, full-amplitude TPDF as the default for both 24- and 32-bit PCM. Carry one optional source-band shaper into formal verification.** A single biquad bought 14.09 dB of suppression over the entire input band at both 16× rates. Its largest full-band moment penalty was +1.00 dB, equivalent to 12.2% in RMS for a fixed feature geometry. That is a useful exchange when source-band fidelity has explicit priority. Flat TPDF still minimizes total noise power, uses less CPU and needs no feedback state. The measurements supply no requirement to switch modes automatically with word depth. [Operating points](operating-points.csv) · [Exact single-section coefficients](one-section.json)

[Candidate names, coefficient provenance and implementation status](../../references/QUANTIZER-PROFILES.md)

## How much suppression does a small timing budget buy?

We capped **all three** full-band noise moments relative to flat TPDF. They measure waveform, first-derivative and second-derivative error power, respectively. The table gives the greatest **whole-source-band suppression in dB** under each cap. The source occupies one sixteenth of output Nyquist in both families. We rechecked finite candidates from either search at both physical rates. “Strict” requires a nondecreasing ultrasonic envelope. The ideal constraint acts pointwise above the source edge. The finite-bank check acts on mean powers in approximately 5 kHz bins.

| Maximum moment penalty | Ideal, free envelope | Best verified bank, free | Ideal, strict envelope | Best verified bank, strict |
|---:|---:|---:|---:|---:|
| +0.25 dB | 7.07 | 6.99 | 3.75 | 3.73 |
| +0.50 dB | 11.27 | 9.63 | 7.50 | 7.41 |
| +1 dB | 18.98 | 16.53 | 15.00 | 14.84 |
| +2 dB | 34.01 | 31.26 | 30.00 | 29.52 |
| +3 dB | 49.02 | 45.64 | 45.00 | 44.49 |
| +6 dB | 94.02 | 88.60 | 90.00 | 86.55 |
| +10 dB | 154.02 | 142.47 | 150.00 | 139.54 |

At the +1 dB budget, Gentle is 0.76 dB behind the best sampled bank under the same relaxed envelope screen and 4.89 dB below the free-envelope ideal. The strict ideal’s 15.00 dB belongs to its own constraint set. [Gerzon–Craven attribution and comparison of admissible sets](../../references/NOISE-SHAPING.md)

**There is no compelling knee.** For a 30 dB reduction across one sixteenth of the spectrum, monic normalization requires at least a 2 dB peak rise elsewhere. An ideal flat plateau outside that band attains this lower bound and gives almost exactly +2 dB derivative cost. That relation remains close to linear across the strict frontier. Waveform power rises more slowly at first. Curvature-based knee estimates move when plotted in linear power instead of decibels. The budget table is the more reproducible basis for choosing a mode. Finite entries are verified examples. Differences from ideal bounds leave room for better finite designs. [Ideal primal and dual solutions](ideal-at-budget.csv) · [Verified finite endpoints and designs](pooled-budgets.csv) · [Marginal costs and scaling sensitivity](knee-sensitivity.csv)

![Full-source moment frontiers for both rate families; dashed curves are ideal bounds](figures/frontier-source.png)

**The choice of protected band matters more than a small increase in order.** At 768 kHz the ideal strict 30 dB audio-only design costs about +1.65 dB in second-derivative power but suppresses the complete 24 kHz source band by only 6.12 dB. Protecting the entire source by 30 dB costs about +2.00 dB. Separate 30 dB audible and 27 dB source budgets cost about +1.91 dB. Extending protection with a smooth tail costs about +2.48 dB. Even the strict ideal requires approximately +0.20 dB derivative power at just 3 dB whole-source suppression. Across the strict finite designs the two derivative moments tracked closely, with rank correlations above 0.99 in the examined source-budget slices. [Audible-band frontiers](figures/frontier-audio.png) · [Bandwidth and downstream trade-offs](figures/protected-and-downstream.png) · [Moment coupling](moment-coupling.csv)

## What survives the Temporal Gauntlet?

The following are **total delivered RMS displacements** relative to the analytical reconstruction at 48 → 768 kHz and 32 significant bits. Each column compares the same accepted historical feature population across candidates. The protected-source column uses surrounding signal history and the common source-band projection. Full-band measurements retain ultrasonic noise up to 384 kHz.

| Quantizer after Standard | Full crossing (fs) | Full crest (ps) | Full maximum-slope (ps) | Protected-source crest (fs) |
|---|---:|---:|---:|---:|
| Flat TPDF | 53.1 | 1.379 | 206 | 25.21 |
| One biquad, strictly rising envelope | 64.3 | 1.482 | 217 | 7.59 |
| **One biquad, ≤1 dB envelope drawdown** | **62.8** | **1.449** | **222** | **5.41** |
| Six-pole strict design, +1 dB budget | 65.7 | 1.624 | 233 | 4.24 |
| Twelve-pole strict design, +2 dB budget | 68.6 | 1.792 | 245 | 0.78 |
| Hump 2 (Rontist), first-derivative objective | 98.4 | 1.135 | 163 | 2.11 |
| Hump 4, second-derivative research control | 179.5 | 1.323 | 131 | 2.03 |

Unquantized Standard's full-band crest displacement on this population was 0.424 attoseconds. At 24 bits the optional biquad moved full-band crest RMS from 0.361 to 0.412 ns and protected-source crest RMS from 6.10 to 1.49 ps. At 44.1 → 705.6 kHz and 32 bits the corresponding changes were 1.501 to 1.577 ps and 27.21 to 5.72 fs. [Matched timing distributions](timing.csv) · [Waveform and pre/post-event measurements](waveform.csv) · [Correspondence failures](correspondence.csv)

The 11 new designs were selected from spectral results before their respective timing runs. All received the historical 141 cases and 76 held-out cases per rate. Two also received the complete 1,647-case schedule. On held-out 768 kHz, 32-bit stimuli, moment predictions ranked crossing, crest and maximum-slope RMS with Spearman correlations of 0.982, 0.864 and 0.855. On a separate 2,048-seed held-out trial, the optional biquad's incremental crest penalty was +0.87 dB, with a paired 95% interval of +0.62 to +1.10 dB. Individual feature loss matters, especially at 24 bits. The held-out full-band 24-bit biquad cohort matched 186 of 228 crest observations, with 37 missing and five wrong-orientation roots. Per-bank and common-population statistics, raw statuses and below-resolution flags are retained. [Held-out ranks](unseen-ranks.csv) · [Paired seed intervals](seed-intervals.csv) · [Timing distributions figure](figures/gauntlet.png) · [Resolution flags](moment-predictions.csv)

## The Cursed Rontist Noise Hump

The derivative-only optimum genuinely puts noise just above the protected band and lets its power fall toward output Nyquist. With 20 dB source suppression, the ideal second-derivative solution peaks just above 24 kHz at +35.34 dB and falls 3 dB by about 28.5 kHz. The finite Hump 4 realization peaks at +23.34 dB near 26.9 kHz. It cuts second-derivative power by 3.97 dB relative to flat TPDF **while suppressing the source band**. On the independent 2,048-seed stimulus the measured maximum-slope RMS fell 4.11 dB (95% interval 3.84–4.38 dB). Crossing RMS rose 9.78 dB. Its noise power after the illustrative 40 kHz low-pass was 16.21 dB higher than flat. The one-biquad candidate reduced that downstream power by 3.03 dB. [Actual optimized ideal spectra and integrated moments](figures/hump-and-moments.png) · [Illustrative nonlinear mixing](nonlinear.csv)

This result overturns a tempting generalization from Lab X. Flat TPDF won on full-band timing among the historical designs. It can be beaten on crest and maximum-slope timing separately. Doing so concentrates noise in a region passed by plausible downstream filters and increases waveform error. Hump 4 remains a research control. Part II carries Hump 2 forward as Rontist. [Effective stored responses](figures/stored-responses.png) · [Timing prediction and native cost](figures/prediction-and-cost.png)

On the matched historical 768 kHz, 32-bit cohort, the two humps have different penalties even when both improve full-band timing. All noise penalties below are power ratios in dB relative to flat TPDF in the same view. LP40 is the common second-order 40 kHz low-pass.

| Profile | Broadband, stored NTF / observed | LP40, stored NTF / observed | Full crest RMS | Full maximum-slope RMS |
|---|---:|---:|---:|---:|
| TPDF | 0 / 0 | 0 / 0 | 1.379 ps | 206 ps |
| Hump 2, order 17 | +3.84 / +3.92 | +7.95 / +8.09 | 1.135 ps | 163 ps |
| Hump 4, order 18 | +9.85 / +10.08 | +16.21 / +16.43 | 1.323 ps | 131 ps |

The first noise entry uses the theoretical stationary moment of the stored bank. The second subtracts the matched flat total-waveform RMS level from the candidate’s measured level. Each comparison uses the archived population for its view. The timing columns use 423 common accepted feature observations per column. Part II tests Rontist on the expanded corpus, where rare, poorly conditioned crests reverse the 24-bit RMS result. [Stored-bank moments](measured-response.csv) · [Historical native results](operating-points.csv) · [Part II paired results](part-ii/rontist-vs-flat.csv)

## Production decision

The following was the recommendation at the end of this stage. [Current four-profile selection](part-ii/implementation/README.md)

The proposed optional bank is **one_relaxed**. The same normalized SOS works for both 16× families. Its measured-coefficient moment powers relative to flat are 1.200, 1.259 and 1.251 (+0.792, +1.000 and +0.974 dB). Its mild ultrasonic rise peaks at +1.97 dB, the largest pole radius is 0.872 and its broad-envelope drawdown is 0.995 dB. Conservative positive-rail reserve rounds up to five output codes. The next strict six-pole finalist buys just 0.19 dB more source suppression. [Bank manifest](manifest.csv) · [State and rail bounds](stability.csv) · [Runtime state traces](ordering-and-states.csv)

| Output and depth | Flat DC–20 kHz (dBFS) | Optional DC–20 kHz (dBFS) | Optional whole source (dBFS) |
|---|---:|---:|---:|
| 705.6 kHz, 24-bit | −156.96 | −171.90 | −170.62 |
| 768 kHz, 24-bit | −157.33 | −172.63 | −170.62 |
| 705.6 kHz, 32-bit | −205.12 | −220.07 | −218.79 |
| 768 kHz, 32-bit | −205.49 | −220.80 | −218.79 |

These are stationary, integrated RMS predictions relative to full-scale peak. At 768 kHz and 32 bits the native multitone medians were −220.92 dBFS audible and −218.73 dBFS source. Warm M1 kernel demand rose from 0.31% to 1.01% of a core. Stream partitioning, independent channel recovery and deliberate overload passed. Integration would still require application-level rail handling, worker scheduling and qualification on the intended playback devices. The results measure numerical fidelity. Audibility and analog DAC behavior were outside this experiment. [Native stationary results](stationary.csv) · [M1 cost](m1-cost.csv) · [Overload results](overload.csv) · [Seven private music excerpt summaries](music.csv)

The original −330 dBFS goal remains available at a price. At 768 kHz the separately targeted strict controls reaching that **across the whole source band** cost about +8.78 dB worst moment at 32 bits and +12.64 dB at 24 bits. The archived retuned inverse-Chebyshev row 39 also lost its spectral advantage to an order-24 witness on both protected bands and all three moments. The search found no dominance witness with row 39’s order cap. Neither this result nor a deep stationary floor supplies a reason to impose that cost on ordinary playback. [Absolute target comparisons](absolute-targets.csv) · [Historical dominance checks](dominance-check.csv)

[Mathematical and measurement methods](METHODS.md) · [Reproduction and raw record guide](REPRODUCE.md) · [Selection checkpoints](PROGRESS.md) · [Budget and marginal cost figure](figures/budget-and-knee.png) · [Measured spectra, echo and order](figures/native-spectra-echo-order.png)

## Part II — The Final Four

TPDF, Gentle, Deep and Rontist (Hump 2) now have matched coverage across 1,647 stimulus/offset combinations per source rate at both depths. Deep measured approximately −330 dBFS of whole-source-band quantizer error in all four configurations. At 768 kHz and 32 bits, historical protected-source crest RMS rose from 13.45 zs before quantization to 16.36 zs with Deep. Full-band crest RMS was 3.801 ps with Deep and 1.379 ps with flat TPDF. Rontist improved complete-corpus full-band maximum-slope RMS at both depths. Its crest advantage held at 32 bits and reversed at 24 bits. Flat TPDF remains the default. [Four-profile report](part-ii/README.md) · [All rates and depths](part-ii/comparison.csv) · [Frozen banks, recurrence and reference vectors](part-ii/implementation/README.md)
