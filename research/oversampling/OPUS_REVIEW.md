# Independent adversarial review: integer oversampling research

Reviewer: Claude Opus 5.5, 2026-12-06. Subject: everything under `research/oversampling/` at the state of the 2026-12-06 handoff (base revision 4fbdee3), plus the production paths the integration would touch. Review experiments, scripts and raw outputs are in [`opus_review/`](opus_review/README.md). No original research artifact or production file was modified. No Pi access was used, so every native timing figure below is the research's own measurement, re-analysed from its archived traces.

## 1. Executive assessment

**The research is mathematically correct and ready to inform a production implementation. The two corrections below change its reasoning, not the recommended architecture.** I found no correctness defect in the filter mathematics, the coefficient files, the recommended kernel or the queue reconstruction. Every headline frequency-domain number I re-derived with independent code and arithmetic reproduced to the stated precision. The recommended operating point (16,385-tap Nyquist-centered Kaiser windowed sinc, exact copy phase, outside-in FP64 accumulation, four-instant rotating stereo NEON kernel, one worker) is sound and well supported.

The corrections:

1. **The stated reason for choosing β=35 over β=36 does not hold up.** The 11.70 dB "projected pulse" advantage comes mostly from the particular round-to-nearest pattern of the stored file. Across 40 equally valid roundings, the median β=35 advantage is 3.3 dB, with a 6.3–6.6 dB standard deviation per β. The peak pre/post-echo medians differ by 0.5 dB. Both quantities are 25–60 dB below the realized FP64 arithmetic error. β=36's +6.5 dB stopband advantage, in contrast, held for every rounding tested. Under the brief's hierarchy, β=36 is the better choice, or at least an equally valid one. The choice has no audible or output-format consequence.
2. **The 15–16.5 dB windowed-sinc pre-echo advantage over equiripple depends on the probe.** The probe has no content above 18.5 kHz at −140 dB, and the pass edge is 21.1 kHz. The advantage shrinks to 11–13 dB for a stimulus flat to the edge and to about 0 dB for content at 98% of the pass edge. The hypothesis holds in the qualitative sense: Kaiser error is concentrated near the band edge. The single quoted number overstates its generality.

Benchmark interpretation needs a correction as well. The "4 ms startup reserve" criterion is applied to every block of the five-minute runs. Production Contour actually runs with a ~20 ms steady-state queue after a 4 ms start threshold (`crates/contourd/src/linux_audio.rs:70–83`). The four-millisecond late-block counts therefore overstate steady-state risk and do not model the real startup transient. The single-worker recommendation still stands. The archived traces support it more directly than the report states: work spikes longer than 1 ms occurred only in two-worker runs.

I found one material missed optimization. Accumulating the **sum and difference** of the two mirrored 4× phases removes one of six FP64 vector operations per tap pair and instant. It leaves the effective stopband within 0.013 dB, keeps exhaustive runtime error and coherent images at the same level, and ran 32% faster on the M1. It needs a Pi measurement before adoption.

Three items must be decided before production code is written: post-interpolation metering and clipping, the exact-PCM dither exception, and the start threshold for oversampled streams. The research names the first two but leaves them open. The integrated HAT qualification the research itself calls outstanding remains a shipping prerequisite.

## 2. Findings by severity

Severity scale: **Critical**, a correctness defect that invalidates a recommendation. **Material**, a flaw in evidence or reasoning that changes a stated conclusion or its justification. **Blocker**, which must be resolved in the production design. **Improvement**, which is recommended and has quantified benefit. **Optional**, future work.

### 2.1 Critical correctness defects

**None found.** Checked: coefficient generation and files, windowed-sinc formulation, structural zeros, polyphase indexing, mirrored-phase coefficient exchange, half-phase folding, the copy branch, partial-tile handling, history management, the 2× subset relation, the response enclosures, the transition-region metrics and the queue reconstruction. Section 3 gives the evidence.

### 2.2 Material research and methodological problems

#### M1. The β=35 selection rests on rounding noise, and the stopband is window-limited rather than rounding-limited

