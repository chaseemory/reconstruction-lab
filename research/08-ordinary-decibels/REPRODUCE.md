# Reproducing Ordinary Decibels

The public archive contains every analytical stimulus definition, the native and common-lattice implementations, filter coefficients, machine-readable results and figures. The recordings and their derived listening files are private. The public result audit needs Python and NumPy. A full numerical replay uses the Apple Silicon toolchain and the local dependencies listed below. Use a disposable checkout for replay because the scripts write their result files beside their source.

## Check the published data

From this directory run the following command. It verifies the previous research source hashes, matched-case counts, signed histogram totals, identity controls, music guard hashes and local documentation links.

```sh
python3 audit.py
```

## Prepare native references

The measured host used Homebrew SoX 14.4.2_6, FFmpeg, MPFR/GMP, Apple clang, NumPy, SciPy, mpmath and Matplotlib. The stage extraction uses the matching static SoX library and its private implementation symbols. The archived first/second stage taps are available for inspecting that particular build on other machines. Use the same scratch variables in every shell running a numerical step. [Executable and library fingerprints](provenance.json) · [Lab VI prerequisites](../06-why-accurate-samples-can-shift-a-transient/REPRODUCE.md)

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
export VII_TMP="$(mktemp -d)"
export VIII_TMP="$(mktemp -d)"
export MPLCONFIGDIR="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 ../06-why-accurate-samples-can-shift-a-transient/build_vi.py
python3 extract_sox.py
```

## Regenerate the analytical measurements

```sh
python3 spectral_tests.py
python3 verify.py
python3 transients.py
python3 mechanisms.py
python3 isolated.py
python3 root_checks.py
python3 analytical_pcm.py
python3 provenance.py
```

The transient driver retains historical output positions under VIII_TMP for the PCM replay. The primary run uses 48 → 768 kHz. Native convolution, frequency sweeps and coherent-tone checks also use 44.1 kHz. The isolated pulses have analytical, nonzero tails throughout the FIR support. The root check independently evaluates selected worst-case features from the output samples in multiprecision. Native wall times include the costs of the software interface in use, including a SoX process launch. [Numerical methodology](METHODS.md) · [Cost measurements](native-context.csv)

## Regenerate the music and private listening files

The original run used seven locally held stereo lossless excerpts and retained the last excerpt, at 48 kHz, for listening. A private JSON array identifies each source with fields `path`, `sample_rate`, `codec_name` and integer `start` in seconds. The published hashes identify the decoded frames. For a different local corpus, choose stereo sources with enough real audio before and after each excerpt for the extended-history test. Use a private destination outside the repository. The standardized nine-WAV audit assumes the last source has a 48 kHz rate. Both channels and all filters share the output gain and dither draws.

```sh
python3 music.py "$MUSIC_MANIFEST" "$LISTENING_FOLDER"
python3 music_guard.py "$MUSIC_MANIFEST"
python3 music_pairs.py "$MUSIC_MANIFEST"
python3 summarize.py
python3 figures.py
python3 audit.py --quantizer --listening-folder "$LISTENING_FOLDER"
```

For an analytical-only replay, keep the published music tables and run the last summary and figure steps without the private source commands. Five anonymous renders share a single playback format. Four residual files contain the signed difference of the paired, delivered 24-bit integers at unity gain. The answer key stays with the local files. A DAC accepting 768 kHz can play all renders in the same input mode. The archive contains digital comparisons only.
