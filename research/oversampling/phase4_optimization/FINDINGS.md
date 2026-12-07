# Choosing filters and worker counts

**Review update.** These are the original optimization results. The [final report addendum](../FINAL_REPORT.md#post-review-addendum) gives the current filter and kernel decisions.

## Coefficient strategy

Use a centered, symmetric, single-stage Kaiser-windowed sinc with an exact copy phase and offline-rounded FP64 taps. The target operating points use β=35. Two source arrays suffice for the six conversions. One is the 16,385-tap 4× prototype used at both base rates. Its even subset supplies the 8,193-tap 2× case at both high input rates. A second 16,385-tap 2× array serves both low input rates. It is also the even subset of the optional 32,769-tap 4× master. Exact same-family reuse scales the passband, stopband and time in seconds with sample rate. [Conversion specifications](SPECIFICATIONS.md)

**A single continuous kernel** gives identical binary64 coefficients whether the 2× subset is sampled from the 4× file or generated independently. The 8,193, 16,385 and 32,769-tap masters all passed. The 16,385-tap master and its subset have the same ±2,048 input-frame support, the same scalar center of one and deterministic structural zeros. Their continuous stopband lower bounds were 320.11 and 321.71 dB to nearest hundredth. The individual phase DC errors are in the manifest. The universal choice would spend the same arithmetic per input frame on each 2× stream regardless of its rate. [Subset comparison](../phase1_filter_design/reuse.csv) · [Verified response and branch gains](../phase1_filter_design/verified.json)

**Factor-specific tuning** changes the small residuals left by coefficient rounding. At the 4,097/2,049-tap pilot lengths and common 11.5-bin guard, changing β from 35 to 36 improved the 4× gridded rejection from 320.42 to 324.78 dB and the 2× result from 321.54 to 328.49 dB. Individual factors respond differently even when the continuous shape and input-frame support agree. [Separate factor sweeps](../phase1_filter_design/factor_specific.csv)

**Conversion-specific length** buys a material improvement. At 48→96 kHz, using 16,385 taps in place of the universal 8,193-tap subset halves the guard from 134.77 to 67.38 Hz and raises the preserved edge from 99.438% to 99.719% of input Nyquist. Keeping 8,193 taps at 96→192 kHz compensates for twice the input frames per second. The two families can share their corresponding coefficient files because the small 44.1/48 rate difference does not move them into different chosen length tiers. This combines independently chosen lengths with exact reuse wherever it is free. [Rate-specific compute envelopes](compute-ceilings.csv)

## Mathematical and realized optima

At fixed length and band edges, β=36 improved the 16,385-tap 4× **coefficient** bound from 320.109 to 326.572 dB and cut the passband bound from 8.451e−16 to 4.181e−16 dB. β=36.25 instead fell to 312.14 dB as the transition skirt entered the specified bands. In a wider guard, β=38 reached 328.7 dB on the 4,097-tap screen. These data locate the observed rounding limit and do not establish a universal maximum. [Full-length fixed-guard comparison](../phase1_filter_design/fixed_guard.csv) · [Variable-guard precision frontier](../phase1_filter_design/precision_ceiling.csv)

The response maximum and program-weighted residual lead to different choices. At β=36 the projected trumpet residual increased 5.84 dB and the projected white-noise residual increased 4.17 dB compared with β=35. The projected broadband pulse's baseband residual energy increased 11.70 dB, although its 95% energy radius shortened from 0.313 to 0.052 ms. The M1's sampled arithmetic peak improved on music from 5.61e−17 to 3.38e−17 but rose on noise from 9.62e−17 to 1.40e−16 and on aligned signs from 9.99e−16 to 1.41e−15. Both shapes cost the same and exceed the passband target by eight orders of magnitude. Choose β=35 for the lower integrated and temporal residual on these probes. The β=36 prototype is available when the narrower numerical objective is the worst stored-coefficient stopband peak. [Program residuals](../phase1_filter_design/program_residual.csv) · [Echo residuals](../phase1_filter_design/temporal.json) · [β=36 Mac arithmetic](../phase2_convolution/accuracy-mac36-L4-N16385.csv) · [Alternative coefficient file](../phase1_filter_design/coefficients/L4-N16385-B36.f64)

A compensated sum improved aligned-sign arithmetic on the M1, but took 2,941 µs per 32 input frames at 16,385 taps. The four-instant outside-in SIMD kernel took 42.5 µs. A forward eight-instant tile took 31.2 µs and raised peak noise error by 28.8 dB. These numbers use the same β=31 coefficient file on the same machine. Native Pi measurements favor the four-instant rotating variant for the combined workload. [Accumulation cost and error](accumulation-frontier.csv) · [Native Pi variants](../phase3_pi4_benchmarks/sliding.csv)

## Two-core compute ceilings

Each result below is the largest length passing among eleven tested lengths, from 8,193 through 131,073. The median criterion uses the median of three 400-block trials including 128 static filters and 24-bit quantization. The 30% reserve criterion uses the median of the three P99s. Its finalists then had to pass the same P99 criterion and complete every block within the 20 ms model in **both** 6,000-block moving-EQ trials. Two-period startup timing is a separate test. These lengths bracket tested compute capacity. Longer playback and a hardware clock can expose different limits.

| Conversion (kHz) | Median fits 128-frame quantum | P99 leaves 30%, confirmed with moving EQ | Largest queued time required across the confirmation pair |
|---|---:|---:|---:|
| 44.1 → 88.2 | 65,537 | 40,961 | 6.15 ms |
| 48 → 96 | 65,537 | 40,961 | 4.06 ms |
| 44.1 → 176.4 | 57,345 | 32,769 | 4.78 ms |
| 48 → 192 | 49,153 | 32,769 | 2.62 ms |
| 88.2 → 176.4 | 32,769 | 16,385 | 3.78 ms |
| 96 → 192 | 32,769 | 16,385 | 3.54 ms |

For the primary 4× case, 49,153 taps took 589.6 µs median with static PEQ and left about 12% median work headroom. At the next tested size, 57,345 taps took 670.8 µs against 666.7 µs available. Even high average throughput cannot guarantee dispatch in time for the first period after starting. The 30% headroom figure is an explicit engineering choice intended to make the screenings comparable. [Raw randomized screen](../phase3_pi4_benchmarks/limits.csv) · [Moving confirmations](../phase3_pi4_benchmarks/limits-confirm.csv)

## Operating envelopes on the Pi 4

| 48 → 192 kHz, 128 PEQ bands | Taps and workers | Measured median / P99 | Aggregate CPU | Maximum modeled queue required | Late blocks at 4 / 20 ms |
|---|---|---:|---:|---:|---:|
| Conservative | 8,193, one | 214 / 225 µs | 0.326 cores | 2.782 ms | 0 / 0 |
| Recommended starting point | 16,385, one | 376 / 388 µs | 0.568 cores | 3.581 ms | 0 / 0 |
| Same length, two workers, first trial | 16,385, two | 246 / 273 µs | 0.613 cores | 23.388 ms | 802 / 39 |
| Same length, two workers, absolute-clock repeat | 16,385, two | 245 / 256 µs | 0.614 cores | 5.276 ms | 13 / 0 |
| Aggressive bandwidth | 32,769, two | 419 / 431 µs | 1.094 cores | 4.607 ms | 6 / 0 |

Each row represents five minutes and 450,000 output blocks. On the matched-length absolute-clock trials, the single worker used less aggregate CPU and left 0.419 ms of the 4 ms reserve at its worst point. It retained 41.8% P99 compute headroom. The aggressive filter passed 20 ms for five minutes and three earlier 30-second trials, but exceeded two periods in three episodes in the five-minute run. Its largest observed queue requirement in the three earlier trials was 9.04 ms. Treat 32,769 taps as the compute-qualified aggressive option with sufficient prefill. An aggressive **shipping** setting with reliable startup has yet to be demonstrated. The 49,153-tap median-throughput ceiling is unsuitable as a default. [Five-minute native trials](five-minute-runs.csv) · [Excursion count by episode](queue-excursions.csv) · [Earlier trials](../phase3_pi4_benchmarks/final.csv)

Use one worker by default for all six proposed conversions. In the short matched trials this choice used 0.425–0.575 cores, versus 0.449–0.617 across two workers, and left 40.2–56.5% P99 compute headroom. All six single-worker runs met the 20 ms comparison. At 44.1→88.2 and 48→96 kHz the single-worker runs exceeded two periods on five and three blocks, respectively, with worst queue demands of 4.045 and 5.828 ms. Neither threading strategy demonstrated reliable two-period startup across all conversions. Only the 48→192 kHz candidates received five-minute runs. For the current 128-output-frame renderer, use one worker on the primary 16,385-tap profile, retain 8,193 as its higher-margin fallback, and qualify prefill separately at the two lower output rates. A helper remains warranted for the 32,769-tap bandwidth option. [Both worker counts at all six conversions](SPECIFICATIONS.md)

## Where further work would change the conclusion

The Pareto search covered 513–65,537 taps at 4× for the frequency-domain frontier, extended compute trials to 131,073 taps, and tested stored-coefficient attenuation into the FP64 rounding region. Narrowing an already 134.77 Hz guard by another factor of two doubles the primary group delay and almost doubles FIR arithmetic. Expanding the compensated or circular-history implementations would spend substantial CPU or memory for limited program error or throughput gains. On the Pi, three independent FMLA chains already approach the measured arithmetic issue ceiling. Retain the rotating four-instant kernel for its favorable combination of numerical order, sample reuse and timing.

The remaining experiment with the greatest bearing on a shipping specification is a hardware-clock playback test of a future integration. Capture negotiated period and queue depth, initial prefill, minimum queued frames, actual XRUN counts and finish-time tails during startup, steady playback, real EQ drags and stream resets. Include MPD decoding, the analyzer, an attached viewer and normal service activity. Run each candidate for hours across representative temperatures and both rate families. A change to scheduling priority or buffering would be a separate system configuration with its own verification. The current physical benchmark covers computation and scheduler behavior under the installed policy. The HAT stayed with the existing daemon throughout.
