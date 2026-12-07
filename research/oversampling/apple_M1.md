# Apple M1 music playback at 16× oversampling

December 6, 2026 · Apple M1 MacBook Air · stereo FP64 · 48,000 Hz in, 768,000 Hz out

**One M1 worker rendered stereo through a 1,048,577-tap direct FIR in real time.** In matched one-minute trials at that length, one, two and four workers consumed **85.7%, 74.9% and 63.3%** of the available wall time. The original filter shape needs only **65,537 taps** at 16×, so I would keep one worker there. Around a million taps, two workers give a useful margin for buffered playback. Four become worthwhile for exploring still longer filters. At **1,572,865 taps**, four workers kept up for a minute with 90.53 ms of modeled prefill and little compute time to spare. [Matched one-minute trials](apple_m1_16x/million.csv) · [Longest paced trial](apple_m1_16x/minute.csv)

## How long a filter can the M1 run?

Each figure below is the length of the **entire linear-phase FIR at 768 kHz**. Every sixteenth output is an exact delayed input sample. For a prototype of length `N = 16K + 1`, each of the other 15 phases has `K` coefficients. This centered design supports any positive even `K`, so available total lengths are spaced **32 taps** apart. The benchmark samples that range in larger steps. At 1,048,577 taps, each interpolated stereo output therefore needs two 65,536-coefficient dot products. Polyphase evaluation skips the inserted zeros. The fast implementation batches many such dot products into direct FP64 matrix multiplies. Its audio path uses a single interpolation stage.

| Workers including caller | Longest below real time in all three short runs | Longest below real time in the median run | Next tested length, above real time in all three |
|---:|---:|---:|---:|
| 1 | 1,179,649 | 1,179,649 (94%) | 1,212,417 (110%) |
| 2 | 1,179,649 | 1,310,721 (95%) | 1,343,489 (109%) |
| 4 | 1,441,793 | 1,572,865 (94%) | 1,605,633 (112%) |

Percentages are elapsed compute time divided by audio duration, with 100% marking break-even. Each run timed 48 blocks of 1,024 source frames after 32 warm-up blocks. Repetitions were shuffled within the coarse and fine sweeps. These are observed brackets for this implementation and machine state. One of three two-worker runs at 1,310,721 reached 100.1%, and one four-worker run at 1,572,865 reached 125%. The irregularities in the chart show why a single run can overstate capacity. [Coarse measurements](apple_m1_16x/limits.csv) · [Fine measurements](apple_m1_16x/fine.csv)

![Wall time per audio second across filter lengths, showing one, two and four workers against the real-time threshold. Shading spans three repetitions.](apple_m1_16x/throughput.png)

## Does using more workers pay off?

At **65,537 taps**, the 16× equivalent of the earlier Pi design, one M1 worker took **7.4%** of playback time for a 256-frame block. Two took **5.1%** and four took **5.2%**. Aggregate process CPU time rose from 0.073 to 0.095 to 0.167 CPU-seconds per audio second. At eight frames, four workers took 23.0% of the deadline versus 14.8% for one. One worker is the natural choice at this filter length. [Block and kernel comparison](apple_m1_16x/blocks.csv) · [Earlier Pi decision](FINAL_REPORT.md)

At **1,310,721 taps**, the short-run medians were **107%, 95% and 79%** for one, two and four workers. This is where extra workers change which filter can play. Even a large prefill eventually drains if compute demand stays over 100%. Extra workers can buy sustained throughput, at a cost in total CPU time. [Matched lengths and worker counts](apple_m1_16x/limits.csv)

With latency unconstrained, it is worth making blocks larger. A separate sweep compared **256, 1,024 and 4,096 input frames** (5.33, 21.33 and 85.33 ms) at 1,048,577 taps. Moving from 256 to 1,024 frames lowered wall demand from **104% to 96%** on one worker and **95% to 83%** on two. Going from 1,024 to 4,096 frames saved about one more percentage point on one or two workers and five on four. Even with 4,096 frames, the longer probes at 1,310,721 / 1,441,793 / 1,703,937 taps on one / two / four workers all exceeded the playback budget in that sweep. [Large-block measurements](apple_m1_16x/large_blocks.csv)

### Buffered playback against the clock

