# Higher-bandwidth stereo 16× on one Raspberry Pi 4 core

**The widest qualified design preserved 98.85% of input Nyquist.** It used 84.6% of a single Cortex-A72 core in its long trials. At the half-core operating point, the widest qualified design preserved 98.09%. Every profile below meets the −330 dB coefficient ceiling after direct packing at 2×, 4×, 8× and 16×. These were paced stereo 48 → 768 kHz computations on physical hardware. End-to-end DAC playback with the application and PEQ workload remains unqualified.

Moving from the half-core to the 85% class adds 182.4 Hz of certified passband at 48 kHz input and costs 32.9 percentage points of CPU. The step from the 75% to the 85% class buys 28.8 Hz.

## Operating points

Each percentile pools the two or more long trials for that profile and block size. CPU is process CPU time divided by audio time. Block completion starts at the scheduled release and includes late wake-ups, stereo history movement and direct FP64 interpolation. The acceptance check also examines every eligible shorter trial at the selected block size. Eligible trials comprise the initial baseline and compiler-monitored repeats. The contention section retains the results under competing load. Times below are microseconds.

| Target | Certified Nyquist | 48 kHz pass edge | 16× taps | Block (input frames) | Long-trial CPU, mean / worst run | P99 | P99.9 | Maximum | Misses / blocks |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 50% | 98.09% | 23,541.6 Hz | 19,777 | 256 | 51.75% / 51.94% | 2,991 | 3,077 | 4,634 | 0 / 50,625 |
| 65% | 98.56% | 23,654.4 Hz | 25,825 | 512 | 66.65% / 66.87% | 7,414 | 7,514 | 8,904 | 0 / 16,876 |
| 75% | 98.73% | 23,695.2 Hz | 29,441 | 128 | 76.05% / 76.12% | 2,159 | 2,200 | 2,589 | 0 / 67,500 |
| 85% | 98.85% | 23,724.0 Hz | 33,057 | 512 | 84.64% / 84.67% | 9,417 | 9,552 | 10,260 | 0 / 16,876 |

A tier permits up to two percentage points above its named CPU budget. Each eligible run must finish 99.9% of its blocks within 90% of the period, with zero observed misses. At 128, 256 and 512 input frames the periods are 2,666.7, 5,333.3 and 10,666.7 µs. One CPU core serviced the benchmark at normal Linux priority. The Pi reported a performance governor, a 1.5 GHz maximum and a single hardware thread for core 2. The kernel warms up on 16 blocks before measurement. [Core topology](pi-topology.json) · [All trial timings](trials.csv) · [Raw traces and host records](results/)

| Budget | Long seconds | Worst P99.9 headroom, eligible trials at chosen block | Slack at worst observed block, eligible trials | Widest strictly under budget, long-qualified | Widest strictly under budget, including short trials |
|---:|---:|---:|---:|---:|---:|
| 50% | 270 | 41.8% | 700 µs | — | 98.03% (128 frames) |
| 65% | 180 | 29.5% | 1,763 µs | 98.09% (256 frames) | 98.49% (128 frames) |
| 75% | 180 | 17.3% | 77 µs | 98.56% (512 frames) | 98.60% (128 frames) |
| 85% | 180 | 10.2% | 407 µs | 98.85% (512 frames) | 98.85% (512 frames) |

The strict columns cover measured configurations with available evidence. A lower tier can be the highest strictly qualified point when the next higher recipe received a short screen or exceeded the strict ceiling. [Per-block-size comparisons](streaming.csv) · [Monitored selection rules](controlled.py) · [Initial trial order](qualify.py)

The 97 hardware trials contained 819,755 timed stereo blocks. Boundary temperature readings ranged from 63.8 to 84.2 °C. Observed boundary CPU frequencies in MHz were 1500. These snapshots do not resolve within-block clock changes.

## Where scheduling margin ran out

The 99% design missed 148 releases in 20 seconds and averaged 97.0% CPU. At the opposite extreme, the 98.25% recipe averaged 57.4% and still missed 1 deadline in screening. Its slowest block began 1,752 µs after release and took 1,598 µs from wake to finish. Mean CPU alone cannot qualify a block size.

During the second 98.09% / 256-frame confirmation, a separate Contour Rust build started. A host snapshot found rustc at 264% CPU, 84.7 °C and load average 5.84. The user independently confirmed the build. All records from the start of that trial through the unmonitored interval remain archived as contention or uncertain environmental observations. Earlier baseline misses still count against their configurations. We then repeated the decision with a monitor on core 0 sampling compiler presence once per second, while the FIR remained on core 2. A new trial waited for compiler clearance and two below-78 °C boundary readings. [Classification rule](conditions.py) · [Build observations](build-event.md) · [Per-trial monitor logs](results/controls/)