- **Evidence:** `phase4_optimization/FINDINGS.md` ("Choose β=35 for the lower integrated and temporal residual…"), `DECISIONS.md`, `FINAL_REPORT.md` (β paragraph). Review data: [`e4b_rtn_ensemble.json`](opus_review/e4b_rtn_ensemble.json), [`e2_response.jsonl`](opus_review/e2_response.jsonl), [`e2b_peak_refine.json`](opus_review/e2b_peak_refine.json), [`e5_runtime.json`](opus_review/e5_runtime.json).
- **Issue.** The selection compares one stored binary64 rounding per β. At −330 to −345 dB, the projected residual energy is dominated by the pattern of coefficient rounding errors, which is effectively random. I regenerated the 16,385-tap 4× prototype 40 times per β with β perturbed by up to ±1e−4. That perturbation changes the mathematical response by about 1e−21, which is negligible, but it reshuffles every tap's round-to-nearest result. Each draw is as legitimate as the archived file.

  | 40 RTN draws, 16,385 taps, 11.5-bin guard | β=35 | β=36 |
  |---|---:|---:|
  | Projected-pulse residual energy, stored file | −342.5 dB | −330.8 dB |
  | … median of draws (min…max, SD) | −336.4 (−348.6…−326.1, 6.3) | −333.1 (−351.5…−325.0, 6.6) |
  | Peak pre/post outside the pulse, median of draws | −357.2 dB | −356.7 dB |
  | Stopband attenuation, stored file (2²⁰-point grid) | 320.14 dB | 326.57 dB |
  | … median of draws (min…max), same grid | 320.97 (319.18…321.85) | 327.56 (323.25…329.93) |
  | Unrounded (exact-window) filter stopband | 321.76 dB | 330.32 dB |

  The stored β=35 file sits at the 22nd percentile of its own ensemble for residual energy, and the stored β=36 file at the 57th. The reported 11.70 dB difference shrinks to about 3 dB in the medians, well inside the spread. The peak-echo metric shows no difference. The worst β=36 stopband draw, 323.3 dB, beats the best β=35 draw, 321.9 dB. The stopband advantage is therefore robust, and the temporal advantage is mostly an accident of rounding. I did not re-run the trumpet (5.84 dB) and noise (4.17 dB) projected comparisons. They measure the same rounding-dominated quantity at −330 dB and should be presumed equally fragile.

  The realized output makes the comparison moot. The exhaustive runtime arithmetic error of the recommended kernel peaks at 2.4e−16 (−312 dB) on noise and 1.5e−15 (−296 dB) on adversarial input. That is 25–60 dB above the coefficient-domain temporal residuals being compared.

  A related mischaracterization: `FINAL_REPORT.md` says β=35 with an 11.5-bin guard sits "near the measured arithmetic floor." It does not. The unrounded β=35 filter is already at 321.74–321.76 dB at all three lengths, so the worst point is the window's own skirt at the guard edge (0.12570 cycles/sample). Rounding costs only about 1.6 dB. The rounding-only response peaks at 2.93e−17 (330.7 dB) at 16,385 taps. β=36's worst point lies deep in the stopband (0.3255 cycles/sample), where rounding dominates. About 6–9 dB of stopband was available at zero cost. The rounding-only floor also rises with length: 332.4, 330.7 and 327.0 dB at 8,193, 16,385 and 32,769 taps.
- **Impact.** No audible or output-format consequence. It inverts the brief's stated hierarchy, which ranks stopband attenuation (priority 3) above further temporal-error reduction (priority 4), on the basis of noise.
- **Correction.** Replace the temporal rationale. Either adopt β=36 for the six conversions, with the same edges, cost and kernel (the fixed-guard bounds in `phase1_filter_design/fixed_guard.csv` show β=36 improving every 4× and 2× length by 3.1–6.5 dB), or state plainly that the two are equivalent for any realized output and keep β=35. Do not use sub-arithmetic-floor residuals of a single rounding to rank designs. If β=36 is adopted, generate and archive its rounding tail and the two 2× subsets, and re-run `enclose.py` on each file shipped.
- **Confidence:** high.

#### M2. The windowed-sinc versus equiripple pre-echo advantage depends on the stimulus, and the report quotes the most favourable case

- **Evidence:** `FINAL_REPORT.md` ("Broadband pre-echo"), `phase1_filter_design/temporal.py`, `temporal.json`. Review data: [`e4_temporal.json`](opus_review/e4_temporal.json).
- **Issue.** The 27-tap, 140 dB Chebyshev probe at 96 kHz falls below −140 dB above **18.51 kHz**. The matched controls' pass edge is **21.12 kHz**. The Kaiser error is smallest at low frequencies and rises to equal the equiripple peak exactly at the edge. Its error is 5.6–6.5× smaller at a quarter of the edge and equal at the edge. The probe therefore samples only the region where Kaiser is best. Reproducing the matched pairs exactly and varying only the stimulus:

  | Kaiser advantage, peak outside pulse (energy) | remez-85 vs Kaiser-105 | remez-141 vs Kaiser-165 |
  |---|---:|---:|
  | Research probe (Chebyshev 140 dB) | 14.8 dB (14.9) | 16.5 dB (16.7) |
  | Flat spectrum to pass edge | 10.7 (8.7) | 12.9 (8.7) |
  | Pink to pass edge | 12.8 (14.2) | 15.0 (15.4) |
  | Gaussian burst at 80% of edge (16.9 kHz) | 10.0 (9.2) | 7.6 (7.8) |
  | … at 90% (19.0 kHz) | 5.4 (5.6) | 3.8 (3.8) |
  | … at 98% (20.7 kHz) | 0.1 (0.8) | −0.2 (0.4) |

  The research's own `temporal.json` already contains the flat-pass rows, which show the smaller advantage, and an equal-length Kaiser with 14× worse ripple that produces the *same* probe pre-echo (−155.6 dB). Peak ripple is therefore not merely an imperfect proxy for this probe. It is irrelevant to it. The Kaiser residual is also temporally longer in most cases (95%-energy radius 1.53 vs 1.10 ms flat).
