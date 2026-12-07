# Specifications by conversion

**Post-review decision, December 6, 2026.** Use β=36 on one worker, with the directly rounded sum/difference kernel and redundant tile check removed for primary 4×, and the original folded kernel for 2×. The original β=35 experiments below remain the historical baseline. [Final addendum](../FINAL_REPORT.md#post-review-addendum) · [Adversarial review response](../OPUS_REBUTTAL.md)

Each column is a proposed conversion using one worker as the starting point. Time and error figures use one common delay-aligned reference. Pulse duration scales with input rate. Absolute runtime errors use digital peak one. Native timing covers 18,000 period-paced blocks per conversion with 128 PEQ bands, one 120 Hz edit stream and 24-bit quantization. The longer primary trials are reported separately.

## Filter and transition

| Quantity | 44.1 → 88.2 kHz | 48 → 96 kHz | 44.1 → 176.4 kHz | 48 → 192 kHz | 88.2 → 176.4 kHz | 96 → 192 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Factor | 2× | 2× | 4× | 4× | 2× | 2× |
| Prototype taps | 16,385 | 16,385 | 16,385 | 16,385 | 8,193 | 8,193 |
| Nonzero products before folding, by phase | 1 / 8192 | 1 / 8192 | 1 / 4096 / 4096 / 4096 | 1 / 4096 / 4096 / 4096 | 1 / 4096 | 1 / 4096 |
| Active / copied phases | 1 / 1 | 1 / 1 | 3 / 1 | 3 / 1 | 1 / 1 | 1 / 1 |
| Cutoff at input Nyquist, Hz | 22,050 | 24,000 | 22,050 | 24,000 | 44,100 | 48,000 |
| Passband edge, Hz | 21,988.09 | 23,932.62 | 21,926.18 | 23,865.23 | 43,852.37 | 47,730.47 |
| Nyquist preserved | 99.719% | 99.719% | 99.438% | 99.438% | 99.438% | 99.438% |
| Stopband edge, Hz | 22,111.91 | 24,067.38 | 22,173.82 | 24,134.77 | 44,347.63 | 48,269.53 |
| Transition below / above Nyquist, Hz | 61.91 / 61.91 | 67.38 / 67.38 | 123.82 / 123.82 | 134.77 / 134.77 | 247.63 / 247.63 | 269.53 / 269.53 |
| Total transition, Hz | 123.82 | 134.77 | 247.63 | 269.53 | 495.26 | 539.06 |
| Group delay, ms | 92.88 | 85.33 | 46.44 | 42.67 | 23.22 | 21.33 |

## Response and error

| Quantity | 44.1 → 88.2 kHz | 48 → 96 kHz | 44.1 → 176.4 kHz | 48 → 192 kHz | 88.2 → 176.4 kHz | 96 → 192 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Absolute ripple upper bound, dB | 7.413e-16 | 7.413e-16 | 8.451e-16 | 8.451e-16 | 7.135e-16 | 7.135e-16 |
| Minimum stop attenuation, dB | 321.37 | 321.37 | 320.10 | 320.10 | 321.70 | 321.70 |
| Passband-input worst image, refined dB | -321.39 | -321.39 | -320.12 | -320.12 | -321.72 | -321.72 |
| Full-input worst image limit, dB | −6.02 | −6.02 | −6.02 | −6.02 | −6.02 | −6.02 |
| Desired gain halfway from pass edge to Nyquist | 0.999204 | 0.999204 | 0.999204 | 0.999204 | 0.999204 | 0.999204 |
| Desired attenuation halfway / at Nyquist limit, dB | 0.00692 / 6.02060 | 0.00692 / 6.02060 | 0.00692 / 6.02060 | 0.00692 / 6.02060 | 0.00692 / 6.02060 | 0.00692 / 6.02060 |
| Combined RMS error at that point | 1.126e-03 | 1.126e-03 | 1.126e-03 | 1.126e-03 | 1.126e-03 | 1.126e-03 |
| Desired gain / combined RMS error at Nyquist limit | 0.500 / 0.707 | 0.500 / 0.707 | 0.500 / 0.707 | 0.500 / 0.707 | 0.500 / 0.707 | 0.500 / 0.707 |
| Peak broadband pre/post echo, dB re probe | -352.2 | -352.2 | -355.7 | -355.7 | -357.1 | -357.1 |
| Peak lag / 95% energy radius, ms | 0.170 / 0.057 | 0.156 / 0.052 | 0.255 / 0.340 | 0.234 / 0.312 | 0.119 / 0.057 | 0.109 / 0.052 |
| Baseband residual energy ratio, dB | -328.3 | -328.3 | -342.5 | -342.5 | -336.8 | -336.8 |
| Pi peak arithmetic error, music / noise | 2.47e-17 / 1.60e-16 | 2.47e-17 / 1.60e-16 | 5.61e-17 / 9.62e-17 | 5.61e-17 / 9.62e-17 | 3.94e-17 / 1.74e-16 | 3.94e-17 / 1.74e-16 |

## Storage and physical Pi cost

| Quantity | 44.1 → 88.2 kHz | 48 → 96 kHz | 44.1 → 176.4 kHz | 48 → 192 kHz | 88.2 → 176.4 kHz | 96 → 192 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Dense file / packed half, KiB | 128.0 / 32.0 | 128.0 / 32.0 | 128.0 / 48.0 | 128.0 / 48.0 | 64.0 / 16.0 | 64.0 / 16.0 |
| Shared history including input block, KiB | 129.0 | 129.0 | 64.5 | 64.5 | 65.0 | 65.0 |
| Two-thread CPU, main / helper core fractions | 0.267 / 0.182 | 0.287 / 0.198 | 0.328 / 0.243 | 0.354 / 0.263 | 0.346 / 0.194 | 0.374 / 0.212 |
| Two-thread CPU, one-core equivalents | 0.449 | 0.484 | 0.571 | 0.617 | 0.540 | 0.586 |
| Median / P99 work, µs | 393.8 / 631.0 | 392.5 / 406.3 | 251.0 / 269.6 | 250.2 / 268.7 | 261.4 / 280.5 | 260.4 / 272.1 |
| P99 compute headroom per output block | 56.5% | 69.5% | 62.8% | 59.7% | 61.3% | 59.2% |
| Maximum observed work, µs | 4527.9 | 1536.7 | 333.0 | 2795.3 | 509.0 | 2200.1 |
| Two-period late blocks / 20 ms late blocks | 164 / 0 | 1 / 0 | 0 / 0 | 7 / 0 | 0 / 0 | 1 / 0 |
| Minimum modeled 20 ms reserve remaining, ms | 12.53 | 15.73 | 17.10 | 15.13 | 17.07 | 15.74 |

## Same coefficients on a single Pi worker

| Quantity | 44.1 → 88.2 kHz | 48 → 96 kHz | 44.1 → 176.4 kHz | 48 → 192 kHz | 88.2 → 176.4 kHz | 96 → 192 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Single-thread CPU, one-core equivalents | 0.425 | 0.464 | 0.527 | 0.575 | 0.498 | 0.538 |
| Median / P99 work, µs | 616.4 / 631.3 | 618.9 / 650.1 | 380.4 / 397.6 | 381.0 / 398.9 | 358.5 / 378.0 | 357.2 / 374.2 |
| P99 compute headroom per output block | 56.5% | 51.2% | 45.2% | 40.2% | 47.9% | 43.9% |
| Maximum observed work, µs | 707.2 | 795.4 | 489.4 | 439.0 | 495.0 | 413.6 |
| Two-period late blocks / 20 ms late blocks | 5 / 0 | 3 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Maximum modeled queue requirement, ms | 4.04 | 5.83 | 3.01 | 2.49 | 3.51 | 2.48 |

All six use centered Kaiser β=35, exact phase-zero copy and the four-instant rotating-register stereo kernel. Packed half is the coefficient working set the selected kernel reads. The comparison harness also retains its full reference and dispatch tables. Each worker has 2 KiB of output scratch. All use S24_LE on this HAT. Recommendations for the two base-rate 2× modes share one array, both 4× modes share one array, and both high-input 2× modes use the even subset of the 4× array.

[Machine-readable specifications](specifications.json) · [Two-worker trials](../phase3_pi4_benchmarks/final.csv) · [One-worker trials](../phase3_pi4_benchmarks/single-core.csv) · [Choice of workers and conservative fallback](FINDINGS.md)

## Primary conservative and aggressive alternatives

Both use 48 → 192 kHz, β=35, a 24 kHz cutoff, 32 input frames per call, three active branches and one exact delayed copy. The proposed 16,385-tap intermediate point appears above. The 8,193-tap arithmetic figures use the M1 192-bit comparison. Its full output and digest matched the variable-block Pi render. The 32,769-tap figures use the Pi comparison. Long-run times include 128 input-rate PEQ bands, intermittent diagonal edits and 24-bit conversion.

| Quantity | 8,193 taps, one worker | 32,769 taps, two workers |
|---|---:|---:|
| Nonzero coefficients per phase | 1 / 2048 / 2048 / 2048 | 1 / 8192 / 8192 / 8192 |
| Pass / stop edge, Hz | 23,730.47 / 24,269.53 | 23,932.62 / 24,067.38 |
| Preserved input Nyquist | 98.877% | 99.719% |
| Guard each side / full transition, Hz | 269.53 / 539.06 | 67.38 / 134.77 |
| Peak absolute passband bound, dB | 7.2063e-16 | 9.2240e-16 |
| Stopband attenuation lower bound, dB | 321.64 | 320.00 |
| Worst passband-limited / full-band image, dB | -321.65 / −6.02 | -320.01 / −6.02 |
| Desired gain / combined residual, Nyquist limit | 0.500 / 0.707 | 0.500 / 0.707 |
| Desired gain / combined residual halfway to Nyquist | 0.999204 / 1.126e-03 | 0.999204 / 1.126e-03 |
| Projected broadband pre/post peak, dB | -356.7 | -352.3 |
| Peak lag / 95% energy radius, ms | 0.245 / 0.062 | 0.151 / 1.193 |
| Peak arithmetic error on music / noise | 3.81e-17 / 1.63e-16 | 4.43e-17 / 1.60e-16 |
| Intrinsic group delay, ms | 21.33 | 85.33 |
| Active coefficients / history including block, KiB | 24 / 32.5 | 96 / 128.5 |
| Median / P99 / maximum work, µs | 214.3 / 225.4 / 313.3 | 418.9 / 430.8 / 2544.2 |
| Average CPU, one-core equivalents | 0.326 | 1.094 |
| Two-period late blocks / 20 ms late blocks | 0 / 0 | 6 / 0 |
| Maximum modeled queue required, ms | 2.78 | 4.61 |