Each paced Accelerate block represents **21.333 ms** of stereo audio. The clock releases blocks at fixed times, including after a late completion. Mean service measures how much of each period the calculation consumes. Release-to-completion time also includes delayed wake-ups and unfinished earlier work. An 85.33 ms prefill covers four periods and a 170.67 ms prefill covers eight.

**At 1,048,577 taps**, all three worker counts completed their one-minute run within the modeled 170.67 ms queue. Two workers reduced P99 compute from 27.24 to 17.14 ms. Four lowered the largest observed prefill to 72.62 ms and used about twice the aggregate CPU time of one worker. Each run processed 2,813 blocks. [One-minute measurements](apple_m1_16x/million.csv)

| Workers | Mean share of block budget | P99 compute time | Largest required prefill | Completions over 85.33 ms | CPU-seconds per audio second |
|---:|---:|---:|---:|---:|---:|
| 1 | 85.7% | 27.24 ms | 134.34 ms | 76 | 0.84 |
| 2 | 74.9% | 17.14 ms | 88.66 ms | 1 | 1.16 |
| 4 | 63.3% | 16.90 ms | 72.62 ms | 0 | 1.72 |

The 30-second runs give two intermediate operating points. At **1,179,649 taps on two workers**, mean service was 95.5% and the largest required prefill was 94.81 ms. At **1,310,721 taps on four**, mean service was 88.4% and the largest required prefill was 101.10 ms. Both stayed inside the modeled 170.67 ms reserve. [Intermediate paced trials](apple_m1_16x/buffered.csv)

At **1,572,865 taps on four workers**, the minute-long run averaged **97.6%** of the period. Its first and last 15 seconds averaged 20.23 and 21.35 ms of work per 21.33 ms block. Across 2,813 releases, 34 completions exceeded an 85.33 ms prefill and none exceeded 170.67 ms. The longest required reserve was **90.53 ms**. This is a playable one-minute demonstration with buffering and very little sustained margin. [Minute at the upper boundary](apple_m1_16x/minute.csv)

The shorter 12-second checks show what happens near break-even. At **1,179,649 taps on one worker**, mean service was 94.5% of the period and the largest release-to-completion delay was 22.9 ms. At **1,310,721 on two**, demand reached 101.5% and the largest delay grew to 210.5 ms. The same filter on one worker reached 114.6% and fell 1.78 seconds behind the release clock. Even at the much shorter 65,537 taps, one worker consumed 28% of the paced 1,024-frame period, compared with 7.4% in the continuously busy 256-frame throughput screen. The block size and wake-up schedule affect the result. [Paced trials](apple_m1_16x/paced.csv)

## What the extra taps buy

The filters are centered Kaiser-windowed sinc prototypes with β = 36. The two band edges below use the earlier design convention, 11.5 frequency bins on either side of input Nyquist. Making the filter longer moves both edges toward 24 kHz. At a fixed window shape, the principal gain is a narrower transition.

| Total taps | Taps per interpolated phase | Pass edge | Stop edge | Linear-phase delay |
|---:|---:|---:|---:|---:|
| 65,537 | 4,096 | 23,865.23 Hz | 24,134.77 Hz | 42.7 ms |
| 262,145 | 16,384 | 23,966.31 Hz | 24,033.69 Hz | 170.7 ms |
| 1,048,577 | 65,536 | 23,991.58 Hz | 24,008.42 Hz | 682.7 ms |
| 1,310,721 | 81,920 | 23,993.26 Hz | 24,006.74 Hz | 853.3 ms |
| 1,572,865 | 98,304 | 23,994.38 Hz | 24,005.62 Hz | 1,024.0 ms |

Going from 65,537 taps to 1,048,577 takes the transition width from **269.53 Hz to 16.85 Hz**. Going from a million taps to 1.57 million buys another **2.81 Hz of passband**. The group delay matters for start and seek even when steady playback can tolerate it. Audibility was outside this experiment.