- **Correction.** Restate the result as "Kaiser error is concentrated near the band edge. For program material with little energy in the top ~10% of the passband, broadband echo is 10–16 dB lower than an equiripple filter of equal peak ripple. The advantage vanishes for content at the edge." Quote the flat-spectrum figure alongside the probe figure. The conclusion does not affect the production choice, since equiripple designs were never candidates.
- **Confidence:** high.

#### M3. The deadline model does not represent Contour's ALSA behaviour, so "4 ms" excursions are misread

- **Evidence:** `phase2_convolution/src/main.rs` (release and lag model), `phase3_pi4_benchmarks/FINDINGS.md`, `phase4_optimization/FINDINGS.md`, `crates/contourd/src/linux_audio.rs:70–83`. Review data: [`e7_traces.json`](opus_review/e7_traces.json).
- **Issue.** The harness releases each 128-frame block only after the simulated device has consumed the containing 384-frame period. A block's lag is measured against its nominal play time with zero prefill. The model therefore has a **structural floor of about 2 ms** (median lag 1.83–2.22 ms in all four traces), so the "4 ms" criterion allows only about 2 ms for computation and jitter on every one of 450,000 blocks. Production differs in two ways:
  - **Steady state.** The buffer is `max(rate/50, period) + period` = 4,224 frames (22 ms) at 192 kHz. The worker writes whenever 128 frames are free, so the queue stays near 20 ms (PERFORMANCE.md measured a 19.96 ms median device queue at 192 kHz). A mid-stream 5 ms excursion is harmless there. Only the 20 ms criterion applies.
  - **Startup.** The start threshold is two periods (4 ms). After that the worker computes as fast as possible, not paced by consumption. At 0.57 load the queue grows by about 0.75 ms per ms and reaches ~20 ms within ~25 ms. The startup exposure window is tens of milliseconds, not five minutes. Real startup transients (cold caches, first-touch page faults, MPD decode bursts, profile preparation) were not measured.

  Consequently the 13 and 6 "late at 4 ms" blocks in the two-worker repeat and aggressive runs, and the 2× low-rate "exceeded two periods" flags, are not evidence of underruns that production would have suffered. Conversely, passing the model does not qualify startup.
- **Correction.** Report the 20 ms criterion as the steady-state result and treat 4 ms as a stress indicator. For production, raise the start threshold for oversampled streams. Something like 8–12 ms delays only the first sound, is negligible next to the 42.67 ms FIR delay, and does not add steady-state latency. Then qualify actual startup on the HAT (§7).
- **Confidence:** high on the model mismatch; medium on the size of the residual startup risk, which is unmeasured.

#### M4. The one- versus two-worker comparison rests on single trials, but the traces support it mechanistically

- **Evidence:** `phase4_optimization/five-minute-runs.csv`, `DECISIONS.md`, archived `*-trace.csv.gz`. Review data: [`e7_traces.json`](opus_review/e7_traces.json), [`e7b_episodes.json`](opus_review/e7b_episodes.json).
- **Issue.** Each configuration ran once, at different times and temperatures. The first two-worker soak also used a different clock policy and its cause was not isolated. The research's statement "The experiment cannot attribute each individual stall" undersells its own data. The per-block traces separate *work time* (inside the block, including the helper handoff) from *release delay* (before the block starts):

  | Five-minute trace | Blocks with work > 0.667 ms / > 1 ms | Max work | Max release delay |
  |---|---:|---:|---:|
  | 8,193 taps, one worker | 0 / 0 | 0.31 ms | 0.54 ms |
  | 16,385, one worker | 0 / 0 | 0.55 ms | 1.13 ms |
  | 16,385, two workers (repeat) | 81 / 58 | 3.21 ms | 1.82 ms |
  | 32,769, two workers | 33 / 8 | 2.54 ms | 1.48 ms |

  All seven excursion episodes past 4 ms in the two-worker runs begin with a 2.0–3.2 ms within-block stall, during which the main thread waits on the helper pinned to CPU 1. Both threads ran under the normal scheduler, with a real-time priority limit of zero. Single-worker tails come only from release delays of about 1 ms. In the two-worker repeat, the stalls recur at a fixed point of the harness's 30 s edit cycle: blocks 2,871, 47,880, 272,880 and 362,871 all fall about 1.91 s after a burst start. The single-worker traces show nothing at that phase (max 401 µs against a 378 µs median). The trigger is therefore deterministic relative to the workload, but unidentified. Wake-up and slice latency when another task shares the helper's core is the likeliest amplifier.
- **Correction.** None needed for the recommendation, which I endorse. State the mechanism, and note that the comparison holds only for SCHED_OTHER with pinned threads. Production does not pin threads, and a future SCHED_FIFO policy could change the two-worker result. Neither condition was tested.
- **Confidence:** high on the mechanism given the traces; medium on its generality.

#### M5. The 32,769-tap two-worker option was not thermally stable in its five-minute run

