# Status

**Post-review decision, December 6, 2026.** Use β=36 on one worker, with the directly rounded sum/difference kernel and redundant tile check removed for primary 4×, and the original folded kernel for 2×. The original β=35 experiments below remain the historical baseline. [Final addendum](FINAL_REPORT.md#post-review-addendum) · [Adversarial review response](OPUS_REBUTTAL.md)

All four research phases are complete. The [final report](FINAL_REPORT.md) gives the primary recommendation. The [conversion tables](phase4_optimization/SPECIFICATIONS.md) give all six supported rate pairs, single- and two-worker costs, filter coefficients, transition errors and numerical measurements.

The original 48→192 kHz baseline used the 16,385-tap β=35 centered FIR on one worker. In 450,000 physical-Pi blocks it retained a 0.419 ms margin against the continuously applied 4 ms stress reserve. At 8,193 taps the corresponding margin was 1.218 ms. At 32,769 taps on two workers the five-minute trial met 20 ms, but exceeded 4 ms. An earlier 16,385-tap two-worker trial also exceeded 20 ms. Timing depends on scheduling, prefill and service load. The exact shipping ceiling requires an integrated HAT playback test, as described in the [joint findings](phase4_optimization/FINDINGS.md).

The 17 manifest coefficient files, 2 mathematical controls, native binaries, source revisions, raw counters, five five-minute runs, four complete block traces and reproduction instructions are in this directory. The production installation was left in its existing state. [Final playback and scheduling snapshot](phase3_pi4_benchmarks/end-state.txt)
