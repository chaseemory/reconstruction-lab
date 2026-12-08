# Research index

The first collection follows one interpolation design from coefficient generation through delivered device samples. For the historical design choice, read the final report’s post-review addendum alongside the rebuttal. For coefficient selection today, start with the canonical kernel study.

| Research question | Findings | Data and methods |
|---|---|---|
| How much transient timing error can FP64 arithmetic remove? | [Waveform, derivatives and continuous-time feature displacement](oversampling/arithmetic_vi/README.md) | [Correctly rounded controls](oversampling/arithmetic_vi/comparison.csv) · [M1 accuracy/cost frontier](oversampling/arithmetic_vi/pareto.csv) · [Reproduction](oversampling/arithmetic_vi/REPRODUCE.md) |
| How much bandwidth fits in 50–85% of a single Pi 4 core at stereo 768 kHz? | [Certified higher-bandwidth profiles](oversampling/pi4_bandwidth/README.md) | [Native block traces](oversampling/pi4_bandwidth/results/) · [Per-stage numerical errors](oversampling/pi4_bandwidth/stage-comparison.csv) · [Reproduction](oversampling/pi4_bandwidth/REPRODUCE.md) |
| How short can a filter be and still reach FP64-limited accuracy? | [Minimum cost, measured accuracy and Pi viability](oversampling/minimum_cost/README.md) | [Frontier](oversampling/minimum_cost/frontier.csv) · [Four-factor comparison](oversampling/minimum_cost/comparison.csv) · [Reproduction](oversampling/minimum_cost/REPRODUCE.md) |
| Which window, length and guard preserve the wanted band? | [Filter design](oversampling/phase1_filter_design/FINDINGS.md) | [Design sweep](oversampling/phase1_filter_design/window_sweep.csv) · [Continuous bounds](oversampling/phase1_filter_design/continuous_bounds.csv) |
| Where does broadband pulse error occur before and after a transient? | [Broadband pre-echo](oversampling/FINAL_REPORT.md#broadband-pre-echo) · [Review of stimulus dependence](oversampling/OPUS_REBUTTAL.md) | [Temporal probe](oversampling/phase1_filter_design/temporal.py) · [Pulse measurements](oversampling/phase1_filter_design/temporal.json) |
| How do summation order, coefficient packing, and 24-bit output change the residual? | [Convolution and numerical accuracy](oversampling/phase2_convolution/FINDINGS.md) · [Independent review](oversampling/OPUS_REVIEW.md) | [Kernel sources](oversampling/phase2_convolution/src/) · [Independent experiments](oversampling/opus_review/README.md) · [Rebuttal experiments](oversampling/rebuttal/README.md) |
| How much FIR and PEQ work fits on a Cortex-A72? | [Pi 4 benchmarks](oversampling/phase3_pi4_benchmarks/FINDINGS.md) · [Post-review measurements](oversampling/OPUS_REBUTTAL.md) | [Archived cohorts and patches](oversampling/phase3_pi4_benchmarks/revisions/README.md) · [Final five-minute measurements](oversampling/rebuttal/pi-tile-paced.csv) |
| Which bandwidth and cost tradeoffs drove the original recommendation? | [Optimization findings](oversampling/phase4_optimization/FINDINGS.md) · [Filter specifications](oversampling/phase4_optimization/SPECIFICATIONS.md) | [Measured tradeoffs](oversampling/phase4_optimization/joint-frontier.csv) |
| How long a direct FIR can Apple Silicon sustain, and which arithmetic does it use? | [M1 throughput](oversampling/apple_M1.md) · [AMX, NEON and numerical accuracy](oversampling/apple_M1_AMX.md) | [M1 reproduction](oversampling/apple_m1_16x/README.md) · [Arithmetic and profiling controls](oversampling/apple_m1_16x/amx/README.md) |
| Does extra filter length improve between-sample transient timing? | [Transient reconstruction](oversampling/TRANSIENT_RECONSTRUCTION.md) | [Analytical stimuli and timing validation](oversampling/transient_reconstruction/README.md) · [Paired results](oversampling/transient_reconstruction/paired.csv) |
| Can lower factors share a coefficient bank? | [Canonical kernel and exceptions](oversampling/CANONICAL_KERNEL_REUSE.md) | [Methods](oversampling/canonical_reuse/README.md) · [Consolidated comparison](oversampling/canonical_reuse/comparison.csv) · [Coefficient catalog](../coefficients/README.md) |
| How much oversampling headroom did music need? | [Clipping and headroom](oversampling/CLIPPING_HEADROOM_FOLLOWUP.md) | [Whole-track method and results](oversampling/headroom_followup/README.md) · [Limiter experiment](oversampling/headroom_followup/LIMITER.md) |

The [brief](oversampling/BRIEF.md), [research log](oversampling/RESEARCH_LOG.md), and [decision history](oversampling/DECISIONS.md) preserve the original questions and sequence of experiments.

## Adding a study

Use a sibling directory such as `research/<study-name>/` for an independent investigation. Keep the report, runnable methods, data, figures, and notes together. Record the coefficient hash, input and output rates, precision, reference construction, and hardware wherever those affect the comparison. Link to shared banks and earlier methods by path. Add a row here so the next reader can find the result from its research question.

For a correction, identify the earlier claim and the measurements that changed it. Keeping both reports made it possible to distinguish the Pi kernel speedup from the change in the queue model.
