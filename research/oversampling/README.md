# Integer interpolation research

**Post-review decision, December 6, 2026.** Use β=36 on one worker, with the directly rounded sum/difference kernel and redundant tile check removed for primary 4×, and the original folded kernel for 2×. The original β=35 experiments below remain the historical baseline. [Final addendum](FINAL_REPORT.md#post-review-addendum) · [Adversarial review response](OPUS_REBUTTAL.md)

Start with the [final report](FINAL_REPORT.md) and the [six conversion specifications](phase4_optimization/SPECIFICATIONS.md).

| Research area | Evidence |
|---|---|
| What reaches PCM when conventional DAC models, SoX VHQ and Standard reconstruct the same music? | [Ordinary Decibels](ordinary_decibels/README.md) · [Measured comparison](ordinary_decibels/comparison.csv) |
| What precision and M1 CPU time take transient timing beyond binary64? | [Exact mixed-width convolution, numerical limits and buffered playback](beyond_binary64/README.md) |
| Can FP64 arithmetic improve crest, crossing and slope timing? | [Matched controls, M1 cost and the conditioning limit](arithmetic_vi/README.md) |
| Single-core stereo 48 → 768 kHz at higher preserved bandwidths | [−330 dB families, timing tails and validated operating points](pi4_bandwidth/README.md) |
| Minimum filter cost at FP64 accuracy and measured 8×/16× Pi headroom | [Minimum-cost interpolation study](minimum_cost/README.md) · [Coefficient banks](minimum_cost/banks/) |
| Window design, frequency bounds, transition errors and pre-echo | [Filter measurements](phase1_filter_design/FINDINGS.md) |
| FP64 arithmetic, streaming continuity and output quantization | [Kernel comparisons](phase2_convolution/FINDINGS.md) |
| Native Cortex-A72 counters, thermal observations and callback deadlines | [Hardware experiments](phase3_pi4_benchmarks/FINDINGS.md) |
| Tested computational ceilings, threading and filter choice | [Operating recommendations](phase4_optimization/FINDINGS.md) |

[Original brief](BRIEF.md) · [Status](STATUS.md) · [Experiment log](RESEARCH_LOG.md) · [Decisions](DECISIONS.md) · [Reproduction instructions](REPRODUCE.md)

All prototypes run offline. A filter file stores a causal, symmetric prototype in little-endian binary64 with interpolation gain L. Reports use H/L with the linear delay removed. Frequencies in scripts are in cycles per output sample unless a column gives units.
