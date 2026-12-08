# Reproducing the minimum-cost study

Run from this directory on an arm64 Mac. Use the scientific Python environment already described in the [original guide](../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md), including NumPy, SciPy, mpmath and Matplotlib. The native code needs clang++, Accelerate, MPFR and GMP. The build uses the standard Apple Silicon Homebrew include and library prefixes. FFmpeg supplies the decoded trumpet probe. The [published M1 kernel](../03-one-prototype-for-2x-4x-8x-and-16x/runtime.cpp) and [transient estimator](../02-what-a-million-taps-bought/lab.py) are referenced by relative path.

## Verify or derive coefficients

```sh
shasum -a 256 -c banks.sha256
export MINCOST_TMP="$(mktemp -d)"
python3 build.py
python3 replay.py --all
python3 export_bank.py --k 240 --beta 34.75 --quadratic=-0.03125 "$MINCOST_TMP/minimum"
python3 export_bank.py --k 256 --beta 36.6875 "$MINCOST_TMP/guarded"
```

The replay regenerates each published recipe from the table, compares the raw and direct-packed hashes at all four factors, and encloses both bands. A replay without `--all` checks the three primary short-bandwidth cells. The MPFR generator writes the full master, its directly rounded packed panel and the rounding tails into temporary storage. The `subsets` function in [common.py](common.py) selects the lower factors as rows and phase columns of these masters. The [compact banks](banks/) contain little-endian binary64 words.

## Repeat the search

Use a disposable copy of the study and start with a fresh `screen.csv` (move the archived file aside). Search stages append measured rows and the validation stages replace their output tables. Preserve the published tables for comparison. The scratch directory can grow to several GB during the full search.

```sh
python3 search.py pilot
python3 search.py search
python3 search.py refine
python3 local_search.py
python3 polish.py
python3 floor_search.py
python3 verify.py
python3 neighbors.py
python3 minimum_witness.py
python3 kaiser_control.py
python3 taylor_control.py
```

The pilot records the guard needed by each factor family on a coarse grid. The verification pass tries the shorter candidates first and expands the proposed interval to include the exact band edge. A final neighbor pass checks up to five nearby β values at the preceding two even supports, repeating after any success. The parameter sweep and its resulting minimum are empirical.

## Repeat numerical measurements

```sh
python3 kernel.py
python3 families.py
python3 checks.py
python3 temporal.py /path/to/public-trumpet.ogg
python3 program.py /path/to/public-trumpet.ogg
python3 transients.py
python3 exact_edge.py
python3 spectral_stages.py
python3 timing_oracle.py
python3 margin_control.py
```

Use the trumpet recording identified in the [original signal recipe](../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md#kernels-music-and-correctness). The independent shared-TPDF controls use NumPy. For the additional historical device-quantizer comparison, pass the path of a separately built shared library exporting `quant24` to `margin_control.py`. Its ABI comes from the [previous experimental wrapper](../02-what-a-million-taps-bought/dither.rs). This optional step regenerates `device-dither.csv`. A full rerun also retains `timing-oracle.csv` for independent 80-decimal Fourier-root comparisons.

## Repeat the hardware measurements

`families.py` prepares `$MINCOST_TMP/hardware/` with the standalone kernel source, lane panels, benchmark driver and profile mapping. On the Mac, run `python3 hardware.py m1` there. Then run `python3 hardware.py m1 guarded` to reproduce the separately scheduled extra-margin cohort. The driver reads the same exported profile mapping for both cohorts. On the Pi, transfer the hardware directory to user-owned scratch storage, then run the following there.

```sh
g++ -O3 -std=c++17 -mcpu=cortex-a72 -pthread kernel.cpp bench.cpp -o bench
python3 hardware.py pi4
python3 hardware.py pi4 guarded
python3 streaming.py pi4
python3 streaming.py pi4 guarded
```

The Linux benchmark pins the caller to CPU 2 and the optional helper to CPU 3. It uses regular user scheduling. The unpaced repetitions use 96 blocks each. The two paced runs use 11,250 blocks, and the streaming trial uses up to 22,500 blocks. Copy the resulting hardware CSVs into this directory, then run `python3 summarize.py` and `python3 figures.py`. Run `python3 frontier_table.py` for the Markdown lookup table. Raw timing is expected to vary with system load. `comparison.csv` holds the three-repeat medians and the 44.1/48 kHz results separately.
