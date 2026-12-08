# Guide to the original Pi filter investigation

**Post-review decision, December 6, 2026.** Use β=36 on one worker, with the directly rounded sum/difference kernel and redundant tile check removed for primary 4×, and the original folded kernel for 2×. The original β=35 experiments below remain the historical baseline. [Final addendum](README.md#post-review-addendum) · [Adversarial review response](review-follow-up/REPORT.md)

Start with the [final report](README.md) and the [six conversion specifications](optimization/SPECIFICATIONS.md).

| Research area | Evidence |
|---|---|
| Window design, frequency bounds, transition errors and pre-echo | [Filter measurements](filter-design/FINDINGS.md) |
| FP64 arithmetic, streaming continuity and output quantization | [Kernel comparisons](convolution/FINDINGS.md) |
| Native Cortex-A72 counters, thermal observations and callback deadlines | [Hardware experiments](pi4-benchmarks/FINDINGS.md) |
| Tested computational ceilings, threading and filter choice | [Operating recommendations](optimization/FINDINGS.md) |

[Original brief](BRIEF.md) · [Status](STATUS.md) · [Experiment log](RESEARCH_LOG.md) · [Decisions](DECISIONS.md) · [Reproduction instructions](REPRODUCE.md)

All prototypes run offline. A filter file stores a causal, symmetric prototype in little-endian binary64 with interpolation gain L. Reports use H/L with the linear delay removed. Frequencies in scripts are in cycles per output sample unless a column gives units.
