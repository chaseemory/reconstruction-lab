# Reproduce or inspect The Final Four

## Use the published evidence

The [comparison table](comparison.csv) includes both absolute stationary noise and end-to-end timing. The [coverage table](coverage.csv) identifies original and new observations. The signed case data and [feature reader](inspect_case.py) allow independent comparisons without running the native quantizer again. Keep the chapter in the Reconstruction Lab tree so the reader can resolve its historical dependencies.

Use Python 3.14+ with the standard-library zstd module, NumPy, SciPy, mpmath and Matplotlib. From this directory, run the following commands. The default case is a 768 kHz, 32-bit Deep protected-source observation. The word check independently decodes and compares the signed records and takes longer than the ordinary digest audit.

```sh
python3 evidence.py
python3 inspect_case.py --shape background --band 5000 --offset 44 --seed 11 --profile Deep --view protected-source
python3 evidence.py --words
```

A new implementation can instead start with the [standalone scalar reference, bank archive and vectors](implementation/README.md). Each reference output code sequence has a little-endian signed int32 SHA-256 digest. The selection key includes the actual significant word depth.

### Reproduce the temporal comparison across bandwidths

Run `python3 temporal_boundaries.py` here to write the [full-precision CSV](temporal-boundaries.csv) and [figure](figures/temporal-boundaries.png) and print the historical tables. The extractor selects the four named views and principal features from the five-waveform common populations. It checks RMS and population fields against the chapter's comparison, attribution and correspondence tables. The two stages are total displacement from the analytical reference and the incremental displacement from Standard. Both the 141-case and complete 1,647-case cohorts use seeds 11, 97 and 541.

Use `python3 temporal_boundaries.py --check-records` to also recompute counts, RMS, median absolute and maximum absolute displacement directly from the saved signed root records at both rates and depths. The check reports Standard's historical crest RMS for the intersection across all four views on standard error. It reads existing observations and requires no native rendering. [Extraction and record checks](temporal_boundaries.py)

## Recompute the experiment

Use a separate working copy. Follow **Native dependencies** in the [Lab XI reproduction guide](../REPRODUCE.md) for the MPFR/GMP analytical oracle, archived Standard convolution, Boost-based independent meter and temporary directory environment. Use the archived research sources and an FP64-FMA-capable compiler. Set the numerical libraries to one thread per process. The local reference machine is an Apple M1. The [evidence manifest](fingerprints.json) records dependency versions, primary source hashes and hashes of every published Part II file and reused observation shard.

The freeze step selects saved recipes and checks bank identities. The planner matches existing Lab X and XI observations by case, view, rate, depth, seed and profile. The executor skips completed measurement shards. To regenerate a particular shard, move both its compressed record and any local NPZ copy aside in the disposable checkout. Packing is lossless and verifies the round trip. Signed-residual generation also checkpoints per stimulus and offset.

```sh
python3 freeze.py
python3 gauntlet.py --plan
python3 gauntlet.py --workers 4
python3 pack.py
python3 spectral.py
python3 four_controls.py
python3 four_controls.py --echo
python3 isolated_views.py
python3 extra_seeds.py
python3 lifecycle.py
python3 rail_tests.py
python3 switch_trials.py
python3 source_meter.py
python3 arithmetic.py
python3 benchmark.py
python3 residuals.py --workers 3
```

For public analytical fixtures run `python3 delivered.py` and `python3 inputs.py` in the working copy. To reproduce private music rows as well, set `IX_MUSIC` to the authorized Lab IX directory containing the checked post-PEQ arrays and pass `--music /path/to/music.json` to both commands. The private list uses the Lab VIII ordering and supplies local media paths, start times and sample rates. Decoding uses ffmpeg and verifies the historical decoded hashes. Six original excerpts have 44.1 kHz inputs and one has a 48 kHz input. An analytical-only rerun writes a reduced table. Preserve the published music summaries separately if the licensed sources are unavailable. [Fixture identifiers and hashes](inputs.csv)

```sh
python3 analysis.py
python3 report_data.py
python3 report_data.py --seeds
python3 figures.py
python3 detail_figures.py
```

Use `evidence.py --seal` only to fingerprint an intentionally new run in a separate directory. Timing costs depend on the machine and run. Retain the published manifest as an independent comparison.

## Data layout

| Data | Interpretation |
|---|---|
| [Schedule](schedule.json), [coverage](coverage.csv), [new observation records](records/) | Missing-only work plan, provenance and losslessly compressed arrays. The signed timing arrays retain geometry, orientation, root status and prediction. Original measurements remain in the parent investigations. |
| [Signed residual archive](signed-residuals/) | Analytical high/low words, actual Standard words and signed PCM code offsets. The index includes depth, rate, guard, seed, profile and code hash. |
| [Timing](timing.csv), [per seed](per-seed.csv), [per stimulus](per-stimulus.csv), [correspondence](correspondence.csv) | Individual and common feature populations, absolute and incremental shifts, tails, conditioning and unresolved outcomes. |
| [Waveforms](waveform.csv), [attribution](attribution.csv), [closure](closure.csv) | Interpolation, quantizer and total residuals, cross terms and relative contributions. |
| [Measured streams](stream-results/), [Deep meter](source-meter-seeds.csv) | Actual PSD arrays, per-seed powers, coherent projections, pairwise integer histograms and nonlinear controls. |
| [State bounds](section-bounds.csv), [rail tests](rail-probes.csv), [vectors](implementation/vectors.json) | Bounded and observed behavior, channel and transport tests, exact binary64 input words and expected stereo codes. |
| [Figures](figures/) | Full and projected timing, continuous NTF and measured spectra, cumulative moments, transient envelopes, pairwise differences and implementation costs. |
