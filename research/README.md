# Research index

The folders follow the chapters in the [main README](../README.md). Each chapter opens with its report and keeps its experiments, data and figures together.

Attokin is the intended shared DSP library for these algorithms. TPDF is the default at both depths. Gentle provides optional source protection. Deep and Rontist are experimental implementation modes. [Candidate glossary and coefficient provenance](../references/QUANTIZER-PROFILES.md) · [Four-profile implementation package](11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md)

| Chapter | Report | Reproduce |
|---|---|---|
| 1 | [From pre-echo to a filter the Pi could run](01-from-pre-echo-to-a-pi-filter/README.md) | [Guide](01-from-pre-echo-to-a-pi-filter/REPRODUCE.md) |
| 2 | [What a million taps actually bought](02-what-a-million-taps-bought/README.md) | [Guide](02-what-a-million-taps-bought/REPRODUCE.md) |
| 3 | [One prototype for 2×, 4×, 8× and 16×](03-one-prototype-for-2x-4x-8x-and-16x/README.md) | [Guide](03-one-prototype-for-2x-4x-8x-and-16x/REPRODUCE.md) |
| 4 | [The shortest filter that makes FP64 the bottleneck](04-shortest-fp64-limited-filter/README.md) | [Guide](04-shortest-fp64-limited-filter/REPRODUCE.md) |
| 5 | [How much bandwidth fits on one Pi 4 core?](05-bandwidth-on-one-pi4-core/README.md) | [Guide](05-bandwidth-on-one-pi4-core/REPRODUCE.md) |
| 6 | [Why accurate samples can still shift a transient](06-why-accurate-samples-can-shift-a-transient/README.md) | [Guide](06-why-accurate-samples-can-shift-a-transient/REPRODUCE.md) |
| 7 | [Beyond Binary64](07-beyond-binary64/README.md) | [Guide](07-beyond-binary64/REPRODUCE.md) |
| 8 | [Ordinary Decibels](08-ordinary-decibels/README.md) | [Guide](08-ordinary-decibels/REPRODUCE.md) |
| 9 | [The Quantizer Strikes Back](09-the-quantizer-strikes-back/README.md) | [Guide](09-the-quantizer-strikes-back/REPRODUCE.md) |
| 10 | [The Temporal Gauntlet](10-the-temporal-gauntlet/README.md) | [Guide](10-the-temporal-gauntlet/REPRODUCE.md) |
| 11 | [The Last Stand of Noise Shaping](11-the-last-stand-of-noise-shaping/README.md) | [Guide](11-the-last-stand-of-noise-shaping/REPRODUCE.md) |
| 11, Part II | [The Final Four](11-the-last-stand-of-noise-shaping/part-ii/README.md) | [Guide](11-the-last-stand-of-noise-shaping/part-ii/REPRODUCE.md) · [Four-profile implementation reference](11-the-last-stand-of-noise-shaping/part-ii/implementation/README.md) |
| Closing study | [What actually reaches the DAC?](what-actually-reaches-the-dac/README.md) | [Guide](what-actually-reaches-the-dac/REPRODUCE.md) |