The **65,537-tap canonical bank** has a continuous-band stopband attenuation of at least **327.85 dB** and passband deviation below **3.70 × 10⁻¹⁶ dB** at the edges tabulated above. Every fourth coefficient is bit-identical to the earlier 16,385-tap 4× bank. The longer playback banks were generated at 224-bit precision. The weakest of the sampled stopband points was 327.71 dB down at 1,048,577 taps and 328.72 dB down at 1,572,865 taps. Only the 65,537-tap bank received a full-band enclosure. [Continuous-band enclosure](apple_m1_16x/reference-response.json) · [Long-bank probes](apple_m1_16x/frequency-probes.csv) · [Reproducible bank hashes](apple_m1_16x/qualified-sha256.txt)

The strided matrix kernel reproduced the entire 65,537-tap stereo impulse and tail exactly for all three worker counts. Against independent 192-bit convolution on signed stereo samples, the largest absolute errors observed with that kernel were **4.62 × 10⁻¹⁵**, **1.50 × 10⁻¹⁴** and **2.31 × 10⁻¹⁴** at 65,537, 1,048,577 and 1,572,865 taps. These are sampled arithmetic residuals in full-scale sample units. The attenuation figure describes the coefficients. The copied phase had zero bit mismatches. [Impulse and streaming arithmetic checks](apple_m1_16x/accuracy.csv)

## What ran on the Mac

The machine has four performance and four efficiency cores, 16 GiB of memory, and ran macOS 27.2.1. The native arm64 benchmark was built with Apple clang 21, optimized for the M1. Worker counts include the calling thread. Helpers persist across blocks and each renders a disjoint range of source instants in stereo. Threads request user-initiated QoS, and macOS selects the physical cores. Accelerate BLAS threading was set to single-threaded and checked separately on each calling thread. The physical execution units used internally by Accelerate were uninstrumented.

Three time-domain kernels were exercised. The first folds mirrored phases with explicit NEON FP64 multiply-adds. The second assembles sum and difference panels before calling Accelerate. The fastest organizes the coefficients by tap index modulo 32, so each matrix multiply can read contiguous stereo history directly. All coefficients in every non-copy phase participate, including at million-tap lengths. The experiment reuses the existing filter design, response enclosure and independent direct-convolution reference. [Native source](apple_m1_16x/bench.cpp) · [Block and kernel screen](apple_m1_16x/blocks.csv) · [Panel-size comparison](apple_m1_16x/tiles.csv)

For **explicit CPU SIMD alone**, the last lengths below break-even in both focused runs were **327,681 / 524,289 / 786,433 taps** on one / two / four workers at 256 frames per block. The next tested lengths, **360,449 / 589,825 / 917,505**, ran above break-even both times. The single-worker 327,681-tap case consumed 99% of playback time. In the eight-second paced checks, **262,145 taps on one worker** and **458,753 on two** averaged 80.5% and 81.6% of their periods. On four workers, **655,361 taps** averaged 69.8% with a 7.24 ms maximum required prefill. At **786,433**, the paced run consumed 109.6% and fell behind. The shorter throughput screen overstated what that setting could sustain. [Explicit NEON capacity](apple_m1_16x/neon_limits.csv) · [Paced NEON checks](apple_m1_16x/neon_paced.csv) · [Four-worker lower lengths](apple_m1_16x/neon_four.csv)

Timings include input-history maintenance, output stores, worker synchronization and wake-up delays in the paced trials. Coefficient preparation and allocation happen before the clock starts. The input is deterministic signed stereo data. This is an offline FIR renderer timed against a software playback clock. PEQ, decoding, integer conversion, Core Audio and DAC transport are outside the measured path. All reported playback reserves are modeled from the measured render times. [Build, reproduce and interpret the data](apple_m1_16x/README.md)

## Follow-up on Accelerate, residuals and physical core use

Live instruction and operand samples confirmed FP64 AMX matrix multiply-adds for this renderer. At 1,048,577 taps a new outside-in Accelerate layout reduced peak sampled residual from 5.09 × 10⁻¹⁴ to 2.81 × 10⁻¹⁶, with a 5.5% increase in one-worker hot-block time. In the four-worker original strided case, macOS accounted for an average of 1.49 P-core and 1.13 E-core CPU-seconds per wall second in two unpaced streaming runs. The 1,572,865-tap result remains an upper-edge demonstration. Later four-worker paced repeats sometimes exceeded the playback budget. [AMX follow-up and paired measurements](apple_M1_AMX.md)