- **Evidence:** `phase3_pi4_benchmarks/aggressive-environment.jsonl`. Review data: [`e7_traces.json`](opus_review/e7_traces.json).
- **Issue.** The mean SoC temperature rose from 75.4 °C in the first minute to 78.6 °C in the last, peaking at 79.85 °C. That is at the Pi 4 firmware soft-throttle point (80 °C), and the run had not reached steady state. The frequency telemetry is `scaling_cur_freq`, which does not reveal firmware throttling. The ambient temperature and enclosure are unknown. In contrast, the recommended single-worker 16,385-tap run was flat at 71.6 → 71.7 °C, which is a credible steady state for that bench condition.
- **Correction.** Do not describe 32,769/two-worker as "compute-qualified" for sustained use. Any aggressive profile needs a run of an hour or more in the real enclosure, logging `vcgencmd get_throttled` or the cycles/task-clock ratio.
- **Confidence:** high.

### 2.3 Production implementation blockers

These are design decisions to settle before writing the integration. B1 and B2 are latent defects the existing code would produce once oversampling is inserted.

#### B1. Peak metering, overload counting and clipping happen before interpolation

- **Where:** `crates/contourd/src/audio.rs:206–207` meters and counts overloads on source-rate frames. `crates/contourd/src/quantize.rs:38` clamps silently.
- **Failure scenario.** A loud master with source samples at or just below 0 dBFS plays with flat EQ. 4× reconstruction produces inter-sample peaks above full scale. Routinely +0.5 to +3 dB on modern masters, and up to +14 dB adversarially (half-phase L1 = 5.0092, verified). The quantizer clamps them while the meter reports no overload.
- **Correction.** Move peak metering and overload counting to the post-FIR FP64 output. Keep FP64 headroom to the quantizer. Choose and expose a policy: report overs, apply automatic headroom based on measured post-FIR peaks, or both. Do not add a fixed 14 dB pad. Measure inter-sample peak statistics on a representative loud-master corpus to size any default (§6).

#### B2. The exact-PCM dither exception becomes wrong once output is interpolated

- **Where:** `audio.rs:111` returns `exact` when output equals input. `linux_audio.rs:527` passes it on. `quantize.rs:21` skips dither for integer-valued samples when `exact` is set.
- **Failure scenario.** If an implementer keeps passing an `exact` flag, for example per program block with flat EQ, the copy phase reproduces integer PCM exactly on every L-th sample, while the other phases are non-integer. Dither is then skipped on one sample in four, which yields cyclostationary dither at Fs/4. If the flag is computed as today, the slice comparison is between buffers of different rates and must be redefined anyway.
- **Correction.** When L > 1, always set `exact = false` and dither every sample. State this in the design and cover it with a test.

#### B3. Startup policy for oversampled streams

See M3. Choose the start threshold, or prefill rule, for L > 1 before qualification. Otherwise the qualification measures a configuration that will change. The research's "two-period" model must not become the production design by default.

#### B4. Qualification on the HAT remains a prerequisite for shipping

The research says so explicitly, and I agree. This blocks shipping, not implementation. Scope is in §6.

### 2.4 Recommended improvements

#### I1. Sum/difference accumulation of the mirrored 4× phases (missed optimization)

- **Evidence:** [`opus_review/kernels/src/sd.rs`](opus_review/kernels/src/sd.rs), [`e5_runtime.json`](opus_review/e5_runtime.json), [`e6_sd_response.json`](opus_review/e6_sd_response.json), [`e6_m1_timing.csv`](opus_review/e6_m1_timing.csv), [`e8_coherent.json`](opus_review/e8_coherent.json).
- **Idea.** At a tap pair the recommended kernel computes y₁ += c₁f + c₃g, y₃ += c₃f + c₁g and y₂ += c₂(f+g), which is one FADD and five FMLA per instant. Because c₃[j] = c₁[K−1−j], the identities S = y₁+y₃ = Σ(c₁+c₃)(f+g) and D = y₁−y₃ = Σ(c₁−c₃)(f−g) hold. With p = c₁+c₃ and q = c₁−c₃ stored instead, one tap pair costs FADD + FSUB + 3 FMLA, and y₁ = (S+D)/2, y₃ = (S−D)/2 at the end. The f+g is shared with the half phase. The outside-in order, the coefficient-load count, the copy branch and the half phase are unchanged. The copy and half-phase outputs were bit-identical to `s4` in every test.
- **Measured on M1.**

  | Quantity | `s4` (research) | `sd4` (review prototype) |
  |---|---:|---:|
  | Effective stopband, 11.5-bin guard | 320.124 dB | 320.111 dB |
  | Effective passband peak | 9.720e−17 | 9.706e−17 |
  | Exhaustive peak error: noise / sign-matched / 23.9 kHz tone | 2.44e−16 / 1.51e−15 / 1.31e−15 | 2.52e−16 / 1.03e−15 / 9.78e−16 |
  | Coherent images, four tones | −332.8 … −337.3 dB | −332.5 … −335.9 dB |
  | M1 time per 32-input block, 16,385 taps | 43.5 µs | 29.5 µs |

