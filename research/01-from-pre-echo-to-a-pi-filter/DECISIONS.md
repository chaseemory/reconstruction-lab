# Decisions

**Post-review decision, December 6, 2026.** Use β=36 on one worker, with the directly rounded sum/difference kernel and redundant tile check removed for primary 4×, and the original folded kernel for 2×. The original β=35 experiments below remain the historical baseline. [Final addendum](README.md#post-review-addendum) · [Adversarial review response](review-follow-up/REPORT.md)

- Use stereo frames throughout. Report one-core equivalents for CPU and elapsed wall time for deadlines.
- Use 128 output frames as the primary benchmark. Larger input blocks can test coefficient reuse, but are a different deadline model.
- Keep the causal center at an integer multiple of L for the specialized copy branch. Design gain is unity on this branch. Other branches initially use the unnormalized sampled sinc.

- Use the outside-in order. It moves the significant center products to the end of the sum and permits exact mirrored coefficients to be shared across phases. On the Pi, its four-instant rotating-register kernel took 194 µs at 16,385 taps / 4× versus 205 µs before register reuse. At 2×, the corresponding figures were 293 and 401 µs per 64 input frames. Both pairs are median two-thread block times from repeat trials.
- Choose beta 35 for the final measurements. At 4,097 taps, beta 31 measured 286.4 dB, beta 35 measured 320.4 dB, and beta 38 measured 328.7 dB with successively wider guards. By beta 38 the local ideal response at the worst stop extremum was only about 1.5e-19, so the binary64 coefficients set the observed limit.
- Report scheduler excursions under both callback and device-queue assumptions. A short throughput trial can pass while a two-period startup reserve fails in a longer run.
- Keep β=36 as a mathematical alternative at the same guard. It improves the primary continuous-band stopbound by 6.46 dB. β=35 produced 11.70 dB less integrated projected-pulse error and 5.84 dB less projected-trumpet error. Archived both coefficient files and numerical comparisons.
- Retain compacted input history. Mirroring improved the 16,385-tap single-worker kernel about 2.2% and doubled history storage. Keep the measured layout in proposed timing budgets.
- Select a single worker for the six starting profiles. At equal 16,385-tap length, the five-minute primary trial used 0.568 cores and needed a maximum 3.581 ms of reserve, versus 0.614 cores and 5.276 ms on the two-worker absolute-clock repeat. The first two-worker run exceeded 20 ms. The conclusion about startup is conditional on the observed workload and queue model.
- Keep 8,193 taps on one worker as the higher-margin primary option. The 32,769-tap two-worker filter adds 67.38 Hz of preserved bandwidth over the baseline and doubles its intrinsic delay. It passed a full 20 ms queue in the observed long trial but missed the modeled startup reserve in three episodes. Mark it conditional on prefill and a hardware-clock test.