For the 98.09% / 256-frame trial that straddled the build onset, 14,633 of 16,875 blocks missed their deadlines. P99.9 release-to-finish was 1,271,823 µs against a 5,333 µs period. Missed releases accumulated while the worker fell behind. The slowest individual wake-to-finish work interval was 11,524 µs. In 2 subsequent monitored long trials of that configuration, 0 of 33,750 blocks missed. Thread affinity gives the FIR a fixed physical core. Linux can still schedule other work there. The build overlapped only part of the experiment, so these observations cannot rank other profiles under equivalent compiler load.

The following long-trial combinations crossed the scheduling gate. Wake and work refer to the same slowest block. Work is elapsed time during the kernel and can include preemption. The trace cannot distinguish each source of delay.

| Bandwidth | Frames | Worst individual P99.9 (µs) | Slowest wake + work (µs) | Misses / blocks |
|---:|---:|---:|---:|---:|
| 98.09% | 128 | 1,727 | 2,325 + 1,537 | 4 / 67,500 |
| 98.56% | 128 | 1,997 | 777 + 1,959 | 1 / 90,000 |
| 98.56% | 256 | 3,803 | 1,304 + 4,109 | 1 / 16,875 |
| 98.71% | 128 | 2,232 | 912 + 2,128 | 2 / 90,000 |
| 98.85% | 128 | 2,519 | 1,247 + 2,490 | 11 / 90,000 |
| 98.85% | 256 | 4,808 | 178 + 4,895 | 0 / 33,750 |

Block size does not increase monotonically down the recommendation table. At 128 frames, the 98.71% and 98.73% designs recorded 2 / 90,000 and 0 / 67,500 long-trial misses, respectively. These are separate finite observations of Linux scheduling. They establish the measured margins for each configuration, with no evidence that adding taps improves scheduling reliability.

## Requested bandwidths

The two short 128-frame runs per row screened the seven requested bands under identical conditions. The two dB columns bound absolute passband error relative to unity and stopband leakage across all frequencies in the specified bands and all four factors. At −330 dB the linear amplitude ceiling is 3.1623 × 10⁻¹⁷. The wider edge column was independently certified for the same coefficient bytes. Each stop edge is the reflection of the pass edge around input Nyquist.

| Requested | Certified wider edge | K | Kaiser β | 16× taps | Pass / stop bound at requested edge (dB) | Worst CPU | Worst P99.9 finish (µs) | Misses / 7,500 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 95% | 95.07% | 506 | 39.3125 | 8,097 | -332.00 / -330.49 | 22.46% | 736 | 0 |
| 97% | 97.03% | 794 | 37.0 | 12,705 | -330.54 / -330.16 | 34.18% | 1,024 | 0 |
| 98% | 98.03% | 1190 | 36.75 | 19,041 | -330.84 / -330.02 | 49.69% | 1,520 | 0 |
| 98.25% | 98.29% | 1380 | 36.96875 | 22,081 | -330.69 / -330.69 | 57.41% | 1,743 | 1 |
| 98.5% | 98.52% | 1584 | 36.65625 | 25,345 | -330.34 / -330.34 | 65.57% | 1,877 | 0 |
| 98.75% | 98.76% | 1900 | 36.96875 | 30,401 | -331.85 / -330.17 | 78.33% | 2,223 | 0 |
| 99% | 99.00% | 2360 | 36.75 | 37,761 | -332.06 / -330.78 | 97.08% | 2,721 | 148 |

The 95%, 97%, 98% and 99% recipes regenerated the earlier raw and packed hashes. Further Kaiser searches placed intermediate recipes around the measured CPU budgets. We extended each successful closed interval in 0.01-percentage-point steps near its measured edge. The highest bandwidth here refers to the designs and block sizes tested. Other β values or supports may improve the frontier.

With K input-frame intervals and interpolation factor L, each prototype has LK+1 coefficients, K/2 frames of group delay, and K(L−1) folded stereo products per input frame. The identical input-time support applies to both sample-rate families. We generated one 224-bit master per recipe, rounded packed sums and differences directly, and selected exact lower-factor subsets. The direct outside-in NEON kernel copies original sample positions. A double-double grid, inter-bin enclosure and independent MPFR edge and extremum checks certify the effective packed FIR. Independent 80-decimal coefficient regeneration, packed-word checks and native impulses cover the shortlisted families. [All recipes, edges, delay and storage](recipes.csv) · [Certificates and hashes](designs/) · [Finalist banks](banks/)

### Reproducing the four finalists