- **Expected Pi effect.** At the measured 318.4 µs, `s4` executes about 0.82 Q-form FP ops per cycle against a 1.0/cycle FMLA ceiling. Removing one op in six lowers that bound by 17%. If FADD/FSUB can issue alongside FMLA on the A72, the reduction is larger. M1 results do not transfer, so this needs a native isolated and five-minute measurement. A 15% kernel reduction would give the single worker about 50 µs more headroom per 667 µs block.
- **If adopted:** round p and q directly from the 80-digit values instead of summing rounded c₁ and c₃. Verify the effective (p±q)/2 response with the same enclosure. The prototype's effective set differed from the stored one on 4,012 taps by at most 6.9e−18.
- **Confidence:** high on correctness and accuracy; medium on the A72 speed-up.

#### I2. Adopt β=36, or document that β is immaterial

See M1. This is a data-file change only.

#### I3. Correct the report text

M1–M5. Additionally, state that the runtime arithmetic figures are sampled at 196 outputs per signal. Exhaustive peaks are 1.5–2.5× higher (§4), which leaves every conclusion unchanged.

#### I4. Product decision: one coefficient master for all six conversions

- **Issue.** The research uses a second file, a 16,385-tap 2× set, for 44.1→88.2 and 48→96 kHz. It buys a 67 Hz narrower transition at the price of 85.3 / 92.9 ms intrinsic delay, which is twice the 4× delay. The 8,193-tap even subset of the 4× master would give these modes the same 134.77 Hz transition and 42.67 / 46.44 ms delay as the 4× modes. One file would then cover all six conversions, at about half the 2× arithmetic.
- **Why it matters.** The FIR delay adds directly to edit-to-ear latency during EQ drags, which `AGENTS.md` asks to keep responsive. The measured send-to-playback latency of 21–22 ms (PERFORMANCE.md) would become about 64 ms at 4× and about 107–115 ms in the proposed 2× low-rate modes. It also makes the source-rate spectrum display lead the audio by the FIR delay plus the queue. The brief ranks bandwidth above delay, so the research's choice is defensible. This is the owner's call, not a defect.

#### I5. History compaction

The harness moves 64 KiB of history per 32-frame block. The mirrored circular alternative saved about 2% and was rightly not adopted. A simpler option the research did not test is a linear buffer of K + R·B frames that is compacted once every R blocks. It removes almost all of the copy without doubled writes. The gain is below the brief's threshold, so treat it as a production-code nicety only.

### 2.5 Optional future research

- **O1. Optimized faithful rounding.** The brief permits "numerically justified coefficient rounding." Across RTN draws the β=36 stopband ranges over 323–330 dB, and the unrounded β=36 filter is at 330.3 dB. A rounding search could gain at most ~4–7 dB at −326 dB. That is below the realized arithmetic floor, so it is not worth doing.
- **O2. SCHED_FIFO evaluation.** Only if a 32,769-tap two-worker profile is ever revisited. It requires an approved system-configuration change.
- **O3. Edges at practical thresholds.** The preserved edge where the combined residual stays below −120 / −60 dB is 23,805 / 23,864 Hz at 8,193 taps, 23,902 / 23,932 Hz at 16,385 and 23,951 / 23,966 Hz at 32,769 ([`e3_transition.json`](opus_review/e3_transition.json)). These help explain what the longer filters buy.

## 3. Claims independently verified

| Claim | Method | Result |
|---|---|---|
| Coefficient formula, symmetry, unit centre, exact zeros on the copy phase including both endpoints, phase sums | Independent 60-digit regeneration with a separately coded I₀ series. Exact rational sums ([e1](opus_review/e1_coefficients.json)) | All 19 files pass. Primary sets match **bit for bit**: L4-16385 β35/β36, L4-8193 β35, L2-8193 β35. Phase-sum errors 4e−19…2e−16. Half-phase L1 = 5.0092 |
| 2× sets are the even subsets of 4× sets | Bitwise comparison | All six pairs identical |
| Arbitrary-precision generation is needed | Naive FP64 generation | L1/L error 1.9e−14 (about −275 dB worst case) versus 1e−16 for the stored sets. The claim is justified |
| Stopband ≥ 320.10 dB, passband ≤ 8.451e−16 dB (16,385, β35). Corresponding 8,193, 32,769, L2-8,193 and β36 values | Double-double FFT on a half-bin-offset grid at twice the density, mpmath spot checks, golden-section direct-sum refinement ([e2](opus_review/e2_response.jsonl), [e2b](opus_review/e2b_peak_refine.json)) | Refined peaks 320.121 / 321.648 / 320.011 / 321.724 / 326.572 dB. All lie at or inside the research's continuous enclosures (margins 0.000015–0.015 dB). The enclosure derivation (Newton-difference bound plus a 16th-order remainder using Σ\|h\|·(π(N−1)/M)ᵏ) is valid and conservative |
| Near-Nyquist: 0.999204 / −61.98 dB at 23,932.62 Hz; 0.7288 / 0.2712 at 23,986.52 Hz; white-input residual 1.47% vs 5.05% strict | Direct float64 sums ([e3](opus_review/e3_transition.json)) | 0.9992034 / −61.975 dB; 0.72888 / 0.27112; 1.466% vs 5.049%. Exact |
| Purifi probe numbers (−139.2 vs −155.7 dB, −90.9 vs −105.7 dB) | Re-implemented matched pairs ([e4](opus_review/e4_temporal.json)) | Reproduced to 0.1 dB. Stimulus dependence: see M2 |
| Recommended kernel equals the single-stage FIR; copy phase bit-exact; ragged callbacks bit-identical | Byte-identical kernel copy, exhaustive double-double reference, 8 signals × 4× and 2× ([e5](opus_review/e5_runtime.json)) | Confirmed for every output sample (98,304 per 4× signal). The pattern `7,1,32,13,2,31,5` gives output bit-identical to fixed 32-frame blocks |
| Outside-in order keeps arithmetic error near one ulp of Σ\|hx\| | Same | Worst 1.51e−15 on sign-matched input with output 5.0, i.e. ≈1.7 ulp. Compensated summation is unjustified for 24- and 32-bit output |
| Coherent images −334.9 / −337.3 / −332.8 / −335.1 dB (`s4`) | Double-double bin DFTs ([e8](opus_review/e8_coherent.json)) | Identical to every printed digit |
| Five-minute queue counts and maxima | Recomputed from traces ([e7](opus_review/e7_traces.json)) | 3.581 / 2.782 / 5.276 (13 late in 4 episodes) / 4.607 (6 late in 3) ms. Exact |
| Kernel machine code: by-element FMLA, no spills, no redundant broadcasts | Read `slide-kernels.asm` (s4, 4×) | Inner loop per 4×4 tile: 80 FMLA, 16 FADD, 16 vector loads; accumulators stay in registers. Confirmed |
| Group delay 42.67 ms, guard 134.77 Hz, edges | Arithmetic from N, L and rate | Confirmed |
| PEQ-placement example (+0.70 vs +5.00 dB at 22 kHz) | Analog-prototype sanity check | Plausible: analog value +5.1 dB |
| Quantizer floor −144.5 dBFS at 24 bits | TPDF plus rounding = LSB/2 RMS | Consistent |

