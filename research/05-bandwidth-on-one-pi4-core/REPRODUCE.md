# Reproducing the single-core bandwidth study

The numerical work used an M1 Mac. The paced measurements used a Raspberry Pi 4 Model B. Start in this directory. The [previous build guide](../04-shortest-fp64-limited-filter/REPRODUCE.md) lists the Python, compiler and MPFR dependencies and the provenance of the public trumpet recording. Use a disposable checkout when repeating measurements because scripts replace their result tables.

## Replay certificates or search again

```sh
export MINCOST_TMP="$(mktemp -d)"
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 replay.py
```

Replay reads the selected K and Kaiser β in each archived certificate, regenerates the 224-bit prototype, rounds the direct-packed master and reconstructs the effective coefficients for all four factors. It checks their hashes and bounds both at the nominal edge and at the wider edge claimed for those same bytes. Every reconstructed original phase uses the exact-copy branch. The exported four-factor banks of the selected profiles are in [banks](banks/).

To repeat the search in the order used here, run the following. Label 9825 means 98.25% of input Nyquist. The 9865 and 9870 searches converged on the same recipe and share hardware evidence.

```sh
python3 certify.py
python3 certify.py 9805 9810 9840 9845 9855 9860 9865 9870 9880 9885
python3 certify.py 9808 9858 9873 9888 9890
python3 extend.py 9500 9700 9800 9805 9808 9810 9825 9840 9845 9850 9855 9858 9860 9865 9870 9873 9875 9880 9885 9888 9890 9900
```

## Numerical and timing checks

Download the [original public trumpet fixture](../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md#kernels-music-and-correctness) and compare its SHA-256 against the [archived digest](../04-shortest-fp64-limited-filter/provenance.json). The [MPFR generators and arithmetic sources](../04-shortest-fp64-limited-filter/provenance.json) match the prior study. The ordinary suite runs seven signals, 19 fractional placements and all four factors. The exact-edge suite constructs a rationally periodic seven-tone burst and evaluates eight placements. Its direct MPFR stage decomposition samples all phases around the crest and phases spread over the period. Both the candidate and the original 65,537-tap canonical render use the same analytical reference. The reference extends periodically across the entire FIR history.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
profiles="9805 9808 9810 9855 9870 9873 9880 9885 9888"
python3 validate.py $profiles --trumpet /tmp/contour-os-trumpet.ogg
python3 validate.py $profiles --modes stress origin edge-shifts
python3 validate.py 9855 --modes timing
python3 edge_margin.py
```

The full-band stimulus intentionally exercises the transition. The `own` projection uses the listed certified edge, `common` uses 20000/22050 of Nyquist, and both retain every resulting spectral image in the `all` rows. The `timing` mode uses independent 80-decimal DFT roots. The `origin` mode repeats the long-period exact-edge feature measurements after an exact half-period change of coordinates.

## Native hardware

```sh
python3 archive.py --pi-bundle /tmp/pi-bandwidth.tar.gz
```

Transfer that archive to an empty user-owned directory on the Pi. Extract it there, then run the following sequentially. Each runner resumes at the first missing metadata file. Use a fresh results directory for an independent repeat. CPU 2 must be available. The benchmark aborts if Linux rejects thread affinity. It uses normal scheduling and the system governor already in effect. No audio device is required.

```sh
tar -xzf pi-bandwidth.tar.gz
g++ -O3 -std=c++17 -mcpu=cortex-a72 -pthread kernel.cpp bench.cpp -o bench
python3 pi.py screen 10 2 128 9500 9700 9800 9825 9850 9875 9900
python3 pi.py refine 7 2 128 9805 9810 9840 9845 9855 9860 9870 9880 9885
python3 pi.py long128 120 2 128 9805 9855 9870 9885
g++ -O3 -std=c++17 -mcpu=cortex-a72 kernel.cpp fingerprint.cpp -o fingerprint
python3 fingerprint_pi.py
python3 pi.py bracket 8 2 128 9808 9858 9873 9888 9890
# On a fresh repeat with a known compiler-clear baseline, mark its end here.
date +%s > results/baseline-until.txt
python3 controlled.py
```

Copy the resulting `results/` directory here. The published run first used `qualify.py`. It was interrupted after an independent compiler load step. The subsequent `controlled.py` runs verified compiler presence once per second on CPU 0 and applied the gate separately from the contested trials. The published cutoff and original event are preserved in [conditions.py](conditions.py) and [build-event.md](build-event.md). If compiler activity in a new baseline is uncertain, omit the new baseline marker and let the controlled runner qualify its own fresh trials. The adaptive decisions depend on the measured host. The traces in this checkout retain the decisions and failures of the published run. Each packed `.bin.gz` record holds two little-endian signed 64-bit integers, wake and finish in nanoseconds after the scheduled release. JSON records the CPU/audio ratio, compiler, executable hash, hardware state and block count. The work interval is finish minus wake.

```sh
python3 summarize.py
python3 archive.py --banks
MPLBACKEND=Agg python3 figures.py
python3 audit.py
python3 report.py
```

[Per-trial percentiles](trials.csv) use nearest ranks. [Combined percentiles](streaming.csv) pool raw blocks at the same profile and block size. The eligibility check applies to the worst individual baseline or monitored-clear trial. The all-environment tables retain all observed misses including the concurrent builds. The exact CPU tiers and report values in this checkout describe the archived hardware. Regenerating the historical report requires its archived contention events. A fresh monitored run can still produce the per-trial and combined tables directly.
