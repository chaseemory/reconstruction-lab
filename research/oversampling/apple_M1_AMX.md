# M1 follow-up ⋅ AMX, numerical precision and worker scaling

**The M1 can keep the numerical advantage of outside-in convolution while using Accelerate.** At 1,048,577 taps, changing the order of the matrix multiplies reduced the peak sampled residual from **5.09 × 10⁻¹⁴ to 2.81 × 10⁻¹⁶**. On one worker it took **18.09 ms** per 1,024-frame stereo block, versus **17.14 ms** for the original Accelerate layout and **64.83 ms** for outside-in NEON in the same timing series. The playback period is 21.33 ms. These are direct, single-stage FP64 filters from 48 to 768 kHz. [Paired speed measurements](apple_m1_16x/amx/wings-timing.csv) · [Original residuals](apple_m1_16x/amx/residuals.csv) · [New residuals](apple_m1_16x/amx/wings-residuals.csv)

## Was Accelerate using AMX?

Yes, for these calls on this Mac. An observer inside the benchmark sampled the instruction pointers of the rendering threads. In a one-worker run of the original strided filter, **624 samples landed on the AMX FP64 fused multiply-add opcode in libBLAS**. The new filter produced 575 such samples in a separate profile. Both NEON controls sampled entirely inside our executable. Profiling ran separately from wall-time measurements. Sample counts indicate which code paths ran. Hardware utilization and retired instruction counts require different measurements. [Runtime profiles](apple_m1_16x/amx/profiles.txt) · [New filter profile](apple_m1_16x/amx/wings-profile.txt) · [Published AMX instruction encodings](https://github.com/corsix/amx/blob/main/aarch64.h)

A second profile decoded the operand register at the sampled instruction. It found **594 matrix-mode FP64 multiply-add samples** in the original strided kernel and **579** in the outside-in version, with all three multiply-add inputs enabled. This ties the FIR to the matrix form of the instruction on the tested macOS build. [Original operand samples](apple_m1_16x/amx/stride-matrix-mode.txt) · [Outside-in operand samples](apple_m1_16x/amx/wings-matrix-mode.txt) · [Operand interpretation](https://github.com/corsix/amx/blob/main/fma.md)

### Why the speedup is large

An FP64 NEON instruction works on two doubles per vector. AMX matrix-mode FP64 multiply-add can update an **8 × 8 tile of accumulators** from two eight-element vectors. An input vector and a coefficient vector can therefore contribute to many time instants, channels and phases at once. The FIR has all three of those independent dimensions. The speedup depends on arranging the input so that the matrix multiply has useful work to do and the CPU can feed it cheaply. [AMX FP64 operation](https://github.com/corsix/amx/blob/main/fma.md)

| One-worker control at 1,048,577 taps | ms per 1,024 source frames |
|---|---:|
| Outside-in NEON, folded phase pairs | 64.57 |
| Fold the pairs into scratch panels, then use Accelerate | 55.79 |
| Explicit NEON on the same unfolded panels as strided Accelerate | 148.43 |
| Strided Accelerate, direct reads from stereo history | 18.04 |
| Strided Accelerate, weights pretransposed into the other BLAS layout | 24.17 |
| Same BLAS shape, one resident panel repeated, matrix work only | 11.86 |

These are medians of three shuffled hot-input runs. Two comparisons explain the result. **Holding the panels and arithmetic count fixed**, Accelerate took 8.2× less time than our 8-row, four-phase NEON microkernel. **Holding the library fixed**, removing the need to build mirrored sum and difference panels helped by 3.1×, including the change in matrix shape. In the folded BLAS profile, 3,536 samples landed in our harness and 817 in BLAS. In the strided profile, only three landed in the harness. Simply calling Accelerate gets only part of the available gain. [Timing controls](apple_m1_16x/amx/timing.csv) · [Profiles](apple_m1_16x/amx/profiles.txt)

The strided filter groups lags by their remainder modulo 32. For each remainder, 32 stereo instants supply 64 rows, the phase bank supplies 16 columns, and the million-tap filter gives a depth of 2,048. One of the 16 columns pads the calculation for the exact copy phase. Counting each FP64 multiply-add as two operations, the full filter delivered **238 nominal matrix GFLOP/s**, versus **362 GFLOP/s** for the same call repeatedly using resident data. That is about **66% of this measured control**. The difference includes coefficient traffic, multiple panels, accumulation and output handling. It does not measure percentage of AMX peak. [Kernel and control](apple_m1_16x/amx/probe.cpp) · [Measurements](apple_m1_16x/amx/timing.csv)

## Numerical residuals against outside-in NEON

Every kernel received identical histories, identical target coefficients and the same evaluation points. The independent oracle convolved the canonical rounded FIR taps at 192-bit precision. The tests covered signed noise, DC, a near-Nyquist stereo tone and excerpts from the two native 48 kHz recordings in the previous 91-track corpus. Each main table entry covers 3,000 non-copy channel samples over five inputs, with equal representation of all 15 interpolated phases. “Music peak” takes the larger peak of the two excerpts. These are full-scale sample amplitudes. They measure arithmetic error separately from the frequency response of the FIR.

| Total taps | Kernel | Peak sampled error | Pooled RMS error | Music peak |
|---:|---|---:|---:|---:|
| 65,537 | Outside-in NEON | 7.89e−16 | 7.05e−17 | 1.67e−16 |
| | Original strided Accelerate | 8.18e−15 | 1.03e−15 | 4.44e−15 |
| | Outside-in Accelerate | 2.32e−16 | 4.74e−17 | 1.75e−16 |
| 1,048,577 | Outside-in NEON | 2.60e−15 | 2.90e−16 | 1.48e−16 |
| | Original strided Accelerate | 5.09e−14 | 5.28e−15 | 1.55e−14 |
| | Outside-in Accelerate | 2.81e−16 | 5.94e−17 | 1.79e−16 |
| 1,572,865 | Outside-in NEON | 3.69e−15 | 2.86e−16 | 1.51e−16 |
| | Original strided Accelerate | 6.31e−14 | 6.33e−15 | 2.65e−14 |
| | Outside-in Accelerate | 3.37e−16 | 5.59e−17 | 1.90e−16 |

At a million taps, the original strided kernel's peak was **−265.9 dBFS** and the new kernel's peak was **−311.0 dBFS**. Both are far below one 24-bit PCM step. On the two music excerpts, outside-in NEON retained a slightly lower peak than outside-in Accelerate. The larger aggregate NEON peak came from the near-Nyquist tone. These are finite tests, and the values depend on the input and reduction order. [Per-input results and pairwise differences](apple_m1_16x/amx/residuals.csv) · [Outside-in Accelerate results](apple_m1_16x/amx/wings-residuals.csv)

**The NEON comparison includes the actual Contour kernel.** At 65,537 taps, every fourth output phase of the 16× filter coincides with the production 16,385-tap 4× filter. The production Rust renderer and the 16× outside-in NEON implementation agreed bit-for-bit on all **10,240** shared channel samples across the five test blocks. At the longer lengths the baseline is the 16× extension. The exact copy phase passed for every variant and worker count, including the ragged 137-frame block. The new kernel also reproduced the full 65,537-tap stereo impulse and drain exactly on one, two and four workers. [Complete impulse checks](apple_m1_16x/amx/impulse.csv) [Production comparison driver](apple_m1_16x/amx/production.rs) · [Recorded NEON source digest](canonical_reuse/provenance.json) · [Numerical checks](apple_m1_16x/amx/residuals.py)

### How the more accurate Accelerate kernel works

The original strided order traverses each long dot product from one edge of the filter, through its center, and out to the other edge. Small late terms can be lost once the partial sum is large. The new kernel splits the symmetric FIR at its center. It reads the stereo history in both directions, reuses one half-bank of coefficients, and mirrors the phase indices for the opposite half. Both BLAS calls now accumulate from the small outer taps toward the large central taps. A short final sum combines the two halves and the residues. The timed implementation includes reversing the history. It calls Apple's public DGEMM interface. [Kernel source](apple_m1_16x/amx/probe.cpp)

Two controls separate the arithmetic effects. The existing folded BLAS kernel matched the outside-in NEON peak and RMS at all three lengths in the main table. Also, splitting the original strided million-tap dot products into 128-term partial sums lowered peak error to **1.85e−15**, at **24.80 ms** per block on one worker. Using 32-term partials gave **1.28e−15** at **45.62 ms**. Taking advantage of FIR symmetry and accumulation order gave a better measured speed–accuracy combination here. [Accuracy controls](apple_m1_16x/amx/residuals.csv) · [Timing controls](apple_m1_16x/amx/timing.csv)

## How much do more workers help?

The base M1 has a four-core performance cluster and a four-core efficiency cluster. Published work identifies a shared AMX coprocessor for each cluster. That predicts diminishing returns when several workers request matrix work from the same cluster. A complete FIR also moves data, prepares calls and writes output, and the scheduler can use both clusters. [M1 architecture study](https://doi.org/10.62056/a3txommol) · [Local CPU topology](apple_m1_16x/amx/topology.csv)

| Original strided FIR at 1,048,577 taps | 1 worker | 2 workers | 4 workers |
|---|---:|---:|---:|
| Hot-input FIR, ms per block | 18.04 | 15.77 | 12.69 |
| Speed relative to one worker | 1.00× | 1.14× | 1.42× |
| Resident matrix-only control, ms per block | 11.86 | 10.49 | 10.45 |
| Streaming P-core CPU seconds per wall second | 1.00 | 1.00 | 1.49 |
| Streaming E-core CPU seconds per wall second | <0.01 | 0.54 | 1.13 |

The first three rows use the matched timing series. The last two use separate unpaced streaming runs, averaging two process-accounting measurements. macOS recorded user plus system time on P cores and total CPU time, allowing E-core time to be calculated by difference. On four workers, the strided filter consumed about **2.62 CPU-seconds per wall second**. The observer also saw individual workers migrate. The single worker was observed on CPU IDs 4–7; the four-worker configuration visited IDs 0–7. CPU time by cluster measures scheduler occupancy. It cannot attribute a particular share of the speedup to each matrix unit. [Process accounting](apple_m1_16x/amx/streaming.csv) · [Thread samples](apple_m1_16x/amx/profiles.txt) · [Apple XNU counter definitions and checks](https://github.com/apple-oss-distributions/xnu/blob/main/tests/recount/recount_tests.c)

The caller and each helper set and verified the single-threaded BLAS policy on their own thread. Across the live strided profiles, the process had exactly **2, 3 and 5 threads** at every census, including one diagnostic observer. This supports the reported application worker counts and found no persistent hidden BLAS pool for these shapes. The resident matrix-only control gained just **0.4% throughput from two workers to four**. Over the same step, the complete strided FIR gained about **24% throughput**. Shared AMX strongly limits scaling of the matrix work itself. More workers can still buy meaningful playback headroom. [Apple's per-thread BLAS policy](https://developer.apple.com/documentation/accelerate/blassetthreading%28_%3A%29) · [Census and samples](apple_m1_16x/amx/profiles.txt) · [Matrix and FIR scaling](apple_m1_16x/amx/timing.csv)

### Buffered playback check

At **1,048,577 taps on two workers**, the outside-in Accelerate filter averaged **78.9% and 79.3%** of the 21.33 ms period in two eight-second streaming runs. The worst release-to-completion delays were 76 and 101 ms. One worker took 88.2% and 95.9%. I would use two workers at this length to leave room for scheduling variation. [Paced repeats](apple_m1_16x/amx/streaming.csv)

At **1,572,865 taps on four workers**, the outside-in kernel used **98.9% and 104.0%** of the period, reaching 235 and 348 ms of required prefill. The original strided kernel used 100.6% and 108.6% in those repeats. The earlier one-minute original run did keep pace at 97.6%. Together these place 1.57 million taps at the edge of this Mac's observed capacity. A larger buffer can absorb temporary stalls but sustained demand above 100% eventually drains it. [Paced repeats](apple_m1_16x/amx/streaming.csv) · [Earlier minute](apple_m1_16x/minute.csv)

For this M1 music-playback experiment, I would use the **outside-in Accelerate layout** for very long 16× filters. At a million taps its single-worker hot-input penalty was about **5.5%** in the matched follow-up, and at 1.57 million taps the one-worker measurements were within **1%** of the original strided layout. At the shorter 65,537-tap setting, the new layout took **2.02 ms** versus **1.24 ms** for the original Accelerate path. The absolute compute demand is low enough there to choose on other grounds. The Pi implementation and physical DAC path were outside this follow-up. [Paired measurements](apple_m1_16x/amx/wings-timing.csv) · [Reproduction instructions](apple_m1_16x/amx/README.md)