## 4. Claims not reproduced or insufficiently substantiated

- **β=35 lower temporal and program residual.** Not robust; see M1.
- **"Near the measured arithmetic floor" for β=35.** Incorrect; the response is window-limited at the guard edge (M1).
- **15–16.5 dB pre-echo advantage as a general property.** Probe-specific; see M2.
- **Runtime peak errors (5.61e−17 music, 9.62e−17 noise, 9.99e−16 sign stress).** These are maxima over 196 sampled outputs. Exhaustive maxima on comparable signals are 1.5–2.5× higher: noise 2.44e−16, sign-matched 1.51e−15. A 0.99-amplitude 23.9 kHz tone reaches 1.31e−15, because near-Nyquist input aligns with the sinc sign pattern. The conclusions are unchanged, at about 1e−8 LSB at 24 bits.
- **"Two-worker exceeded 4 ms" as a startup-reliability failure.** The model does not represent production startup or steady state (M3).
- **32,769 taps as "compute-qualified."** Compute yes, thermally no (M5).
- **Not checked by me:** the trumpet program residuals (`program_residual.csv`), the window-family sweep (`window_sweep.csv`, `shape_refinement.csv`), the PMU and cache counters, and the six-conversion short trials beyond spot checks. I found nothing suggesting problems there, but they are not independently confirmed.

## 5. Experimental and methodological weaknesses

1. **Ranking by quantities below the realized floor.** Several comparisons (β, temporal residual "energy", program-weighted projected residuals) operate 25–60 dB below the FP64 arithmetic error of the actual renderer. Coefficient-domain metrics are legitimate for characterising the stored filter. They are not evidence for choosing between designs whose realized outputs are indistinguishable.
2. **Single realizations where ensembles are needed.** The β comparison uses one rounding and the five-minute runs one trial each. Both conclusions needed variance estimates.
3. **Probe selection.** The Purifi comparison used one probe that does not reach the band edge (M2). Edge-weighted stimuli were missing from the headline.
4. **Deadline model mismatch.** M3.
5. **Benchmark versus production environment.** Threads were pinned (CPUs 2 and 1), where production does not pin. MPD was stopped, so there was no decode load. The analyzer, web server and ALSA writes were absent, while the production daemon was still servicing its own 48 kHz stream. These choices are disclosed but bias the tails in unknown directions.
6. **Thermal telemetry.** `scaling_cur_freq` cannot see firmware throttling. Five minutes is not steady state for the aggressive case (M5).
7. **Sampled accuracy.** Labelled "sampled", but exhaustive checking is cheap and changes the peaks by up to 2.5× (§4).
8. **Reproducibility friction.** `validate.py` loads a hard-coded `/tmp/contour-os-response.so`. The original run mixed two Python interpreters (`REPRODUCE.md`). Both are minor.

## 6. Recommended additional experiments

In priority order. Items 1–3 need the Pi; item 3 is the shipping qualification.

