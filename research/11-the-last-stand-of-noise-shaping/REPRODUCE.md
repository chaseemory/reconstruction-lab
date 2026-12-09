# Reproduce Lab XI

## Read or check the results

Start with [operating-points.csv](operating-points.csv) for both depths and rates. The timing columns are RMS seconds on matched historical features. The absolute stationary noise columns use dBFS relative to full-scale peak. [Pooled budget endpoints](pooled-budgets.csv) identify the actual source checkpoint, row, order and coefficient digest for each finite winner. The same normalized bank can appear at both rates. [The manifest](manifest.csv) includes the archived Lab IX/X controls, including records 3 and 39. The nearest and unquantized controls have no white-innovation NTF.

Use an Apple Silicon Mac with Python 3.14 or newer, NumPy, SciPy, mpmath, Matplotlib and Apple clang. Earlier chapters supply the native bridge and analytical reference. The [content inventory](fingerprints.json) gives the versions used for the archived run. From this chapter in a complete Research Lab checkout:

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 audit_xi.py
```

This checks local and upstream SHA-256 digests, bank identities, all record populations, signed energy closure, protected and full views, rejected root statuses and numerical tolerances. A native spot replay additionally requires the native build below. It re-renders the single-section candidates against the archived full and projected measurements.

```sh
python3 replay_xi.py
```

The [observations directory](observations/) contains 436 compressed NumPy shards. Paths have the form `observations/<full-or-protected>/<cohort>/<chunk>/<shape>-<band>-<output-rate>.npz`. The keys index offset in 256ths of an input interval, true output bits, bank, seed and view. Each shard contains field names, stage-specific waveform metrics and a signed timing array for every requested feature. Status zero means matched. Other statuses preserve missing, multiple, absent-reference, unresolved and wrong-orientation cases. Lab X’s matching case supplies the unquantized Standard shift, ideal anchors and archival comparison designs. Deterministic controls use seed zero. Primary aggregate tables use seeds 11, 97 and 541. Extra case seeds remain in the shards. [Timing and moments](moment-predictions.csv) · [All correspondence counts](correspondence.csv) · [Aggregation code](aggregate_xi.py)

```python
from pathlib import Path
import numpy as np

path = next(Path("observations/full/single-section/0").glob("background-5000-768000.npz"))
with np.load(path) as case:
    print(case.files)
    print(case["names"], case["views"], case["keys"].shape)
    rows = (case["keys"][:, 1] == 32) & (case["keys"][:, 3] == 11)
    print(case["timing"][rows][:3])
```

## Native dependencies

Use a disposable checkout for regeneration. Keep a copy of the published fingerprints and outputs for comparison. Existing matching build directories can be reused. Otherwise build the original reference and convolution engines and independent meter with Homebrew MPFR, GMP and Boost headers installed. The benchmark and Lab IX bridge compile from their archived sources. The following paths assume the public chapter layout.

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
export GAUNTLET_TMP="$(mktemp -d)"
export MPLCONFIGDIR="$(mktemp -d)"
export IX3_METER="$GAUNTLET_TMP/meter"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 ../06-why-accurate-samples-can-shift-a-transient/build_vi.py
c++ -O3 -std=c++17 -I/opt/homebrew/include ../09-the-quantizer-strikes-back/part-iii/meter.cpp -o "$IX3_METER"
python3 replay_xi.py
```

## Regenerate the search

Run the commands in chapter order. Completed order/rate search blocks, local starts, seed arrays and timing shards are reused. For an independent full run, move the `checkpoints` and `observations` directories aside in the disposable checkout, then create empty directories with those names. No preexisting Lab X timing observations need to be regenerated.

```sh
python3 ideal.py
python3 limits_xi.py
python3 inverse_xi.py
python3 peakbounds.py
python3 shelf_search.py
python3 rational_fit.py
python3 elliptic_xi.py
python3 pole_search.py
python3 select_xi.py
python3 challengers.py
python3 verify_xi.py
python3 frontier_xi.py
python3 recheck_xi.py
python3 pooled_xi.py
python3 absolute_targets.py
```

The [checkpoints](checkpoints/) preserve all shelf grid rows, Laguerre/FIR numerator solutions, local refinements, rejected nonlinear fits and extended seed trials. Each array supplies its field names. [Ideal budgets](ideal.csv), [peak caps](peak-bounds.csv), [finite frontiers](frontier.csv), [dense endpoint checks](verified-budgets.csv) and [pooled endpoints](pooled-budgets.csv) are different stages of verification. The three bank selections are [first cohort](frozen-banks.json), [Schur challengers](challengers.json) and [single biquads](one-section.json). Load their SOS coefficients directly to replay a frozen design regardless of subsequent optimizer or library changes.

## Regenerate measurements and figures

```sh
python3 measure_xi.py
python3 robustness_xi.py
python3 gauntlet_xi.py --workers 3
python3 gauntlet_xi.py --expanded --workers 3
python3 gauntlet_xi.py --challengers --workers 3
python3 gauntlet_xi.py --single-section --workers 3
python3 seeds_xi.py
python3 aggregate_xi.py
python3 bench_xi.py
python3 costs_xi.py
python3 plots_xi.py
python3 detail_plots.py
```

The analytical work runs without private recordings. To include the original two stationary music controls set `IX_MUSIC` to a directory containing the two Lab IX `music-<id>.npy` files identified by that chapter’s `music-sources.csv`. The program verifies the decoded/processed array hash before use. Without those files it produces a smaller stationary table. For the separate seven un-EQ’d excerpts run `python3 music_xi.py /path/to/original-manifest.json` with the original Lab VIII private manifest, recordings and FFmpeg. The public [music results](music.csv) use Standard's FP64 samples as the reference. A public-only regeneration should retain the original published music aggregates separately.

The production decision uses the complete archived cohort, including original private-music summaries. The full coverage audit deliberately detects a rebuild missing these rows. Machine-dependent benchmark times and optimizer trajectories can vary. Keep the published content seal as the reference for archive verification. Sealing a separately completed experiment with `python3 audit_xi.py --seal` records that experiment’s environment and hashes.
