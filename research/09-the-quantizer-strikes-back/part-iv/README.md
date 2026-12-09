# Beyond the Guard Band

> **Historical recommendation.** The Reach 400R verification nomination documents the decision at this stage. Lab XI Part II supersedes that selection with TPDF, Gentle, Deep and Rontist. [Final comparison](../../11-the-last-stand-of-noise-shaping/part-ii/README.md) · [Current implementation package](../../11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

**Carry Reach 400R forward alongside the historical inverse-Chebyshev shaper for Attokin formal verification.** At both 16× rates it keeps the historical order and maximum pole radius. It gives up 10.2 dB of predicted audible suppression at 705.6 kHz and 21.4 dB at 768 kHz. In exchange, it lowers noise in every measured interval from 20 to 80 kHz. The measured stationary DC–20 kHz error is still about **−400 dBFS at 32 bits and −352 dBFS at 24 bits**. Keep the historical bank as the qualified production reference until the new candidate has equivalent integration coverage. [Stored banks](finalists.json) · [Consolidated measurements and costs](comparison.csv) · [Part III hardware qualification](../part-iii/README.md)

## What changed in the spectrum

Reach 400R minimizes a weighted sum of broadband power, power after an ensemble of output filters, and expected power below a bandwidth endpoint that extends smoothly beyond 20 kHz. Each is measured relative to the historical bank at the same rate. “400” denotes the 32-bit audible budget. “R” caps the poles at the historical radius. The optimization imposes no horizontal guard ceiling. At 768 kHz the old order-48 control has a 7.93 kHz stretch of nearly flat smoothed gain between 20 and 40 kHz. The historical shaper and Reach 400R both have zero such span at the same 0.3 dB/kHz criterion. The uncertainty width and relative weights are explicit design choices. [Objective definitions](METHODS.md) · [Shoulder measurements at three slope thresholds](shoulders.csv)

![Actual 768 kHz responses, transition zooms, audible zeros, smoothed envelopes and cumulative noise](responses-768000.png)

The table uses **32-bit integrated RMS dBFS**, relative to full-scale peak. The audible column gives the native M1 median of three matched TPDF seeds. All other noise columns integrate the effective stored NTF. Each band is integrated separately. The CSV includes finer bands, both word depths and both rates. [Spectral data](spectral.csv) · [All native measurements](runtime.csv) · [705.6 kHz response panels](responses-705600.png)

| Rate and design | DC–20 kHz measured | 20–30 kHz | 30–40 kHz | 40–50 kHz | 50–60 kHz | 60–80 kHz | Broadband | Peak gain |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 705.6 · Historical 18 | −410.27 | −277.53 | −219.49 | −192.92 | −190.41 | −187.40 | −175.52 | +17.73 dB |
| 705.6 · Reach 400R | −399.85 | −280.91 | −230.92 | −200.89 | −194.85 | −188.71 | −175.62 | +17.90 dB |
| 768 · Historical 19 | −421.35 | −280.66 | −219.63 | −193.72 | −191.60 | −188.59 | −176.28 | +16.90 dB |
| 768 · Part III direct 48 | −494.49 | −209.67 | −210.39 | −190.91 | −190.73 | −187.66 | −175.26 | +17.91 dB |
| 768 · Reach 400R | −400.00 | −288.22 | −231.89 | −202.32 | −197.76 | −192.85 | −176.57 | +17.54 dB |

The 768 kHz comparison with direct order 48 buys **78.55 dB in 20–30 kHz**, **21.50 dB in 30–40 kHz**, and **1.31 dB broadband**. Against historical order 19 the corresponding gains are **7.57, 12.26 and 0.29 dB**. Some energy does move outward. Above 160 kHz the new design is 0.43 dB louder at 768 kHz and 0.17 dB louder at 705.6 kHz. Its peak increases by 0.64 and 0.17 dB respectively. These differences explain why peak gain alone gives a poor account of the change. [All bands and peak gains](spectral.csv) · [Earlier sharp and stronger-guard controls at 768 kHz](controls-768000.png) · [Corresponding 705.6 kHz controls](controls-705600.png)

## Which objective earns its cost?

The following was the recommendation at the end of this stage. [Current four-profile selection](../../11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

| New family | Purpose and outcome |
|---|---|
| Reach 400R | Preferred verification candidate. The historical pole margin costs less than 0.1 dB in the held-out 55 kHz model at either rate compared with the more relaxed Reach 400 fit. |
| Reach 14 | Lower-cost alternative. At 768 kHz it reaches −360.22 dBFS at 32 bits and −311.90 dBFS at 24 bits, with +15.18 dB peak gain and −178.90 dBFS broadband at 32 bits. Carry this family forward if lower noise power and cost take priority over reaching −330 dBFS at 24 bits. |
| Reach 400 | Radius-control experiment. Its poles reach 0.985 at both rates. The R variant achieves nearly the same distribution with the historical radius and a smaller rail reserve. |
| Reach, matched audio | Uses the historical audible budget with a 0.25 dB solver margin. At 768 kHz the 55 kHz model improves by 2.94 dB, but broadband noise rises by 0.54 dB. At 705.6 kHz the same model worsens by 0.13 dB. Historical 18/19 is already a strong choice when its full audio suppression is required. |
| Ensemble 420 | The historical order optimized for two downstream filters and broadband power. At 768 kHz it lowers the 55 kHz model output by 7.71 dB while raising 20–30 kHz noise by 31.70 dB relative to historical order 19. |
| Ensemble 31 | A higher-order start reaches −420.11 dBFS at 768 kHz with +15.71 dB peak gain and −178.77 dBFS broadband. It also reintroduces a shoulder near 20 kHz. It is useful if filtered or total power dominates the specification. |

Simply retuning the conventional cutoff gives another illuminating control. At 768 kHz and the −400 target, shifting its edge from 20 to 23 kHz lowers 20–30 kHz power by about 34 dB, while making the 55 kHz model about 1.1 dB louder. Direct optimization provides additional ways to distribute that energy. The 72-trial search retains the −330 through −450 budgets, failed constraints, and feasible iteration-limited fits. At 768 kHz, the best feasible screened Reach objective at −400 was about 1.14 dB above its idealized weighted-power lower bound. The 420 Ensemble gap was 1.05 dB. The gaps concern different loss functions. [Search results](search.csv) · [Variational bounds](ideal-bounds.csv) · [Finite and ideal spectra](ideal.png)

## What a downstream filter or nonlinearity sees

The 55 kHz third-order low-pass was held out of design. Moving from historical to Reach 400R lowers its output by **3.38 dB at 705.6 kHz and 5.53 dB at 768 kHz**. Equalizing both quantization residuals to the same broadband power still leaves **3.27 and 5.24 dB** of improvement. At 768 kHz the held-out 110 kHz/order-2 and 120 kHz/order-4 models improve by **2.43 and 2.90 dB** in absolute terms. The integrated result depends on which frequencies the downstream filter passes. [Absolute and equal-power comparisons](downstream.csv) · [705.6 kHz density and filtered spectra](density-705600.png)

![Absolute predicted and measured noise density and two held-out filtered spectra](density-768000.png)

On the matched multitone at 768 kHz/32 bits, the modeled audible signal/noise intermodulation term falls from **−306.2 to −316.1 dBFS**. Normalizing total noise first retains a **9.6 dB** reduction. The DC-inclusive noise/noise term changes by only **0.1 dB** at equal total power. At 24 bits the absolute signal/noise terms are approximately −258.3 and −268.1 dBFS. The wider-band Ensemble 31 actually worsens 32-bit equal-power signal/noise mixing to −282.4 dBFS despite its excellent linear-filter scores. In this model an upper-audio tone can mix neighboring ultrasonic noise down into the measurement band. Moving that noise farther away has a measurable mechanism here. No analog DAC or audibility inference follows from these absolute digital levels. [Per-seed polynomial components, including AC-only results](nonlinear.csv)

## Numerical margin and implementation cost

Reach 400R's pole-radius maxima are 0.970439 and 0.974493 at 705.6 and 768 kHz, respectively. Its certified **positive rail reserves are 42.46 and 35.45 LSBs** when rounded upward to 0.01 LSB. The historical reserves are 53.29 and 50.53 LSBs on the same convention. All twelve shortlisted rate-specific banks passed the prior finite-precision state certificate and interval peak check. Each basic overload test reset the affected lane and preserved every code on the other lane. The 65-digit response check, section bounds and actual runtime errors are archived separately. [Certificates](certificates.csv) · [Per-section bounds](section-bounds.csv) · [Reset tests](overload.csv)

At 768 kHz/32 bits Reach 400R measured **1.95% of one M1 core** in short, unpaced stereo kernel runs, versus **1.93%** for historical order 19. At 705.6 kHz the figures were **1.82% and 1.81%**. The Pi had an active PCM stream. Using the existing paced Cortex-A72 measurements for the same section counts gives **11.8% and 13.6%** at 705.6 and 768 kHz/32 bits, respectively. These are estimates for the new coefficients. The physical Part III pipeline costs remain the playback reference. No new playback or endurance trial was run. [M1 timings](m1-cost.csv) · [Pi estimates and calibration residuals](comparison.csv) · [Historical Pi benchmarks](../part-iii/worker.csv)

The private post-PEQ excerpt measured −400.34 dBFS at 32 bits at both rates with Reach 400R. The 24-bit excerpts measured −352.19 and −352.10 dBFS. The three-seed multitone intervals at 768 kHz were −400.59 to −399.50 and −352.09 to −351.66 dBFS. A target on modeled stationary power is an operating point; a finite noisy record can fall on either side of it. The next formal verification should cover the exact archived 400R banks, the two rail directions, section arithmetic and integrated Attokin reset/transition behavior, with historical 18/19 as the paired control. Retain the aggressive order-48 bank for maximum-suppression research. [Measurement protocols](METHODS.md) · [Reproduction and archive index](REPRODUCE.md)