1. **Kernel.** Native isolated and five-minute single-worker timing of the sum/difference variant (I1) against `s4` at 16,385 taps, 4×. Also a two-line microbenchmark of interleaved FADD.2d and FMLA.2d to establish A72 co-issue.
2. **Worst-case PEQ load with one worker.** A full 128-band profile switch, loudness and tilt changes, and a trim edit while playing at 48→192 kHz. Estimated from PERFORMANCE.md scaling: all bands moving at 48 kHz cost about 218 µs per block, for roughly 590 µs of the 667 µs quantum during the transition. The ~20 ms queue should absorb it in steady state. It must be checked at startup and after a seek. **Run this at 96→192 kHz as well as 48→192 kHz.** PEQ runs at the input rate, so with all 128 bands moving, 96→192 kHz becomes the heaviest mode: about 109% of the 667 µs block, against about 87% at 48→192 kHz. That estimate scales the single-worker trials (`single-core.csv`) by the PERFORMANCE.md all-moving PEQ cost. With one band moving, 48→192 kHz remains the heaviest at 57%.
3. **Integrated HAT qualification**, as the research proposes, with these specifics:
   - Use the production unit's scheduler policy and **no** benchmark pinning.
   - Use the start threshold chosen under B3.
   - Exercise MPD decoding of real files, the analyzer with a viewer, EQ drags, seeks, pause/resume, track changes across rate families and underrun recovery.
   - Log minimum queued frames, ALSA XRUN counts, post-FIR overs, `get_throttled` and SoC temperature.
   - Run for at least one hour in the real enclosure, for 48→192 and 44.1→88.2 kHz (the heaviest 2× mode).
4. **Inter-sample peak survey.** Post-FIR peak statistics on a representative set of loud masters, to set the B1 policy and any default headroom.
5. **Optional:** SCHED_FIFO comparison (O2), only if a two-worker profile is ever reconsidered.

## 7. Production integration risks

Beyond B1–B4. File references are to the current production code.

| Area | Risk | Recommendation |
|---|---|---|
| Placement | None. PEQ, input fades, headroom and source-rate spectrum all live in `render_source` (`audio.rs`) at the source rate | Insert the FIR after `render_source` and before quantization. Keep `spectrum.capture` at the source rate. This also removes the 192 kHz analyzer cost |
| Rate selection | `pcm_ring::RATES` accepts 352.8/384 kHz (`pcm_ring.rs:18`). The HAT tops out at 192 kHz | Pick L ∈ {4, 2, 1} as the largest with L·rate ≤ device maximum and supported. 176.4/192 kHz pass through. Higher input rates stay unsupported, as today, with a visible reason. Never cross families |
| Release, pause and seek fades | The fade and release path (`linux_audio.rs` ~505–630) mixes already-rendered pending frames with freshly rendered program frames. With a 42.67–92.9 ms FIR, fading the source and stopping immediately truncates the FIR tail, which clicks. Fading the output while discarding the tail is consistent | Define release semantics explicitly. Either fade the source and run the tail out (adds the FIR delay to stop time), or fade the device-rate output and discard history. Seeks and generation changes should discard history and pending output. Natural end-of-stream should flush K/2 zero frames |
| Partial writes | Pending output must be retained in sink frames. Source frames must be released exactly once | The research specifies this correctly. Add a test that feeds short `writei` returns through a 4× stream and checks frame accounting |
| History | A zero-initialised history gives a correct, silent 42.67 ms ramp-in | Allocate the bank and history at stream open, off the real-time path. Embed the coefficients (`include_bytes!` plus a SHA-256 check against the manifest) and assert the dispatch preconditions at construction (`(N−1) % 2L == 0`, `(K/2) % 4 == 0`) so the kernel never silently falls back to the slow T=1 path |
| Latency reporting | The FIR adds 42.67 ms (4×), 85.33/92.88 ms (2× low-rate as proposed) or 21.33/23.22 ms (2× high-rate) to the ~20 ms queue | Report FIR delay and queue separately in status. Note in the UI that edits and the spectrum lead the audio by this amount |
| Threading | Single worker in the existing `contour-alsa` thread: no new locks, channels or wake-ups | Keep it that way. Do not add a helper thread without the O2 evidence |
| Denormals | FPCR default works. Subnormal input timing was unaffected on the Pi | No action |
| Configuration changes | Changing L or the filter mid-stream would need a crossfade between two FIR paths, doubling load | Change only at stream boundaries (stop/reprepare), as the research suggests |
| Fallback | A configuration that cannot keep up | Fall back to the 8,193-tap subset (same file) or native rate at the next stream boundary, with a visible reason. Expose only "Oversampling: on/off" (or on/off/auto), never filter parameters |
| Maintainability | The research harness carries several kernels and dispatch strings | Port only `slide::<4,_>` plus its T=1 tail, or the I1 variant. Keep the scalar and double-double references as test oracles, and keep the ragged-block and copy-exactness tests |

## 8. Assessment of the recommended filter and runtime architecture