| Certified Nyquist | K | Exact Kaiser β | Pass / stop bound (dB) | Pass → stop, 48 kHz (Hz) | Group delay at 48 kHz (ms) |
|---:|---:|---:|---:|---:|---:|
| 98.09% | 1236 | 36.90625 | -330.07 / -330.68 | 23,541.6 → 24,458.4 | 12.875 |
| 98.56% | 1614 | 36.375 | -330.40 / -330.94 | 23,654.4 → 24,345.6 | 16.812 |
| 98.73% | 1840 | 36.59375 | -330.91 / -330.64 | 23,695.2 → 24,304.8 | 19.167 |
| 98.85% | 2066 | 37.25 | -330.57 / -330.30 | 23,724.0 → 24,276.0 | 21.521 |

![Measured CPU cost and release-to-finish latency](pi-streaming.png)

## Reconstruction at the edge

The seven-tone analytical burst puts its highest occupied line exactly at each finalist’s certified edge. The first three error columns below are RMS amplitudes in units of 10⁻¹⁸ full scale at a fixed fractional shift (44/256 input samples). The signed MPFR stage contributions include correlations. The effective coefficient term includes the effects of rounding and direct packing. The last two columns report median full-period waveform RMS across eight shifts in the same units.

| Bandwidth | Finite FIR | Effective coefficients | FP64 arithmetic | Candidate waveform | 65,537-tap reference waveform |
|---:|---:|---:|---:|---:|---:|
| 98.09% | 2.56 | 10.45 | 35.68 | 31.91 | 32.04 |
| 98.56% | 6.09 | 6.84 | 42.01 | 34.45 | 34.12 |
| 98.73% | 3.83 | 7.23 | 38.88 | 34.86 | 35.10 |
| 98.85% | 1.54 | 11.20 | 37.32 | 35.98 | 36.01 |

At 16×, finite approximation was smaller than both effective coefficient rounding and runtime arithmetic in **32 of 32** in-band stimulus/profile comparisons. Its largest ratio to runtime arithmetic was 0.15. Across all factors, 109 of 128 comparisons passed that stronger two-part test. The largest finite/arithmetic ratio was 1.18 at 2× on the pair stimulus at 98.73% bandwidth. The −330 dB certificate bounds the combined frequency response. Individual components can cancel, and the ordering of their contributions depends on the spectrum and interpolation phase. [Signed-stage RMS comparisons](stage-comparison.csv) · [Full numerical summary](numerical.csv)

The exact-edge 16× stage test also varied the burst across eight fractional shifts. Finite error remained below runtime arithmetic in 32/32 comparisons and below both arithmetic and effective coefficient error in 28/32. Every shift used the same sample-index selection rule.

At K=1,614 the 98.56% candidate came closest to a crossover on the exact-edge burst. A fixed-support control screened 49 β values from 36 to 37.5 at this same bandwidth. The selected β=36.375 was the sole four-factor certificate in that search. [Matched-support window control](margin-control.csv)

![Measured exact-edge error components](exact-edge-stages.png)

| Bandwidth | Worst projected pre/post echo (dB) | Integrated projected energy, 16× (FS²·s) | Worst 16× crest displacement (as) | Worst 16× zero displacement (as) |
|---:|---:|---:|---:|---:|
| 98.09% | -346.74 | 1.32e-37 | 1.95 | 0.0107 |
| 98.56% | -348.01 | 7.20e-38 | 1.73 | 0.0182 |
| 98.73% | -344.67 | 1.19e-37 | 1.49 | 0.0165 |
| 98.85% | -342.50 | 1.20e-37 | 1.61 | 0.015 |

The timing maxima cover seven independently synthesized in-band signals at 19 fractional offsets and the exact-edge burst at eight. A periodic trigonometric interpolant of the actual FP64 output locates crests and crossings between output samples. Independent 80-decimal DFT roots on ordinary probes differed by at most 4.82e-30 s. Moving the exact-edge time origin by half a period changed the checked timings by at most 1.52e-30 s. These are numerical feature displacements. The [per-profile records](validation/) also cover rise, decay, half-height width, closely spaced peak separation, derivative error and maximum-slope timing.

Bandwidth remains consequential. On a burst reaching 23,800 Hz, the widest finalist produced 1.94e-07 FS median RMS against the analytical reference, versus 3.88e-17 for the canonical filter at that identical frequency. The passband-projected pulse includes every output image. The stored full-band pulse, trumpet, flat-spectrum and transition measurements show what happens when the input occupies the guard band. In the in-band shared-TPDF experiment 0 of 161,280 paired 24-bit codes differed from the long canonical render. These code counts describe the tested samples and dither seeds.

The numerical suite ran the native FP64 kernel on M1. A separate Pi replay hashed interleaved stereo output including an edge-rich signal, signed zeros and tiny inputs. The Pi and M1 produced identical output bytes for every replayed fixture. [Cross-host hashes](results/fingerprints.json) · [Trial design and observations](NOTES.md) · [Reproduction instructions](REPRODUCE.md)
