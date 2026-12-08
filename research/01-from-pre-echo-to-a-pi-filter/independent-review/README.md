# Independent review experiments (Opus, 2026-12-06)

Evidence for [REPORT.md](REPORT.md). Nothing in the original research
directories was modified. These scripts read the research's coefficient files and
native traces and write only into this directory, its ignored `cache/`, and the
session scratchpad.

## Environment

Apple M1 (the same development host class as the research), Python 3.15 venv with
NumPy 2.5.5, SciPy 1.18.1, mpmath 1.4.1. Rust toolchain from the host. No Pi access
was used in this review.

```
python3 -m venv /path/venv && /path/venv/bin/pip install numpy scipy mpmath
cd research/01-from-pre-echo-to-a-pi-filter/independent-review
CARGO_TARGET_DIR=/path/kt cargo build --release --manifest-path kernels/Cargo.toml
```

`e5_runtime.py`, `e8_coherent.py` and the timing command expect the binary at the
`BIN` path set at the top of those scripts; edit it for your target directory.

## Independence

| Research method | Review method |
|---|---|
| 80-digit mpmath generation (`generate.py`) | 60-digit regeneration with a separately written I₀ power series (`e1`) |
| 160-bit MPFR radix-2 FFT on an integer grid of 64×(N−1) | Double-double (≈106-bit) numpy FFT (`ddfft.py`), half-bin-offset grid of 128×(N−1), mpmath direct sums as spot checks (`e2`, `e2b`) |
| 192-bit MPFR reference, 196 sampled outputs per signal | Dekker exact products + double-double accumulation over **every** output sample (`e5`) |
| MPFR bin DFTs for coherent tones | Double-double bin DFTs (`e8`) |
| Native queue counters | Recomputed from the archived per-block traces (`e7`) |

The kernel under test is a byte-identical copy of `convolution/src/kernel.rs`
(SHA-256 c59511e6…). `kernels/src/sd.rs` is a review prototype, not research code.

## Experiments

| Script | Question | Output |
|---|---|---|
| `e1_coefficients.py` | Symmetry, structural zeros, unit centre, exact rational phase sums, 2×=4×[::2], bitwise regeneration, naive-FP64 generation error | `e1_coefficients.json` |
| `e2_response.py NAME [mult]` | Passband/stopband peaks of stored sets; unrounded-filter and rounding-only contributions | `e2_response.jsonl` |
| `e2b_peak_refine.py` | Golden-section refinement of the 16,385-tap β=35/36 stop peaks with direct sums | `e2b_peak_refine.json` |
| `e3_transition.py` | Desired/image gains near 24 kHz; white-input combined residual; edges at −60/−120 dB | `e3_transition.json` |
| `e4_temporal.py` | Probe bandwidth; matched equiripple/Kaiser pairs under stimuli that do and do not reach the pass edge; faithful-rounding sensitivity | `e4_temporal.json` |
| `e4b_rtn_ensemble.py` | 40 genuine round-to-nearest draws (β±1e−4) per β: projected-pulse residual and stopband spread | `e4b_rtn_ensemble.json` |
| `e5_runtime.py` | Exhaustive arithmetic error of `s4` (4× and 2×) and the sum/difference prototype; copy-phase bit exactness; ragged-block bit identity | `e5_runtime.json` |
| `e6_sd_response.py` | Response of the effective prototype implied by the prototype's rounded p=c1+c3, q=c1−c3 | `e6_sd_response.json`, `e6_m1_timing.csv` |
| `e7_traces.py` | Queue requirement from traces; work spikes vs release delays; temperature trend | `e7_traces.json` |
| `e7b_episodes.py` | Attribution of every late block; phase of work spikes in the 30 s edit cycle | `e7b_episodes.json` |
| `e8_coherent.py` | Coherent-tone images, `s4` vs prototype | `e8_coherent.json` |
| `e9_sinc_fraction.py` | How many stored taps equal the unwindowed sinc, exactly or within a tolerance | `e9_sinc_fraction.json` |
| `e10_flat_windows.py` | Flat-top window families (A flat+half-Kaiser, B rect⊛Kaiser bump, C Kaiser(u^p)) vs Kaiser: guard needed at 160–320 dB and exact-sinc tap fraction, N=4097, 30-digit coefficients, double-double evaluation | `e10_flat_windows.jsonl` |
| `e11_flat_bound.py` | Family C with wider β; minimax-LP bound for ANY window with an exact-sinc central fraction (N=513, 100 dB) | `e11_flat_bound.json` (ignore the family-B φ=0 row: NaN at small β) |

`e4_temporal.py`'s part B (an ensemble that moves a random half of the taps to the
*other* binary64 neighbour) is superseded by `e4b`, which uses genuine
round-to-nearest draws. Both are kept; `e4b` is the one cited.

Run times on the M1: each script is under one minute except `e4b` (≈3 min) and the
first `e2` call per grid size (twiddle generation, cached afterwards).