- **Passband flatness and stopband.** Verified: ≤8.45e−16 dB, ≥320.10 dB (β=35), or 4.18e−16 dB and 326.57 dB with β=36 at no cost. Both exceed the ±1e−7 dB target by about 8 orders of magnitude and sit below anything an FP64 renderer can realize per sample.
- **Preserved bandwidth and near-Nyquist behaviour.** Verified. 99.438% of input Nyquist at 320 dB; the combined residual is below −120 dB up to 23,902 Hz and below −60 dB up to 23,932 Hz. The centered architecture's cost is confined to the last ~70 Hz below 24 kHz and is quantified correctly.
- **Temporal error.** Coefficient-domain pre/post residuals are around −355 dB and are rounding-dominated. Realized temporal error is set by FP64 arithmetic at −296 to −312 dB peak, which is broadband and not echo-like. Neither is plausibly audible.
- **Runtime numerics.** The outside-in FP64 kernel is near-optimal for its format. Compensated summation is unjustified.
- **Compute and reliability.** One worker at 16,385 taps uses 0.57 cores with 128 PEQ bands, retains 41.8% P99 headroom, and its tails are ~1 ms release delays. That is a sound starting point. The 8,193-tap subset is a correct fallback, because its coefficients come from the same file. 32,769 taps on two workers should not ship on current evidence (M4, M5).
- **Group delay and coefficient reuse.** Correct and verified. The 2× low-rate length choice is a product trade-off (I4).
- **Kernel.** Correct, clean machine code, well-chosen tiling. One material opportunity remains (I1). The other strategies the research explored (lanes, phase or channel partitioning, eight-instant tiles, mirrored history) were tested adequately, and I agree with their rejection.

## 9. Recommendation

**Ready to inform production implementation**, with these conditions:

1. Settle B1 (post-FIR metering and clip policy), B2 (no exact-PCM dither exception when L > 1) and B3 (start threshold for oversampled streams) in the design before coding.
2. Treat β as immaterial to output. Prefer β=36 per the hierarchy (M1), or keep β=35 with a corrected rationale. Either way, verify every shipped file with the existing enclosure script.
3. Start with 16,385 taps on the existing single audio thread. Keep the 8,193-tap subset as the automatic fallback. Do not ship 32,769 taps or a helper thread.
4. Measure the sum/difference kernel on the Pi before freezing the kernel (I1). It is the only remaining kernel change with a plausible ≥15% benefit.
5. Before release, run the integrated HAT qualification in §6 item 3. The research's compute measurements do not substitute for it, as the research itself says.

## Addendum (2026-12-06): can a window leave many taps exactly sinc?

Evidence: [`e9`](opus_review/e9_sinc_fraction.json), [`e10`](opus_review/e10_flat_windows.jsonl), [`e11`](opus_review/e11_flat_bound.json).

**Current filters.** In the 16,385-tap β=35 set, only the structural taps equal sinc: 4,096 zeros plus the unit centre, 25.0% of all taps. None of the 12,288 nonzero taps does. The closest differs by −131.8 dB relative to its own value, because the Kaiser taper changes even the taps next to the centre by about β(j/m)²/2 ≈ 2.6×10⁻⁷. Binary64 equality near the centre would need over 10⁹ taps.

**Flat-top windows**, exactly 1 on a central fraction φ, were not tested by the research. Its window screen covered Kaiser, DPSS, Chebyshev, ultraspherical, Taylor, cosine-sum and Kaiser×polynomial shapes. Results, as the guard needed relative to Kaiser at the same length and attenuation (equivalently, the tap and compute multiplier for the same band edges):

| Exact-sinc fraction of nonzero taps | Flat + half-Kaiser (A) | Rectangle ⊛ Kaiser bump (B), 320 dB | Best possible with per-tap optimization (LP bound, 100 dB) |
|---:|---:|---:|---:|
| 0% (Kaiser) | 1.00 | — | 0.92 |
| 10% | fails (stalls around −160 to −200 dB) | 2.21 | 1.50 |
| 20% | fails | 2.46 | 1.79 |
| 30% | fails | 2.81 | 2.04 |
| 50% | fails | 3.92 | 2.69 |
| 70% | — | 6.38 | 4.40 |

A smooth "super-flat" Kaiser(u^p) gives binary64-exact centre taps but is far worse: 28% exact costs 20× the guard.

**Why.** Where the window is constant, its derivative is zero, so the window spectrum W(f) = FT(w′)/(2πif) is shaped only by the two tapers, each (1−φ)N/2 long. Kaiser's derivative is one lobe spanning the whole length, so a flat region roughly halves the usable length immediately and shrinks it further as φ grows: about 2/(1−φ). Gluing a flat centre onto an ordinary taper (A) creates a curvature discontinuity whose spectral tail stalls far above 320 dB. Exact sinc taps confer no accuracy benefit of their own: a truncated sinc is 100% exact and has a ~21 dB stopband. The window exists precisely to alter the taps.

**Consequence for 48→192 kHz at ~320 dB.** With family B, 10–20% exact taps need about 36,000–40,000 taps for the same 134.77 Hz guard. That is two workers, which the review found unreliable, and about 94–105 ms of delay. 50% exact needs about 64,000 taps, beyond the Pi's measured compute ceiling. At the existing 16,385 taps, the preserved edge falls from 23,865 Hz to about 23,700 Hz (10%), 23,670 Hz (20%) or 23,470 Hz (50%). Not recommended.
