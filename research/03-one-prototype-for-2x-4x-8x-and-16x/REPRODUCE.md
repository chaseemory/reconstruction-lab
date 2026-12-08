# Canonical coefficient reuse lab

[Final report](README.md) · [Consolidated factor and candidate comparison](comparison.csv) · [SHA-256 manifest](sha256.txt) · [Machine and source provenance](provenance.json)

## Derive deployment files

With Python 3 alone, run the following from this directory. The input and output formats are little-endian IEEE binary64. Each output directory receives four dense FIRs and four compact coefficient panels.

```sh
python3 derive.py banks/L16-B36.03125-derived.f64 /tmp/contour-derived
```

For exact compatibility with the already deployed β=36 mirrored weights, select the corresponding columns of its directly rounded packed master. Both files below originate from the same mathematical prototype.

```sh
python3 derive.py banks/L16-B36-derived.f64 /tmp/contour-compatible \
  --packed-master banks/L16-B36-direct.packed
```

Each packed row holds (a+b, a−b) for phases p = 1 through L/2−1 in ascending p, then the half-phase coefficient. Here a = h[Lj+L−p], b = h[Lj+p] and the half-phase coefficient is h[Lj+L/2]. The compact representation omits zeros and the copied phase. The current Pi 4× consumer reads triples directly. Its 2× consumer reads the half-phase column of those same triples. The M1 phase-lane test rearranges rows and uses exact power-of-two scaling to put half-sums and half-differences in separate SIMD lanes. The compact 16× file here and the older padded M1 file have different byte layouts. [Derivation](derive.py) · [Packed subset and shipped-byte checks](packed-subsets.csv)

## Reproduce the experiments

Run `bash run.sh /absolute/path/to/trumpet.ogg` from this directory on an Apple Silicon Mac. Dependencies are Apple clang, Rust, MPFR with Homebrew headers and libraries under /opt/homebrew, FFmpeg, NumPy, SciPy, Matplotlib and mpmath. On the study Mac, setting `PYTHONPATH=/tmp/contour-rebuttal-python` supplies mpmath to the scientific Python interpreter. The script reuses the prior native reference libraries when available. Scratch banks, response grids and binaries are under /tmp/contour-canonical. The reference excerpt SHA-256 is `8374466fd3951d24509da6e799b132a0db0bdeda69d99c69d989a6888d3d727d`. [Original audio source and dependency instructions](../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md)

Raw prototypes were generated with the M1 study’s 224-bit MPFR Kaiser generator. A separate generator evaluates sinc and Bessel functions at 80 decimal digits for each selected factor and β. A two-limb approximation to the exact master also supplies direct-packed candidates. Both the ordinary taps and directly rounded packed values were checked against the independent 80-decimal calculations. The stored bespoke and derived dense files intentionally have identical content for equivalent parameters. The manifest is a list of output content hashes, so the origin of each set can be verified separately. [Generation adapter](build.py) · [Independent generation and packing](finalists.py) · [Structural checks](structure.csv)

All frequency responses remove known group delay and divide gain by L. The compensated FFT has 64 grid intervals per prototype bin, MPFR twiddles, and compensated passband subtraction. The continuous bound uses the transient study’s order-24 Newton cell enclosure, derivative remainder and explicit arithmetic allowance. For effective packed coefficients a second transform adds the exact dyadic packing correction. Its FP64 roundoff on the small correction is covered by the enclosure allowance. Independent 192-bit Clenshaw evaluation refines positive and negative extrema and checks errors at the highest grid extrema. The image column of the response table is a measured grid maximum over occupied passband images. The continuous stop bound applies to every such image. Stop energy is the trapezoidal integral of squared magnitude in cycles per output sample; compare at equal L or convert the integration variable. The transition table uses a one-sided complex-tone limit at input Nyquist. [Raw and effective response](response.csv) · [Independent effective-tap and DC checks](packed-audit.csv) · [Transition and image gains](transition.csv) · [Ripple by sub-band](ripple-profile.csv)

The primary optimization ranks the largest absolute pass deviation at identical length, centered cutoff and 11.5-bin guard. Each L can select its own β. A shared design minimizes the maximum of that metric over L. β is searched on a specified finite grid; coefficient quantization makes the objective irregular. The alternative 20-bin guard gives 99.0234% preserved Nyquist at the same tap count. [Candidate grid and raw results](sweep.csv) · [Effective deployed search](deployment-sweep.csv) · [Two matched bandwidths including β=39 and 40](guard-comparison.csv)

The projected and full-input pulse experiments reuse the 0.27 ms, 140 dB Chebyshev probe, peak normalization, centered time ordering, and baseband and image residual definitions. Full-input includes every input frequency below Nyquist. Projected uses the common pass edge. Both exclude the degenerate Nyquist bin. The DFT period spans 65,536 source frames. The 48 kHz normalized trumpet uses the same Tukey taper and complete periodic spectrum as the earlier study. Recorded-program runtime controls use true adjoining history and 192-bit direct convolution. [Probe distributions](temporal.csv) · [Native program and noise measurements](program-runtime.csv)

Transient tests reuse the independent analytical Fourier signals and 256-bit reference grids, source rounding, compensated residuals, and conditioned feature-displacement solver. At each output rate the continuous interpretation is its own real trigonometric interpolant with a cosine at the Nyquist bin. An independent 80-decimal reconstruction rechecks each rate. Both low factors use the existing production Rust NEON loop. The two high factors use the M1 outside-in phase-lane arithmetic specialized to their phase count and verified against the original 16× kernel on shared samples. The oracle embeds lower-factor coefficients into the corresponding phases of its 16× indexing space for measurement only. The actual FIR computes only the requested output phases. The decomposition uses the order finite prototype, raw coefficient rounding, input rounding, basis packing, accumulation, then separately the 24-bit output. Missing time metrics denote absent or uncertified features. Paired dither uses four offsets of the production TPDF stream with exact-code bypass disabled. [Transient metrics](transients.csv) · [Error attribution](attribution.csv) · [Timing verification](timing-check.csv) · [Output codes](dither.csv)

The focused M1 cost comparison uses interleaved, shuffled warmed 64-frame stereo calls. It excludes setup and includes the common native-call adapter overhead. Initialization times cover allocation and writes from hot memory, excluding I/O and destruction. The Pi figures in the report come from the previous native runs. [M1 runtime](mac-cost.csv) · [Initialization](initialization.csv) · [Normalized-rate verification](rates.csv) · [Support alternatives](support.csv) · [Research notes](NOTES.md)
