# Reproduce the Temporal Gauntlet

## Inspect the published measurements

The archive uses NumPy and Python 3.14 or later, including the standard library Zstandard module. From this directory run:

```sh
python3 audit.py
python3 inspect_case.py --shape background --band 5000 --rate 768000 --bits 32 --design retune360 --view full --offset 160 --seed 11
```

Each [record shard](records/) contains one shape, nominal bandwidth and output rate. The `cases` group contains the entire survey. The `protected` group contains the fully in-band follow-up. The packer losslessly encodes the original arrays and checks a byte-for-byte round trip. Use `from archive import read_case` for direct access or run `python3 archive.py unpack` in a disposable checkout for ordinary NumPy files. [Reader and packing format](archive.py) · [Hashes and software versions](fingerprints.json)

| Array | Coordinates and units |
|---|---|
| keys | Integer columns for offset/256 input frames, significant bits, design index, RNG seed and view index. The arrays `names` and `views` give their labels. Seed zero identifies a deterministic control. |
| wave | Observation × stage × metric. Stage zero measures quantization alone. Stage one measures delivered minus ideal. Read the stage-one Standard row for interpolation alone. Field names are embedded. Amplitudes use full-scale peak. Signed mean includes DC. Integrated event energies have units FS² s. The signed cross field is twice the mean interpolation/quantization product. |
| timing | Observation × named feature × field. Signed solved and first-order shifts are seconds relative to ideal. Conditioning is the next local analytical derivative in input-frame units. The separately archived anchor and signed small shift preserve the timestamp precision. Subtract the matching Standard shift to obtain the incremental quantizer displacement. |
| status / roots | The timing status is 0 matched, 1 missing in interval, 2 multiple, 3 no reference feature, 4 unresolved isolation and 5 wrong orientation. A root count in an unresolved interval is a lower count. Invalid shifts are NaN. |
| faults_clips | The native kernel checks both counters on every admitted trial. Nonzero counters abort the primary measurement. |

The compact comparison files are [waveform and spectral moments](waveform-summary.csv), [timing distributions](timing-summary.csv), [feature correspondence](topology.csv), [interpolation-floor crossover](stage-crossover.csv), [held-out moment predictions](prediction-check.csv) and [paired seed uncertainty](paired-seed-intervals.csv). The independent 256-seed signed displacements and statuses are in [independent-seeds.npz](independent-seeds.npz). The spectral plots use [density.npz](density.npz). Private music contributes aggregate residual measurements only.

## Regenerate on an Apple Silicon Mac

Use a disposable Reconstruction Lab checkout, Apple clang, Homebrew MPFR/GMP, Python with NumPy, SciPy, mpmath and Matplotlib. FFmpeg is needed for private music. The three native setup commands below are the subset of Lab VIII's build instructions needed for the MPFR reference and outside-in engine. Existing matching builds can be reused. The shaper compiles from the archived Lab IX source with explicit FMA and disabled implicit contraction.

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
export GAUNTLET_TMP="$(mktemp -d)"
export MPLCONFIGDIR="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 ../06-why-accurate-samples-can-shift-a-transient/build_vi.py
python3 banks.py
python3 run.py --workers 4
python3 protected.py
python3 anchors.py
python3 validate_x.py
python3 meters.py
python3 high_projection.py
python3 boundary_derivatives.py
python3 historical_check.py
python3 spectra.py
python3 seed_challenge.py
python3 programme.py
python3 coherent.py
```

For the private music replay, run `python3 programme.py --music /path/to/original-manifest.json`. The manifest uses Lab VIII's local path, start and sample-rate fields. The script verifies the decoded-source hashes, uses a common gain of 0.5, renders each channel with Standard, and discards the boundary regions. The seven recorded originals have no known continuous-time ground truth. Their reference is the actual pre-quantized Standard stream. The primary analytical run is independent of the private library.

```sh
python3 analyze.py
python3 resolution.py
python3 rankings.py
python3 common_features.py
python3 crossover.py
python3 figures.py
python3 complementary_figures.py
python3 archive.py pack
python3 replay_case.py
python3 fingerprint.py
python3 audit.py
```

The study writes new results beside its scripts. Shard runners resume complete offset sets. Use fresh output directories when changing methods. The complete audit expects the distributed music evidence or its exact replay. Research input recordings, rendered excerpts and production code are outside the archive. The Pi and DAC are unnecessary for every step.
