# Reproduce Part IV

Run from this directory on an Apple M1 with NumPy, SciPy, mpmath, Matplotlib, a C++17 compiler and Boost headers. The sibling Part III directory supplies the existing shaper, reference banks, finite-precision state certificate, response checks and meter. Its relative layout is required. The optimizer and core numerical experiments use public analytical signals. The two music controls additionally require access to the private post-PEQ caches described in the original chapter. [Original music inputs](../music-sources.csv) · [Prior native and metering setup](../part-iii/REPRODUCE.md)

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MPLCONFIGDIR="${TMPDIR:-/tmp}/reconstruction-mpl"
mkdir -p /tmp/ix3
c++ -O3 -std=c++17 -I/opt/homebrew/include ../part-iii/meter.cpp -o /tmp/ix3/meter
python3 optimize.py
python3 bounds.py
python3 coupled.py
python3 finalist.py
python3 validate.py
python3 timing.py
python3 compare.py
python3 plot.py
python3 ideal_plot.py
```

The analytical stages require no DAC. The native quantizer uses the historical split-FP64 mode 4 with independent full-amplitude non-subtractive TPDF. The C++ compiler disables implicit FMA contraction while preserving the explicit operations in the original kernel. Values in each stored section are in the order [b, c, a, d] for numerator [1, b, c] and denominator [1, a, d]. JSON represents round-trippable binary64 numbers. Section order matters. Use the bank for the actual output rate. Both significant bit depths share its NTF and keep their own PCM scaling.

For the music cohort, set `IX_MUSIC` to the directory containing the original `music-ID.npy` caches. The default is `/tmp/quantizer-ix`. The first catalog entry for each output rate is checked against its archived post-PEQ SHA-256, then its first 163,840 stereo frames feed the quantizer including warmup. Missing private caches skip that signal during a new run. The published archive includes both music records for every compared bank and depth. Only aggregate music measurements are distributed. The saved PSD file contains synthetic multitone noise spectra.

`python3 audit.py` checks the published evidence, including its exact historical inputs, hashes, paired cohorts, conservation of band power and controlled comparisons. Run the audit on the distributed archive before regeneration. Independent optimization or runtime timing on another software version can legitimately change files. The exact versions and selected coefficient identities are in the manifest. Native CPU results describe this M1 run and exclude I/O and pacing.

| Question | Evidence |
|---|---|
| Which banks were tried, including rejected fits? | [72 design trials](search.csv) · [All fitted coefficients and solver returns](search-banks.json) · [Six shortlisted families](finalists.json) |
| What trade-off does each change make? | [Matched consolidated comparison](comparison.csv) · [Spectral powers with all controls](spectral.csv) · [Idealized solutions](ideal-bounds.csv) · [Independent KKT check](kkt-check.csv) · [Coupled power budgets](coupled-bounds.csv) |
| How large are runtime, nonlinear and recovery effects? | [Native runs](runtime.csv) · [Linear models](downstream.csv) · [Nonlinear components](nonlinear.csv) · [Overload pairs](overload.csv) |
| What are the stability and CPU costs? | [Certificates](certificates.csv) · [Individual section bounds](section-bounds.csv) · [Local timing](m1-cost.csv) · [Prior Pi timing reference](../part-iii/worker.csv) |
| What does each spectrum actually look like? | [768 kHz continuous responses](responses-768000.png) · [705.6 kHz continuous responses](responses-705600.png) · [768 kHz measured density](density-768000.png) · [705.6 kHz measured density](density-705600.png) · [Measured synthetic PSD arrays](measured-psd.npz) · [Shoulder diagnostics](shoulders.csv) |

Optional offline Pi timing uses `python3 timing.py --export FRESH_DIRECTORY` to export coefficient text. On an idle authorized Cortex-A72 with the existing Part III benchmark, `python3 pi_cost.py /path/to/part-iii/bench FRESH_DIRECTORY` runs 700 blocks per case without opening an audio device. The published new-bank Pi costs are estimates using [Part III's measured paced rows](../part-iii/worker.csv). The script first uses the median measured occupancy at the same rate, depth and SOS count, or a linear fit in count at that rate and depth if needed. Fit residuals give empirical scale, not confidence limits. Full Attokin playback and formal verification remain follow-up work.