The closing study folder contains the whole-recording headroom and limiter experiments. The final PCM comparisons in the closing section draw on [Lab VII’s paired dither results](07-beyond-binary64/dither-summary.csv) and [Lab VIII’s analytical and music comparisons](08-ordinary-decibels/README.md#what-reaches-the-delivered-pcm).

## Find a measurement

| Research question | Findings | Data and methods |
|---|---|---|
| What temporal cost buys useful source-band noise suppression? | [The Last Stand of Noise Shaping](11-the-last-stand-of-noise-shaping/README.md) | [Verified budget endpoints](11-the-last-stand-of-noise-shaping/pooled-budgets.csv) · [Paired Gauntlet results](11-the-last-stand-of-noise-shaping/timing.csv) · [Methods](11-the-last-stand-of-noise-shaping/METHODS.md) |
| How much of Standard’s transient timing survives 24- and 32-bit PCM at 16×? | [The Temporal Gauntlet](10-the-temporal-gauntlet/README.md) | [Matched timing](10-the-temporal-gauntlet/timing-summary.csv) · [Stage crossover](10-the-temporal-gauntlet/stage-crossover.csv) · [Projection and root validation](10-the-temporal-gauntlet/METHODS.md) |
| How accurately can shaped 24/32-bit PCM preserve the audible band after PEQ? | [The Quantizer Strikes Back](09-the-quantizer-strikes-back/README.md) | [Gain and cost](09-the-quantizer-strikes-back/operating-points.csv) · [DC and overload](09-the-quantizer-strikes-back/METHODS.md) · [Measured music](09-the-quantizer-strikes-back/music.csv) · [Physical Pi and SMSL](09-the-quantizer-strikes-back/pi4/README.md) |
| How do conventional DAC filters and actual SoX compare with Standard on transients, music and delivered PCM? | [Ordinary Decibels](08-ordinary-decibels/README.md) | [Manufacturer survey](08-ordinary-decibels/SURVEY.md) · [Comparison](08-ordinary-decibels/comparison.csv) · [Reproduction](08-ordinary-decibels/REPRODUCE.md) |
| How accurately can integer and extended floating-point convolution reconstruct transients? | [Beyond Binary64](07-beyond-binary64/README.md) | [Consolidated numerical comparison](07-beyond-binary64/architecture-comparison.csv) · [M1 streaming trials](07-beyond-binary64/reservoir.csv) · [Reproduction](07-beyond-binary64/REPRODUCE.md) |
| How much transient timing error can FP64 arithmetic remove? | [Waveform, derivatives and continuous-time feature displacement](06-why-accurate-samples-can-shift-a-transient/README.md) | [Correctly rounded controls](06-why-accurate-samples-can-shift-a-transient/comparison.csv) · [M1 accuracy/cost frontier](06-why-accurate-samples-can-shift-a-transient/pareto.csv) · [Reproduction](06-why-accurate-samples-can-shift-a-transient/REPRODUCE.md) |
| How much bandwidth fits in 50–85% of a single Pi 4 core at stereo 768 kHz? | [Certified higher-bandwidth profiles](05-bandwidth-on-one-pi4-core/README.md) | [Native block traces](05-bandwidth-on-one-pi4-core/results/) · [Per-stage numerical errors](05-bandwidth-on-one-pi4-core/stage-comparison.csv) · [Reproduction](05-bandwidth-on-one-pi4-core/REPRODUCE.md) |
| How short can a filter be and still reach FP64-limited accuracy? | [Minimum cost, measured accuracy and Pi viability](04-shortest-fp64-limited-filter/README.md) | [Frontier](04-shortest-fp64-limited-filter/frontier.csv) · [Four-factor comparison](04-shortest-fp64-limited-filter/comparison.csv) · [Reproduction](04-shortest-fp64-limited-filter/REPRODUCE.md) |
| Which window, length and guard preserve the wanted band? | [Filter design](01-from-pre-echo-to-a-pi-filter/filter-design/FINDINGS.md) | [Design sweep](01-from-pre-echo-to-a-pi-filter/filter-design/window_sweep.csv) · [Continuous bounds](01-from-pre-echo-to-a-pi-filter/filter-design/continuous_bounds.csv) |
| Where does broadband pulse error occur before and after a transient? | [Broadband pre-echo](01-from-pre-echo-to-a-pi-filter/README.md#broadband-pre-echo) · [Review of stimulus dependence](01-from-pre-echo-to-a-pi-filter/review-follow-up/REPORT.md) | [Temporal probe](01-from-pre-echo-to-a-pi-filter/filter-design/temporal.py) · [Pulse measurements](01-from-pre-echo-to-a-pi-filter/filter-design/temporal.json) |
| How do summation order, coefficient packing, and 24-bit output change the residual? | [Convolution and numerical accuracy](01-from-pre-echo-to-a-pi-filter/convolution/FINDINGS.md) · [Independent review](01-from-pre-echo-to-a-pi-filter/independent-review/REPORT.md) | [Kernel sources](01-from-pre-echo-to-a-pi-filter/convolution/src/) · [Independent experiments](01-from-pre-echo-to-a-pi-filter/independent-review/README.md) · [Rebuttal experiments](01-from-pre-echo-to-a-pi-filter/review-follow-up/README.md) |
| How much FIR and PEQ work fits on a Cortex-A72? | [Pi 4 benchmarks](01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/FINDINGS.md) · [Post-review measurements](01-from-pre-echo-to-a-pi-filter/review-follow-up/REPORT.md) | [Archived cohorts and patches](01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/revisions/README.md) · [Final five-minute measurements](01-from-pre-echo-to-a-pi-filter/review-follow-up/pi-tile-paced.csv) |
| Which bandwidth and cost tradeoffs drove the original recommendation? | [Optimization findings](01-from-pre-echo-to-a-pi-filter/optimization/FINDINGS.md) · [Filter specifications](01-from-pre-echo-to-a-pi-filter/optimization/SPECIFICATIONS.md) | [Measured tradeoffs](01-from-pre-echo-to-a-pi-filter/optimization/joint-frontier.csv) |
| How long a direct FIR can Apple Silicon sustain, and which arithmetic does it use? | [M1 throughput](01-from-pre-echo-to-a-pi-filter/apple-silicon/REPORT.md) · [AMX, NEON and numerical accuracy](01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/REPORT.md) | [M1 reproduction](01-from-pre-echo-to-a-pi-filter/apple-silicon/README.md) · [Arithmetic and profiling controls](01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/README.md) |
| Does extra filter length improve between-sample transient timing? | [Transient reconstruction](02-what-a-million-taps-bought/README.md) | [Analytical stimuli and timing validation](02-what-a-million-taps-bought/REPRODUCE.md) · [Paired results](02-what-a-million-taps-bought/paired.csv) |
| Can lower factors share a coefficient bank? | [Canonical kernel and exceptions](03-one-prototype-for-2x-4x-8x-and-16x/README.md) | [Methods](03-one-prototype-for-2x-4x-8x-and-16x/REPRODUCE.md) · [Consolidated comparison](03-one-prototype-for-2x-4x-8x-and-16x/comparison.csv) · [Coefficient catalog](../coefficients/README.md) |
| How much oversampling headroom did music need? | [Clipping and headroom](what-actually-reaches-the-dac/README.md) | [Whole-track method and results](what-actually-reaches-the-dac/REPRODUCE.md) · [Limiter experiment](what-actually-reaches-the-dac/LIMITER.md) |

The [brief](01-from-pre-echo-to-a-pi-filter/BRIEF.md), [research log](01-from-pre-echo-to-a-pi-filter/RESEARCH_LOG.md), and [decision history](01-from-pre-echo-to-a-pi-filter/DECISIONS.md) preserve the original questions and sequence of experiments.

## Adding a study

For the next README chapter, use the next two-digit number and a short descriptive name under `research/`. Place its main report in `README.md` and its replay instructions in `REPRODUCE.md`. Keep the report, runnable methods, data, figures, and notes together. Record the coefficient hash, input and output rates, precision, reference construction, and hardware wherever those affect the comparison. Link to shared banks and earlier methods by path. Add a row here so the next reader can find the result from its research question.

For a correction, identify the earlier claim and the measurements that changed it. Keeping both reports made it possible to distinguish the Pi kernel speedup from the change in the queue model.
