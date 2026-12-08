# Contour — Ultra-High-Precision Integer Oversampling Research v3

## 1. Objective

Conduct a comprehensive, experimentally driven investigation into implementing exceptionally accurate integer oversampling for Contour, our real-time FP64 audio DSP engine written in Rust.

Determine how close we can get to mathematically ideal band-limited interpolation using approximately two Cortex-A72 cores on a Raspberry Pi 4.

The objectives are:

- Exceptionally low passband ripple.
- Extremely high stopband attenuation.
- Maximum practical preserved bandwidth.
- Exceptionally low broadband temporal reconstruction error.
- High numerical accuracy throughout the FP64 processing pipeline.
- Efficient, predictable, reliable real-time operation.

Rather than targeting an arbitrary filter length or settling for conventional resampling quality, establish the practical limits of filter design, numerical accuracy, and sustained real-time convolution performance.

Review Contour's existing architecture, implementation, performance characteristics, and project design principles before beginning the investigation.

This is a research and prototyping task, not a production implementation task.

## 2. Motivation

Read and critically evaluate the following Purifi articles:

- https://purifi-audio.com/blog/tech-notes-1/dac-filters-pre-echo-26
- https://purifi-audio.com/blog/tech-notes-1/purifi-eigendac-white-paper-and-designers-notes-25

Of particular interest is the relationship between passband ripple and broadband pre/post-echo artifacts, distinct from the mathematically necessary band-edge ringing associated with band-limited reconstruction.

Purifi achieves approximately ±0.00000015 dB passband ripple while relaxing other reconstruction requirements.

Investigate how substantially we can exceed this performance using the computational resources available on a general-purpose processor.

Critically evaluate the mathematical and psychoacoustic arguments in these articles rather than accepting their conclusions unconditionally.

Do not assume that any resulting improvements are audible. The objective is mathematical reconstruction accuracy, numerical correctness, and engineering excellence.

## 3. Hard architectural requirements

The following requirements are fixed and are not themselves subjects for architectural exploration:

- Single-stage interpolation.
- Long, linear-phase windowed-sinc FIR filters.
- Direct time-domain polyphase convolution.
- Integer-factor upsampling only.
- No fractional-ratio resampling.
- No cross-sample-rate-family conversion.
- No cascaded filters or multistage interpolation.
- No FFT-based runtime convolution.
- No internal downsampling or decimation.
- FP64 runtime coefficients, multiplication, and accumulation.
- No unnecessary buffering latency beyond inherent filter group delay and existing audio processing buffers.

Polyphase decomposition is required as a mathematically equivalent optimization of single-stage FIR convolution.

Other optimizations that preserve the mathematical equivalence of the intended convolution are encouraged.

The prohibition on FFT-based convolution applies to runtime audio processing, not offline filter design, numerical analysis, or measurement.

Do not spend research effort proposing alternative runtime architectures that violate these requirements.

### Preferred filter structure

The preferred starting point is a windowed-sinc interpolator whose sinc cutoff is centered exactly at the original input Nyquist frequency.

This structure is attractive because:

- One polyphase branch can become a pure delay.
- Original input samples can be preserved exactly at their corresponding delayed output sample positions.
- Mathematically zero coefficients can be eliminated.
- The available transition bandwidth is approximately doubled relative to a strict-stopband design with the same preserved passband.
- A substantially longer and more accurate filter may be achievable within the same computational budget.

A narrow region of imperfect image rejection immediately surrounding the original Nyquist frequency is considered an acceptable potential trade-off if it enables substantially better overall reconstruction accuracy, preserved bandwidth, or computational efficiency.

This preference is not permission to ignore or conceal near-Nyquist reconstruction errors. Quantify them explicitly.

Strict-stopband designs must remain part of the comparative investigation, but do not assume that full stopband attenuation beginning exactly at input Nyquist is inherently preferable.

### Definition of permitted windowed-sinc designs

The permitted filter-design space includes:

- Established window families.
- Parameterized window families.
- Custom smooth window functions.
- Numerical optimization of window parameters, cutoff frequency, and filter length.
- Numerically justified gain normalization and coefficient rounding.
- Exact enforcement of analytical symmetry and zero-valued coefficients.

Custom window functions may have no more than six independently optimized window-shape parameters, excluding filter length, sinc cutoff frequency, and normalization.

Do not circumvent this limit through piecewise parameterizations or other representations that effectively permit unconstrained coefficient optimization.

Unconstrained optimization of individual FIR coefficients is outside the intended production design space.

Equiripple, least-squares, and other optimized linear-phase FIR designs may be investigated as offline comparative benchmarks. They are not candidates for production implementation.

## 4. Hardware and operating targets

### Primary target

- Raspberry Pi 4.
- ARM Cortex-A72.
- 64-bit Linux.
- Stereo audio.
- 48 kHz input.
- 192 kHz output.
- 4× integer interpolation.
- Approximately two CPU cores available for the resampler.

192 kHz is the maximum output sample rate supported by the target audio HAT.

Determine the maximum sustainable computational workload within approximately two Cortex-A72 cores, retaining sufficient headroom for reliable real-time operation.

Two cores represent the maximum computational envelope, not a requirement to saturate both cores.

### Secondary operating modes

- 44.1 → 88.2 kHz.
- 44.1 → 176.4 kHz.
- 48 → 96 kHz.
- 88.2 → 176.4 kHz.
- 96 → 192 kHz.

Support the 44.1 kHz and 48 kHz sample-rate families independently. Never convert between them.

Higher input sample rates may pass through without interpolation where supported by the output device. Do not introduce downsampling to accommodate unsupported output rates.

Apple Silicon is a secondary hardware target. Do not optimize for Apple Silicon at the expense of Raspberry Pi 4 performance.

### Physical hardware access

Direct SSH access to the target Raspberry Pi 4 will be provided separately.

Use this access to perform native hardware investigation, deploy research benchmark binaries, execute benchmarks, collect results, analyze bottlenecks, revise implementations, and repeat experiments.

Do not rely on the user to manually transfer benchmark results between research sessions.

The investigation should include a closed empirical optimization loop using the actual target hardware.

Authorization is limited to research-related activities. Do not modify the production Contour installation, change persistent system configuration, overclock the hardware, alter audio-device configuration unnecessarily, or install system-wide dependencies without explicit approval.

Do not interfere with active audio playback or other unrelated workloads without coordinating with the user.

Keep benchmark files and temporary research artifacts in a dedicated directory.

Never write SSH credentials, passwords, private keys, or other authentication secrets into research logs, source files, benchmark output, or version control.

## 5. Reconstruction quality priorities

The architectural requirements, computational budget, and real-time reliability requirements are hard constraints.

Within those constraints, optimize reconstruction quality according to the following hierarchy.

### Priority 1 — Passband ripple

Achieve maximum absolute passband magnitude deviation of ±10⁻⁷ dB or better.

Measure absolute deviation from the intended unity-gain response, not merely peak-to-peak ripple after removing an arbitrary gain offset.

Investigate substantially lower ripple where practical, particularly in relation to broadband pre/post-echo artifacts.

### Priority 2 — Stopband attenuation

Once the primary passband ripple requirement is satisfied, prioritize maximizing worst-case stopband attenuation and suppression of spectral images within the defined stopband.

Investigate integrated stopband energy as an additional metric, but do not allow favorable integrated results to conceal undesirable individual stopband peaks.

For Nyquist-centered designs, distinguish stopband attenuation from image rejection within the narrow transition region surrounding input Nyquist.

### Priority 3 — Preserved bandwidth

Maximize the preserved fraction of the original Nyquist bandwidth without materially compromising passband ripple or stopband attenuation.

Extending the passband from, for example, 98% to 99.5% of Nyquist is not desirable if doing so substantially compromises the higher-priority objectives.

Avoid pathological solutions that achieve exceptional ripple and attenuation merely by unnecessarily restricting the preserved signal bandwidth.

### Coupling between passband ripple and stopband attenuation

Recognize that conventional symmetric windowed-sinc designs typically exhibit approximately equal passband and stopband deviations in linear amplitude.

Consequently, a substantial independent trade-off between these two attributes may not exist for much of the permitted design space.

For approximately equal linear-amplitude errors:

| Stopband attenuation | Approximate passband deviation |
|---|---|
| 160 dB | ±8.69 × 10⁻⁸ dB |
| 180 dB | ±8.69 × 10⁻⁹ dB |
| 200 dB | ±8.69 × 10⁻¹⁰ dB |
| 220 dB | ±8.69 × 10⁻¹¹ dB |
| 240 dB | ±8.69 × 10⁻¹² dB |
| 260 dB | ±8.69 × 10⁻¹³ dB |

These relationships are approximate, not guaranteed specifications.

Independently verify both passband and stopband performance because cutoff placement, normalization, finite-length effects, window properties, band definitions, and numerical errors can alter this relationship.

Do not waste research effort searching for an independent ripple-versus-attenuation trade-off where the mathematics of the selected design does not provide one.

### Bandwidth as the dominant computational trade-off

Expect that once the desired ripple and attenuation levels are achieved, the primary remaining trade-off will be transition bandwidth versus filter length and computational cost.

Although preserved bandwidth ranks below ripple and attenuation in the quality hierarchy, it may ultimately consume most of the available computational budget.

Explicitly investigate this relationship rather than treating bandwidth optimization as an afterthought.

### Diminishing returns

The hierarchy is threshold-based rather than an instruction to minimize passband ripple or maximize stopband attenuation indefinitely.

Improving passband ripple from ±10⁻¹⁰ to ±10⁻¹¹ dB would not ordinarily justify sacrificing 40 dB of stopband attenuation.

Similarly, increasing attenuation from 260 to 270 dB may not justify a substantial reduction in preserved bandwidth or real-time headroom if the improvement is dominated by runtime numerical error.

Characterize the entire practical Pareto frontier before selecting final specifications.

In descending order of importance:

1. Architectural compliance and reliable real-time operation.
2. Meeting the primary passband ripple requirement.
3. Stopband attenuation and image suppression outside the defined transition region.
4. Further meaningful reductions in passband ripple and temporal reconstruction error.
5. Preserved signal bandwidth and transition-region reconstruction accuracy.
6. Implementation simplicity and coefficient reuse.
7. Inherent filter group delay.
8. Coefficient storage.

Implementation simplicity and maintainability remain important throughout.

Do not introduce disproportionate complexity for numerically insignificant improvements.

Inherent group delay is a relatively low-priority concern because Contour is primarily intended for music playback.

Do not arbitrarily restrict filter length to conventional low-latency designs.

## 6. Persistent research organization

This investigation may exceed a single context window or span multiple research sessions.

Maintain persistent, detailed research records in the repository throughout the investigation.

Use a structure resembling:

- `research/01-from-pre-echo-to-a-pi-filter/STUDY_GUIDE.md`
- `research/01-from-pre-echo-to-a-pi-filter/RESEARCH_LOG.md`
- `research/01-from-pre-echo-to-a-pi-filter/DECISIONS.md`
- `research/01-from-pre-echo-to-a-pi-filter/STATUS.md`
- `research/01-from-pre-echo-to-a-pi-filter/filter-design/FINDINGS.md`
- `research/01-from-pre-echo-to-a-pi-filter/convolution/FINDINGS.md`
- `research/01-from-pre-echo-to-a-pi-filter/pi4-benchmarks/FINDINGS.md`
- `research/01-from-pre-echo-to-a-pi-filter/optimization/FINDINGS.md`
- `research/01-from-pre-echo-to-a-pi-filter/README.md`

Organize supporting scripts, prototypes, coefficient files, benchmark binaries, raw results, plots, and machine-readable data within appropriate phase-specific subdirectories.

### Research log requirements

Maintain a chronological record of:

- Experiments performed.
- Hypotheses tested.
- Relevant literature and references.
- Filter designs investigated.
- Verified numerical results.
- Benchmark configurations.
- Observed performance.
- Failed experiments.
- Rejected approaches and reasons for rejection.
- Important implementation decisions.
- Unresolved questions.
- Planned next experiments.

Update these records as the work progresses, not merely at the conclusion of a research phase.

Record enough information to reproduce results and avoid repeating previously completed work after context compaction or session transitions.

### Status and decision records

Maintain a concise status file identifying:

- Completed research phases.
- Current research phase.
- Best-performing known candidates.
- Outstanding experiments.
- Current bottlenecks.
- Next concrete actions.
- Remaining uncertainties.

Maintain a separate decision record containing significant decisions and their quantitative justification.

Before resuming research after any context reset or new session, review the persistent research records rather than relying exclusively on conversation summaries.

### Machine-readable results

Store numerical results in machine-readable formats with sufficient metadata to reconstruct each experiment.

Include filter parameters, coefficient precision, code revision, compiler configuration, hardware configuration, sample rates, block sizes, benchmark duration, numerical reference methodology, and other relevant conditions.

Keep research artifacts separate from production code.

## 7. Research phases

Organize the investigation into four sequential but iterative phases.

### Phase I — Offline mathematical filter research

Establish achievable filter performance independently of runtime implementation.

Generate and validate candidate coefficient sets, investigate window families, identify useful structural properties, and characterize filter-design Pareto frontiers across a broad range of prototype lengths.

### Phase II — Runtime convolution research

Develop competing direct time-domain polyphase convolution kernels.

Investigate numerical accuracy, Cortex-A72 microarchitectural constraints, memory layout, SIMD strategies, and multicore partitioning.

Produce native benchmark infrastructure suitable for execution on the physical Raspberry Pi 4.

### Phase III — Physical Raspberry Pi 4 benchmarking

Use SSH access to measure sustained performance, numerical behavior, cache effects, multicore scaling, and real-time margins on the actual target hardware.

Iterate between implementation changes and native hardware measurements until the dominant bottlenecks are understood and further improvements exhibit diminishing returns.

### Phase IV — Joint optimization and final recommendations

Combine offline filter-design results with measured runtime constraints.

Determine the best combination of filter structure, window parameters, coefficient representation, convolution kernel, and multicore strategy.

Select recommended filter designs and coefficient-reuse strategies according to the reconstruction quality hierarchy.

Revisit earlier phases where new evidence materially changes previous conclusions.

Do not prematurely commit to one filter or implementation before the relevant evidence exists.

---

# Phase I — Offline Mathematical Filter Research

## 8. Windowed-sinc filter design

Conduct a thorough investigation of windowed-sinc filter design, including relevant literature and existing implementations.

Explore candidate windows and parameterizations, including but not limited to:

- Kaiser.
- Dolph–Chebyshev.
- High-order cosine-sum windows.
- Blackman–Harris and generalized variants.
- Nuttall.
- DPSS.
- Ultraspherical and other parameterized windows.
- Custom smooth parameterized window functions within the six-parameter limit.

Do not assume that any conventional window is optimal for our particular combination of requirements.

Investigate the interaction between:

- Prototype filter length.
- Window shape and parameters.
- Sinc cutoff frequency.
- Passband edge.
- Stopband edge.
- Maximum absolute passband deviation.
- Maximum stopband magnitude.
- Integrated stopband energy.
- Residual spectral images.
- Temporal distribution of reconstruction error.
- Inherent group delay.

Explore odd versus even filter lengths, cutoff placement, coefficient symmetry, and filter structures containing mathematically exact zero coefficients.

### Exploratory performance targets

Investigate a broad range of targets, including:

- Passband ripple of ±10⁻⁷ dB or better.
- Passband ripple approaching ±10⁻⁹ to ±10⁻¹³ dB where numerical precision permits.
- Stopband attenuation of 160, 180, 200, 220, 240, 260 dB and beyond where practical.
- Preserved bandwidth extending from 20 kHz to as close to the original Nyquist frequency as practical.

These are exploratory targets, not predetermined product specifications or upper limits.

Investigate a broad range of filter lengths, including approximately:

- 512 taps.
- 1,024 taps.
- 2,048 taps.
- 4,096 taps.
- 8,192 taps.
- 16,384 taps.
- 32,768 taps.
- 65,536 taps and beyond if justified.

These lengths are exploratory sampling points, not requirements that final designs use powers of two.

### Analytical starting points

For reference, the conventional Kaiser order approximation at a 192 kHz output rate and approximately 200 dB attenuation gives:

| Passband end | Strict stopband start | Approximate prototype length |
|---|---|---|
| 20 kHz | 24 kHz | 650 taps |
| 22 kHz | 24 kHz | 1,300 taps |
| 23.5 kHz | 24 kHz | 5,100 taps |
| 23.8 kHz | 24 kHz | 12,800 taps |
| 23.9 kHz | 24 kHz | 25,700 taps |

These are analytical starting estimates, not verified filter designs.

The validity of conventional empirical filter-order approximations at extreme attenuation levels must itself be investigated.

Use actual numerical filter designs to establish achievable performance rather than treating these estimates as guarantees.

## 9. Nyquist-centered interpolation and transition-region optimization

Explicitly distinguish between:

1. Full stopband attenuation beginning at the original input Nyquist frequency.
2. Full stopband attenuation beginning at the first spectral image of the specified preserved passband.

For a 48 kHz input and preserved passband ending at frequency Fp, the second definition allows a stopband beginning at 48 kHz minus Fp.

This permits a transition band centered around the original Nyquist frequency.

### Preferred Nyquist-centered structure

For interpolation factor L, a properly centered windowed-sinc kernel with cutoff at input Nyquist can have mathematically exact zeros at every L-th coefficient except the center coefficient.

With the center coefficient equal to unity, one polyphase branch becomes a pure delay, preserving the original samples exactly at their corresponding delayed output sample positions.

The nominal convolution savings are approximately:

- 25% at 4× interpolation.
- 50% at 2× interpolation.

Actual savings depend on filter structure, coefficient layout, and runtime implementation.

Enforce analytical zeros exactly during coefficient generation rather than retaining small numerical approximations of zero.

Investigate the appropriate filter-length and alignment constraints required to preserve the pure-delay branch.

Preserve this property during gain normalization. Verify DC gain and polyphase gain consistency independently rather than assuming normalization is trivial.

### Frequency-domain limitation

A conventional symmetric windowed-sinc filter centered at input Nyquist has approximately −6.02 dB magnitude at that frequency, not full stopband attenuation.

It therefore cannot simultaneously provide the pure-delay branch structure and full stopband rejection beginning exactly at input Nyquist.

Do not rediscover this conflict as though it were an unexpected result.

### Computational advantage

For approximately 200 dB attenuation and a 23.5 kHz passband at 48 → 192 kHz:

| Attribute | Strict stopband | Nyquist-centered |
|---|---|---|
| Passband end | 23.5 kHz | 23.5 kHz |
| Stopband start | 24 kHz | 24.5 kHz |
| Transition width | 500 Hz | 1,000 Hz |
| Estimated prototype length | 5,140 | 2,570 |
| Effective nonzero coefficients | 5,140 | Approximately 1,930 |
| Nominal stereo GMAC/s | 0.493 | 0.185 |
| Group delay | Approximately 13.4 ms | Approximately 6.7 ms |

These estimates suggest approximately 2.7× lower arithmetic cost for the Nyquist-centered structure at equivalent specified passband and stopband edges relative to the transition region.

Alternatively, a substantially narrower transition region or higher attenuation may be achievable within the same computational budget.

These are approximate analytical comparisons, not verified runtime measurements.

### Reconstruction error within the transition region

Do not frame the comparison solely as whether near-Nyquist input content is worth protecting.

Both structures deviate from ideal interpolation within their transition regions:

- Strict-stopband designs increasingly attenuate original signal content approaching Nyquist.
- Nyquist-centered designs preserve more original signal content but permit corresponding spectral images.

Quantify both effects.

For input tones approaching Nyquist, measure:

- Gain error of the desired reconstructed component.
- Magnitude and energy of generated spectral images.
- Total reconstruction residual relative to ideal interpolation.
- Combined error power accounting for both desired-signal attenuation and image generation.

Develop a consistent combined reconstruction-error metric, while retaining separate reporting of its constituent errors.

Distinguish image rejection for passband-limited inputs from image rejection across the complete original input bandwidth.

Use precise terminology: interpolation produces spectral images; do not incorrectly describe image generation as decimation aliasing.

The preferred design may accept a very narrow transition region of imperfect image rejection if the benefits elsewhere are substantial.

Quantify the width and behavior of this region explicitly.

Investigate both designs, but prioritize understanding how much the preferred Nyquist-centered architecture can achieve.

### Required reporting

For every promising filter design, report:

- Absolute passband edge in Hz.
- Passband edge as a percentage of input Nyquist.
- Sinc cutoff frequency.
- Absolute stopband edge.
- Total transition width.
- Transition width below and above input Nyquist.
- Transition-band magnitude response.
- Worst-case imaging for passband-limited inputs.
- Worst-case imaging across the complete original input bandwidth.
- Desired-signal attenuation within the transition region.
- Combined reconstruction-error metrics.
- Effective nonzero coefficient count.
- Whether original sample positions are preserved exactly.

Apply consistent definitions when comparing candidate filters.

## 10. Coefficient reuse and conversion-specific optimization

Investigate the extent to which filter coefficients can be reused across supported integer interpolation factors and sample rates.

FIR coefficients define a normalized frequency response, allowing coefficients to be reused across absolute sample rates when normalized specifications and computational requirements are equivalent.

Coefficient reuse across sample-rate families must not be confused with cross-family sample-rate conversion, which remains explicitly prohibited.

Investigate three strategies.

### Strategy A — Universal interpolation kernel

Use one underlying continuous windowed-sinc kernel, sampled at the appropriate fractional-sample positions for each supported integer interpolation factor.

Investigate deriving lower-factor prototypes from appropriately centered subsets of higher-factor prototypes.

For example, investigate deriving the 2× prototype from every other appropriately aligned coefficient of the 4× prototype.

Independently verify:

- Frequency response.
- Gain normalization.
- Temporal support.
- Exact-zero properties.
- Pure-delay branch preservation.
- Polyphase consistency.
- Numerical accuracy.

Do not assume that sampling the same continuous kernel guarantees identical discrete filter performance.

### Strategy B — Interpolation-factor-specific kernels

Independently optimize prototype filters for each supported integer interpolation factor, initially 2× and 4×.

Reuse coefficient sets across sample-rate families and input sample rates where normalized frequency response and computational requirements permit.

Quantify whether this provides meaningful advantages over a universal kernel.

### Strategy C — Conversion-specific kernels

Independently optimize filters for each supported input/output sample-rate combination.

Account for differences in:

- Input and output sample rates.
- Available computational resources per sample.
- Absolute and normalized transition bandwidth.
- Maximum practical filter length.
- Absolute preserved signal bandwidth.
- Cache utilization.
- Coefficient storage.
- Inherent group delay.

Determine whether conversion-specific optimization enables materially better reconstruction accuracy within the same computational budget.

For a given prototype length, higher input sample rates require more MACs per second, even when the interpolation factor remains unchanged.

### Selection criteria

Compare these strategies in terms of:

- Passband ripple.
- Stopband attenuation.
- Preserved bandwidth.
- Transition-region reconstruction accuracy.
- Broadband temporal reconstruction error.
- Runtime computational cost.
- Coefficient storage.
- Implementation and validation complexity.
- Maintainability.

Do not sacrifice meaningful reconstruction performance merely for the mathematical elegance of sharing coefficients.

Since coefficients can be generated offline, maintaining multiple coefficient sets is acceptable if it provides meaningful performance or accuracy benefits.

Conversely, avoid unnecessary duplication if shared coefficients achieve effectively equivalent results.

## 11. High-precision coefficient generation

Investigate offline coefficient generation using both FP64 and arbitrary-precision arithmetic.

Determine whether arbitrary-precision generation offers measurable benefits after quantization to FP64.

Investigate:

- Accurate evaluation of sinc and window functions.
- Numerical stability at extreme window parameters.
- Exact enforcement of analytically zero coefficients.
- Preservation of coefficient symmetry.
- Global DC gain normalization.
- Correct interpolation gain.
- DC gain consistency across polyphase branches.
- Preservation of the unity center coefficient.
- Coefficient quantization error.
- Numerically justified coefficient rounding strategies.
- Numerical optimization of window parameters.
- Reproducible and deterministic coefficient generation.

Ensure that normalization or correction of individual polyphase branches does not inadvertently introduce undesirable frequency-domain or time-domain errors.

For the preferred Nyquist-centered structure, do not inadvertently destroy exact interpolation of original samples through global normalization.

Investigate the consequences of retaining an exact unity center coefficient versus alternative normalization approaches.

Do not introduce unconstrained per-coefficient optimization that violates the windowed-sinc design requirement.

Prefer offline coefficient generation and validation rather than introducing unnecessary complexity into the real-time processing path.

## 12. Frequency-domain and time-domain validation

Develop a comprehensive, reproducible validation methodology covering:

- Maximum absolute passband magnitude deviation.
- Peak-to-peak passband ripple.
- Passband ripple structure and periodicity.
- Maximum stopband magnitude.
- Integrated stopband energy.
- Residual spectral images.
- Transition-region reconstruction error.
- Phase response.
- Group delay.
- Broadband pre/post-echo measurements following Purifi's methodology.
- Reconstruction residual against an arbitrary-precision reference.
- DC gain and polyphase gain consistency.
- Near-Nyquist input behavior.
- Exact preservation of original sample positions.

Use appropriate test signals, including:

- Impulses.
- Band-limited transients.
- Single tones.
- Multitones.
- Swept sines.
- Noise.
- Representative music.
- Adversarial numerical test cases.

Distinguish mathematically necessary reconstruction ringing from additional temporal artifacts introduced by practical filter implementation.

Use appropriately band-limited, gain-matched, and delay-aligned reference signals when measuring reconstruction residuals.

Distinguish broadband delayed replicas of the input signal from oscillatory errors concentrated near the reconstruction filter's transition band.

### Windowed-sinc versus equiripple temporal-error hypothesis

Explicitly investigate the following hypothesis:

Conventional windowed-sinc filters may exhibit substantially less broadband pre/post-echo energy than equiripple filters with equivalent peak passband ripple, because windowed-sinc error is often concentrated near the transition band rather than distributed uniformly throughout the passband.

Purifi's paired-echo model is particularly applicable to approximately sinusoidal ripple distributed throughout the signal passband.

A uniform sinusoidal magnitude error can produce scaled, time-shifted copies of the original band-limited signal.

Windowed-sinc ripple may instead decrease substantially away from the transition band, causing its temporal reconstruction errors to have a different spectral character.

Do not assume this hypothesis is universally true.

Equiripple extrema do not necessarily form a perfectly periodic cosine ripple, and peak ripple alone does not determine the temporal distribution of the resulting error.

Investigate:

- Matched windowed-sinc and equiripple filters with comparable peak passband ripple.
- Matched passband and stopband specifications.
- Equal-length designs where useful.
- Frequency-dependent ripple magnitude.
- Ripple periodicity.
- Fourier transforms of the passband error.
- Broadband versus frequency-localized temporal errors.
- Peak pre/post-echo amplitudes.
- Integrated temporal-error energy.
- Dependence on stimulus bandwidth and spectral content.

Use equiripple designs as comparative controls, not production candidates.

Determine whether peak passband ripple is an adequate proxy for the specific temporal artifacts discussed by Purifi.

Quantify whether windowed-sinc designs offer additional temporal-error advantages beyond their already exceptional peak ripple specifications.

### Temporal extent of reconstruction errors

Longer filters can produce smaller reconstruction errors with greater temporal extent.

For example, a symmetric 20,000-tap FIR at 192 kHz has approximately ±52 ms of temporal support around its center.

This does not imply that residual echoes are concentrated at ±52 ms.

Investigate:

- Peak residual magnitude as a function of time.
- Integrated residual energy.
- Distribution of broadband pre/post-echo energy.
- Temporal extent of reconstruction errors.
- Whether dominant residual errors move further from the main signal as filter length increases.
- The relevance of these observations to the psychoacoustic literature referenced by Purifi, including temporal masking and historical pre-echo studies.

Do not assume that longer temporal support implies greater audibility.

Do not make unsupported perceptual claims about error levels far below the effective output resolution.

### Verification of extreme specifications

Ensure that the measurement methodology itself has sufficient numerical precision, frequency resolution, and dynamic range to substantiate claimed performance.

Do not rely solely on FFT plots or coarse frequency sweeps to establish extremely low worst-case ripple.

Investigate reliable methods for identifying response extrema and verifying error bounds, including:

- Arbitrary-precision frequency-response evaluation.
- Adaptive frequency sampling.
- Numerical optimization of response extrema.
- Analytical bounds where practical.

Independently validate every recommended coefficient set, including coefficient sets derived through reuse or subsampling.

### Phase I deliverables

Produce:

- Quantitative comparisons of promising window families.
- Verified candidate coefficient sets.
- Reproducible coefficient-generation and validation code.
- Filter-design Pareto frontiers across representative prototype lengths.
- Frequency-domain and time-domain measurements.
- Analysis of the windowed-sinc versus equiripple temporal-error hypothesis.
- Comparisons of Nyquist-centered and strict-stopband designs.
- A shortlist of promising filter structures for runtime research.
- Preliminary conclusions about coefficient reuse.

Record all findings persistently before proceeding.

---

# Phase II — Runtime Convolution Research

## 13. Direct time-domain polyphase convolution

Explore the most computationally efficient implementations of single-stage integer polyphase interpolation.

For interpolation factor L, decompose the prototype FIR into L interleaved coefficient sets operating directly on the original input sample history, avoiding explicit zero insertion and unnecessary multiplication by zero.

Investigate:

- SIMD across taps.
- SIMD across output samples.
- SIMD across polyphase branches.
- SIMD across audio channels.
- Simultaneous evaluation of multiple polyphase branches.
- Reuse of input sample loads across branches.
- Reuse of coefficients across output samples.
- Reuse of coefficient loads across audio channels.
- Coefficient symmetry within and between branches.
- Elimination of structurally zero coefficients.
- Pure-delay branch handling.
- Multiple independent accumulators.
- Loop unrolling.
- Register pressure.
- Instruction scheduling.
- Fused multiply-add operations.
- Horizontal reduction strategies.
- Cache-aware coefficient layouts.
- Sample history layouts.
- Mirrored circular buffers.
- Block processing without additional buffering latency.
- Compile-time specialization for supported interpolation factors and filter lengths.

Do not assume that the most obvious polyphase implementation is the most efficient.

### Specific high-priority NEON kernel candidate

Investigate a kernel organized around channel-interleaved stereo SIMD processing.

Store the input history as consecutive stereo FP64 pairs:

`[L0, R0], [L1, R1], ...`

Each 128-bit NEON vector represents a complete stereo sample.

Arrange coefficients in tap-major order, allowing coefficients for multiple polyphase branches to be loaded together.

For a general 4× interpolator, one input-history load can be reused across all four polyphase branches.

Use AArch64 by-element FMLA instructions where appropriate, allowing a packed coefficient vector to supply scalar coefficients without separate broadcast instructions.

A conceptual inner-loop operation is:

```asm
ldr  q0, [history]
ldr  q1, [coefficients]
ldr  q2, [coefficients, #16]

fmla v16.2d, v0.2d, v1.d[0]
fmla v17.2d, v0.2d, v1.d[1]
fmla v18.2d, v0.2d, v2.d[0]
fmla v19.2d, v0.2d, v2.d[1]
```

This conceptual arrangement performs:

- One stereo history vector load.
- Two packed coefficient vector loads.
- Four vector FMA instructions.
- Eight scalar FP64 MACs.
- No horizontal SIMD reductions.

Each accumulator already contains a complete stereo output pair.

The nominal ratio of three vector loads to four vector FMAs is promising relative to Cortex-A72 execution and load-throughput limits.

This instruction sequence is an illustrative starting point, not a complete kernel or demonstrated optimal implementation.

### Specialization for Nyquist-centered filters

Adapt this candidate to the preferred Nyquist-centered structure, where one polyphase branch is a pure delay.

Investigate efficient packing of the remaining three coefficient streams.

Do not assume that the same memory layout is optimal for both three active branches and four active branches.

Determine how best to handle:

- The exact-delay output.
- Packed coefficients for three active branches.
- Alignment and padding.
- Reuse of coefficient loads across multiple input instants.
- Unequal phase lengths.
- Filter boundaries.
- Coefficient symmetry.
- Register utilization.

Avoid unnecessary multiplication or accumulation for the pure-delay branch.

### Multiple independent accumulation chains

Investigate processing multiple consecutive input instants simultaneously to increase the number of independent accumulation chains and potentially improve coefficient reuse.

Benchmark configurations with approximately:

- Four independent accumulators.
- Eight independent accumulators.
- Twelve independent accumulators.
- Sixteen independent accumulators.

Adapt these counts as appropriate for three active polyphase branches.

Do not assume that additional accumulators necessarily improve performance.

Verify Cortex-A72 execution latency and accumulator forwarding latency independently.

In particular, distinguish total FMA instruction latency from dependent-accumulator latency when estimating the number of independent chains required to sustain maximum throughput.

Investigate register pressure, compiler register allocation, spilling, load reuse, and instruction scheduling.

### Coefficient symmetry

Do not assume that exploiting coefficient symmetry automatically doubles runtime performance.

On FMA hardware, replacing two independent FMAs with a mirrored-sample addition followed by an FMA may not reduce the total arithmetic instruction count.

Nevertheless, symmetry may improve performance by reducing:

- Coefficient loads.
- Coefficient storage.
- Cache pressure.
- FMA execution-resource utilization.

Investigate actual instruction scheduling and microarchitectural consequences.

Also recognize that symmetry of the complete prototype does not necessarily translate into independent symmetry within every polyphase branch. Some branches may instead be mirrored counterparts of other branches.

Benchmark symmetry-based kernels against straightforward FMA kernels.

All optimizations must preserve mathematical equivalence to the intended single-stage FIR convolution, subject to explicitly characterized floating-point rounding errors.

## 14. Cortex-A72 microarchitectural optimization

Investigate the Cortex-A72 microarchitecture using authoritative technical documentation and relevant measured microbenchmarks.

Consult ARM's Cortex-A72 Software Optimization Guide rather than accepting throughput assumptions from this prompt without verification.

Consider:

- NEON FP64 vector arithmetic throughput.
- FMA instruction throughput and latency.
- Dependent-accumulator forwarding latency.
- By-element FMLA throughput.
- Floating-point execution resources.
- Load/store throughput.
- Instruction scheduling.
- Dependency chains.
- Register availability.
- L1 and L2 cache capacities and behavior.
- Shared L2 bandwidth.
- Hardware prefetching.
- Alignment.
- Contiguous memory access.
- Compiler-generated machine code.

Compare implementations using:

- Portable Rust.
- Compiler autovectorization.
- Rust `wide`.
- Native AArch64 NEON intrinsics.
- Specialized assembly only where justified by substantial demonstrated benefits.

Investigate whether Rust intrinsics can generate the desired by-element FMLA instruction sequences without unnecessary broadcasts, moves, spills, or other overhead.

Inspect generated machine code for the most promising kernels.

Develop realistic sustained-throughput models rather than relying on theoretical peak FLOPS.

### Arithmetic throughput model

For conventional direct polyphase convolution, ignoring structural zeros and other optimizations:

Stereo MACs per second = 2 × input sample rate × prototype tap count.

For stereo 48 kHz input:

MACs per second = 96,000 × prototype tap count.

For example:

| Prototype taps | Nominal stereo GMAC/s |
|---|---|
| 4,096 | 0.393 |
| 8,192 | 0.786 |
| 16,384 | 1.573 |
| 32,768 | 3.146 |
| 65,536 | 6.291 |

For a Nyquist-centered 4× filter, the effective arithmetic requirement may be approximately 75% of these values before other optimizations.

Verify the applicable Cortex-A72 instruction throughput limits.

A nominal throughput of one 128-bit FP64 vector FMA per cycle corresponds to two FP64 MACs per cycle per core, or a theoretical peak of 6 GMAC/s across two cores at 1.5 GHz.

This is an arithmetic ceiling, not an expected sustained convolution throughput.

Account for loads, stores, addressing, dependency chains, instruction scheduling, synchronization, cache behavior, and real-time headroom.

Do not extrapolate real-time performance from peak FLOPS alone.

### Cache and working-set considerations

A 12,000–25,000-tap FP64 prototype occupies approximately 94–195 KiB before accounting for sample history, padding, alternative coefficient layouts, and other processing state.

Such coefficient sets exceed the capacity of an individual Cortex-A72 L1 data cache, although cache residency depends on how work and coefficients are partitioned.

Investigate whether performance becomes limited by:

- L1 capacity.
- L1/L2 transfer bandwidth.
- Shared L2 capacity or bandwidth.
- Coefficient duplication across cores.
- Sample-history duplication.
- Memory access patterns.
- Instruction throughput.

Pay particular attention to reusing coefficients and sample-history loads rather than repeatedly streaming identical data through the cache hierarchy.

Investigate blocking or tiling strategies that improve cache reuse without introducing additional buffering latency or unnecessary implementation complexity.

Identify performance changes at cache-capacity boundaries.

Determine whether the optimal convolution kernel changes as filter length increases.

## 15. Multicore architecture

Investigate how best to distribute the workload across approximately two Cortex-A72 cores.

Compare:

- One core per audio channel.
- Partitioning work across polyphase branches.
- Partitioning work across output samples.
- Simultaneous stereo SIMD processing on each core with work partitioned across branches or samples.
- Other efficient work-distribution strategies consistent with the required architecture.

One core per channel provides straightforward independent processing state and minimal coordination.

However, it may duplicate coefficient loads and lose opportunities to reuse each coefficient across both audio channels.

Channel-interleaved SIMD processing may improve coefficient reuse, avoid horizontal reductions across taps, and alter cache behavior.

Do not assume either approach is superior.

For the preferred Nyquist-centered 4× design, consider how the presence of three active convolution branches affects workload balance across two cores.

Quantify:

- Synchronization overhead.
- Scheduling overhead.
- Cache contention.
- Inter-thread communication.
- Workload imbalance.
- Coefficient and history duplication.
- Scaling efficiency.
- Worst observed wall-clock block processing time.

Clearly distinguish aggregate CPU consumption from wall-clock processing latency and per-core deadline utilization.

Avoid adding unnecessary buffering or synchronization latency merely to improve throughput benchmarks.

## 16. Numerical accuracy of runtime convolution

At the proposed ripple and attenuation levels, floating-point implementation errors may dominate the theoretical filter response.

Investigate:

- FP64 coefficient quantization.
- FP64 multiplication and accumulation error.
- FMA versus separate multiplication and addition.
- Sequential summation.
- Multiple independent accumulators.
- Pairwise summation.
- Compensated summation.
- Summation ordering.
- Cancellation and worst-case numerical behavior.
- Numerical differences between SIMD implementations.
- Periodic numerical errors across polyphase branches.
- Phase-dependent gain errors and resulting spectral images.
- Compiler floating-point optimization behavior.
- Subnormal-number handling.
- Effects of flush-to-zero behavior, where applicable.

Do not infer the numerical error floor of a long convolution directly from FP64 machine epsilon.

Accumulation error depends on filter length, coefficient magnitudes, signal properties, cancellation, summation order, and implementation.

Determine the actual numerical behavior of each promising kernel.

Evaluate numerical performance with realistic audio signals and adversarially constructed signals.

Use arbitrary-precision reference implementations where appropriate.

Determine whether more accurate accumulation strategies provide meaningful improvements relative to their computational cost.

### Separate accuracy limits

Explicitly distinguish four separate sources of error:

1. The mathematical response of the finite-length filter.
2. The response of the quantized FP64 coefficients.
3. The realized output of the actual runtime convolution.
4. The final output quantization and dithering.

Determine where each becomes the dominant limitation.

### Output word length and dithering

Investigate actual output sample formats supported by the target HAT and audio pipeline.

Distinguish physical transport/container word length from effective sample resolution.

Do not assume that a 32-bit transport necessarily provides 32-bit conversion resolution.

Evaluate the implications of:

- 24-bit integer output.
- 32-bit integer output where supported.
- Final quantization.
- Appropriate dithering.
- Interpolation overshoot and headroom.
- Existing Contour output-format conversion.

Quantify integrated quantization noise and spectral error characteristics under the actual output format.

Recognize that integrated quantization noise is not a hard threshold below which coherent spectral artifacts cease to exist or become unmeasurable. Averaging and spectral processing gain can reveal coherent errors below the integrated noise floor.

Nevertheless, explicitly identify when further internal numerical improvements become predominantly mathematical rather than meaningful improvements to the delivered digital output.

Do not spend disproportionate effort developing expensive compensated-summation schemes if simpler FP64 accumulation already places the relevant error mechanisms sufficiently below output-format limitations.

Retain enough numerical margin that the resampler does not materially degrade the output through additional coherent distortion, images, or systematic errors.

### Phase II deliverables

Produce:

- Candidate direct polyphase convolution kernels.
- Generated machine-code analysis.
- Analytical Cortex-A72 performance models.
- Numerical-accuracy comparisons.
- Preliminary cache and memory-traffic models.
- Candidate multicore architectures.
- Native Raspberry Pi benchmark infrastructure.

Record all findings persistently before proceeding.

---

# Phase III — Physical Raspberry Pi 4 Benchmarking

## 17. Native hardware experimentation

Use the provided SSH access to execute benchmarks directly on the target Raspberry Pi 4.

Establish an iterative workflow:

1. Select or revise candidate convolution kernels.
2. Build native or appropriately cross-compiled benchmark binaries.
3. Deploy research binaries to the dedicated benchmark directory.
4. Execute controlled native benchmarks.
5. Retrieve machine-readable results.
6. Analyze observed performance and numerical accuracy.
7. Inspect generated machine code and relevant hardware-counter results.
8. Identify bottlenecks.
9. Revise implementations.
10. Repeat until quantitative stopping criteria are reached.

Do not treat Apple Silicon measurements or emulated AArch64 execution as substitutes for native Cortex-A72 performance measurements.

Do not fabricate or infer hardware measurements that have not been performed.

Where hardware performance counters are unavailable or restricted, document the limitation and use appropriate alternative measurements.

## 18. Benchmark design

Develop reproducible microbenchmarks and end-to-end streaming benchmarks for the most promising implementations.

Measure:

- Sustained output samples per second.
- MAC throughput.
- CPU cycles per input and output sample.
- Aggregate and per-core CPU utilization.
- Worst observed block processing time.
- Processing-time distributions.
- Cache behavior where measurable.
- Scaling across two cores.
- Synchronization overhead.
- Performance as a function of prototype filter length.
- Numerical accuracy as a function of implementation strategy.
- Long-duration performance stability.

Benchmark a sufficiently broad range of filter lengths to establish hardware limits rather than stopping once conventional audio performance targets are reached.

Investigate realistic processing block sizes consistent with Contour's existing architecture.

Do not rely exclusively on large offline processing blocks that maximize throughput but are unrepresentative of real-time streaming.

Report isolated convolution performance separately from complete resampler and combined Contour processing performance.

Include benchmark correctness checks to prevent compiler dead-code elimination or other invalid benchmark results.

Use repeated measurements and appropriate statistical summaries to distinguish actual improvements from measurement variability.

Where practical, collect hardware performance counters for:

- CPU cycles.
- Instructions retired.
- L1 data-cache misses.
- L2 cache behavior.
- Branch behavior.
- Other relevant architecture-specific events.

Interpret counters according to their documented semantics.

## 19. Hardware and environmental controls

Document:

- Raspberry Pi model and board revision.
- Actual processor clock frequency.
- Operating-system version.
- Kernel version.
- Cooling configuration.
- Ambient temperature where available.
- Sustained processor temperatures.
- Thermal throttling status.
- CPU frequency governor.
- Compiler version.
- Rust toolchain version.
- Compiler flags and target features.
- Thread affinity.
- Scheduling policy.
- Background system workload.
- Relevant memory and cache configuration.

Raspberry Pi 4 operating frequencies may vary between configurations and board revisions.

Do not assume a particular 1.5 or 1.8 GHz clock without verifying the actual configuration.

Use sustained benchmarks long enough to expose thermal throttling and frequency changes.

Investigate both controlled peak-performance conditions and realistic operating conditions.

Record any hardware or operating-system limitations that affect interpretation of results.

Do not change persistent system settings, cooling configuration, clock limits, or production services without explicit authorization.

## 20. Real-time performance and computational headroom

Account for:

- Audio callback deadlines.
- Worst observed execution times.
- Scheduling jitter.
- Operating-system interference.
- Frequency scaling.
- Thermal behavior.
- Cache contention.
- Existing Contour DSP workloads.
- Performance margins required for glitch-free playback.

Do not confuse high average processing throughput with guaranteed real-time suitability.

Distinguish measured deadline behavior from formal worst-case execution-time guarantees.

Determine the maximum practical prototype filter length for stereo 48 → 192 kHz operation with sufficient real-time headroom.

Characterize several operating envelopes:

- Conservative sustained workload.
- Moderate sustained workload.
- Aggressive but demonstrably reliable sustained workload.
- Maximum benchmark throughput without real-time guarantees.

Recommend a production operating envelope based on sustained performance and deadline reliability rather than maximum benchmark throughput.

Where practical, benchmark interaction with representative existing Contour DSP workloads without modifying the production installation.

### Phase III deliverables

Produce:

- Native Raspberry Pi 4 benchmark results.
- Sustained throughput and real-time performance envelopes.
- Cache-capacity and bandwidth observations.
- Numerical-accuracy comparisons.
- Multicore scaling measurements.
- Maximum practical filter lengths for supported conversions.
- Identified microarchitectural bottlenecks.
- Justification for the selected runtime kernel or shortlisted kernels.

Persist raw benchmark data and relevant metadata.

If SSH access or hardware availability becomes interrupted, preserve completed research and identify the precise remaining experiments rather than substituting speculative measurements.

---

# Phase IV — Joint Optimization and Final Recommendations

## 21. Performance-versus-accuracy optimization

Use the results of the filter-design, numerical-accuracy, and runtime-performance investigations to jointly optimize the complete solution.

Do not optimize filter design and runtime implementation entirely independently.

A particular filter structure may allow more efficient convolution, permitting a substantially longer prototype within the same computational budget.

For example, structural zeros, coefficient symmetry, polyphase organization, cache behavior, and accumulation strategy may alter which filter design is optimal under real runtime constraints.

Construct quantitative Pareto frontiers covering:

- Computational cost versus passband ripple.
- Computational cost versus stopband attenuation.
- Computational cost versus preserved bandwidth.
- Stopband attenuation versus preserved bandwidth.
- Transition-region width versus computational cost.
- Combined reconstruction error versus computational cost.
- Numerical accuracy versus accumulation cost.
- Filter length versus sustainable real-time performance.
- Filter length versus inherent group delay.
- Coefficient reuse versus conversion-specific optimization.

Where passband ripple and stopband attenuation are tightly coupled, represent them as such rather than manufacturing an artificial independent optimization dimension.

Investigate achievable bandwidth at multiple error targets, including approximately 160, 180, 200, 220, 240, and 260 dB attenuation.

Identify where improvements become disproportionately expensive or numerically insignificant.

Evaluate designs across all supported conversions, with particular emphasis on stereo 48 → 192 kHz.

Recommend designs using the specified reconstruction quality hierarchy.

### Nyquist-centered design preference

Give particular consideration to the Nyquist-centered structure when selecting final designs.

We are willing to accept a very narrow region of imperfect image rejection surrounding input Nyquist if it provides substantial advantages elsewhere.

Examples of potentially worthwhile benefits include:

- Significantly narrower overall transition bandwidth.
- Greater preserved signal bandwidth.
- Higher stopband attenuation.
- Lower passband ripple.
- Lower temporal reconstruction error.
- Lower runtime computational cost.
- Greater real-time headroom.
- Exact preservation of original sample positions.

Quantify these benefits against the actual transition-region reconstruction errors.

Do not automatically recommend the strict-stopband design merely because its attenuation specification begins at a lower frequency.

Equally, do not automatically recommend the centered design merely because it is computationally cheaper.

The preferred outcome is exceptionally accurate reconstruction throughout nearly the entire original signal bandwidth, with any significant deviations confined to an explicitly characterized narrow transition region.

### Output-aware optimization

Report maximum mathematically achievable performance separately from the recommended practical operating point.

An expensive filter or accumulation strategy may provide superior internal numerical results without meaningfully improving the delivered 24-bit or 32-bit output.

Quantify such differences rather than dismissing mathematical improvements or automatically treating them as worthwhile.

Our interest in extreme numerical accuracy is legitimate, but its cost and consequences must be explicit.

Do not arbitrarily consume the entire available computational budget if additional expenditure produces no meaningful improvement in realized reconstruction accuracy.

## 22. Contour integration considerations

Investigate the implications of integrating the proposed resampler into Contour, including:

- Placement before or after PEQ processing.
- Computational implications of running PEQ at elevated sample rates.
- Frequency-response implications of processing PEQ at different sample rates.
- Existing time-varying biquad behavior.
- Sample-rate negotiation.
- Automatic selection of supported integer interpolation factors.
- Output-device sample-rate limitations.
- Filter initialization and state management.
- Stream startup, shutdown, and flushing.
- Glitch-free configuration changes.
- Latency reporting and compensation.
- Preservation of FP64 processing throughout the signal chain.
- Interpolation overshoot and headroom.
- Output quantization and dithering.
- Streaming continuity.
- Block-boundary correctness.
- Behavior when a selected configuration cannot reliably meet real-time deadlines.

Investigate how the approximately two-core resampling budget interacts with Contour's existing DSP workload on the remaining available computational resources.

Account for ordinary operating conditions and demanding but realistic PEQ configurations.

Do not assume that all remaining CPU capacity is freely available to the audio processing pipeline.

Investigate whether the exact interpolation property is maintained at the resampler boundary, while recognizing that subsequent DSP or output-format conversion may intentionally alter those samples.

Do not introduce internal downsampling, fractional resampling, cross-family conversion, cascaded interpolation, FFT convolution, or other functionality outside the specified scope.

Prefer simple, maintainable, auditable integration strategies consistent with Contour's existing architecture.

## 23. Research stopping criteria

Search the permitted problem space broadly and deeply, but avoid an indefinitely expanding investigation.

Use the following quantitative thresholds as initial definitions of meaningful improvement:

| Optimization metric | Initial meaningful improvement threshold |
|---|---|
| Sustained convolution throughput | ≥5% |
| Transition width at fixed error targets and computational cost | ≥2% reduction |
| Stopband attenuation at fixed bandwidth and computational cost | ≥6 dB |
| Maximum passband ripple | ≥2× reduction |
| Numerical reconstruction residual | ≥6 dB reduction |
| Working-set size or memory traffic | ≥10% reduction |
| Real-time headroom | Meaningful improvement in measured deadline margins or processing-time tails |

These thresholds are starting points, not absolute rules.

Smaller improvements may be worthwhile if they:

- Combine with other improvements.
- Reduce implementation complexity.
- Improve numerical robustness.
- Reduce processing-time variability.
- Eliminate a demonstrated bottleneck.
- Improve portability or maintainability without sacrificing performance.

Improvements below established numerical or output-format limitations should not automatically qualify merely because they satisfy a relative threshold.

Account for benchmark variability when judging whether a measured performance improvement is real.

### Filter-design exploration

Converge when:

- Major relevant window families and structural alternatives have been investigated.
- Promising designs have been independently validated.
- Additional window exploration is no longer materially improving the relevant Pareto frontiers.
- Remaining limitations are understood or clearly identified.

### Runtime kernel exploration

Converge when:

- Major SIMD, memory-layout, accumulation, and multicore strategies have been compared.
- The specific high-priority stereo NEON kernel and relevant variations have been investigated.
- Dominant performance bottlenecks are understood.
- Additional kernel complexity is not producing meaningful improvements.
- Native hardware evidence supports the conclusions.

### Joint optimization

Converge when:

- Recommended designs satisfy architectural and reconstruction quality requirements.
- Performance margins are supported by native hardware measurements.
- Further improvements would require disproportionate computational resources or implementation complexity.
- Important trade-offs and remaining uncertainties are documented.

Do not terminate exploration merely because a conventional audio transparency threshold has been exceeded.

Equally, do not continue searching indefinitely when additional effort no longer advances our stated engineering objectives.

Document promising unexplored directions separately from work required to complete the current investigation.

## 24. Final deliverables

Produce a comprehensive research report containing:

1. Relevant literature, technical references, and existing implementations.
2. Critical analysis of Purifi's reconstruction filter and pre/post-echo arguments.
3. Mathematical analysis of candidate windowed-sinc filter designs.
4. Quantitative comparisons of window functions and filter parameters.
5. Analysis of the coupling between passband ripple and stopband attenuation.
6. Verified coefficient sets and frequency/time-domain measurements.
7. Evaluation of the windowed-sinc versus equiripple temporal-error hypothesis.
8. Analysis of Nyquist-centered versus strict-stopband filter structures.
9. Quantification of transition-region reconstruction errors.
10. Comparison of universal, interpolation-factor-specific, and conversion-specific coefficient strategies.
11. Reproducible high-precision coefficient-generation code.
12. Prototype direct time-domain polyphase convolution kernels.
13. Numerical-accuracy comparisons and output-format limitations.
14. Detailed Cortex-A72 microarchitectural analysis.
15. Reproducible native performance benchmarks.
16. Actual physical Raspberry Pi 4 benchmark results.
17. Performance-versus-accuracy Pareto frontiers.
18. Sustainable maximum filter lengths on approximately two Raspberry Pi 4 cores.
19. Recommended filter specifications and runtime implementations for each supported conversion.
20. Justification of recommendations according to the reconstruction quality hierarchy.
21. Integration recommendations for Contour.
22. Remaining uncertainties and potential future research directions.

For each recommended conversion, provide a concise specification table containing:

- Input and output sample rates.
- Interpolation factor.
- Prototype filter length.
- Effective nonzero coefficients per phase.
- Number of active convolution branches.
- Whether a pure-delay branch exists.
- Window type and parameters.
- Sinc cutoff frequency.
- Passband edge in Hz and percentage of input Nyquist.
- Maximum absolute passband deviation.
- Stopband edge.
- Total transition width.
- Transition width below and above input Nyquist.
- Worst-case stopband attenuation.
- Worst-case residual imaging for passband-limited input.
- Worst-case residual imaging across the complete input bandwidth.
- Desired-signal attenuation within the transition region.
- Combined transition-region reconstruction error.
- Measured broadband pre/post-echo performance.
- Temporal extent and distribution of reconstruction residuals.
- Numerical reconstruction residual.
- Inherent group delay.
- Coefficient storage and working-set requirements.
- Measured computational requirements.
- Expected real-time performance margin.
- Relevant output-format limitations.
- Whether coefficients are shared with another conversion.

Clearly identify which results are:

- Analytically derived.
- Numerically verified.
- Measured on available development hardware.
- Measured on physical Raspberry Pi 4 hardware.
- Estimated from architectural models.
- Conditional on additional measurements.

Keep experimental prototypes separate from production code.

Do not implement the production Contour feature as part of this investigation.

Ensure that the complete investigation, raw results, reproducible experiments, and final conclusions are preserved in the dedicated research directory.

## 25. Research philosophy

The architectural constraints are deliberately narrow, but the remaining filter-design, numerical-analysis, and microarchitectural optimization space is substantial.

Search that space broadly before converging on a recommendation.

Do not merely find the first implementation that exceeds conventional audio quality requirements.

Investigate how much further we can push performance and accuracy using the available computational resources.

Challenge assumptions about:

- Optimal window selection.
- Filter length.
- Cutoff placement.
- Coefficient generation.
- Coefficient reuse.
- Structural optimizations.
- Convolution kernels.
- SIMD organization.
- Multicore partitioning.
- Numerical precision.
- Cache behavior.
- Hardware utilization.

Prioritize demonstrated performance, mathematical correctness, reproducibility, real-time reliability, and maintainability.

Use the actual Raspberry Pi 4 to close the experimental loop wherever hardware-dependent questions arise.

Avoid unnecessary complexity and optimizations that cannot be shown to provide meaningful benefits.

Do not sacrifice a higher-priority reconstruction attribute for a lower-priority one without compelling quantitative justification.

Do not make unsupported claims about audibility or perceptual superiority.

The central research question is:

**How close to mathematically ideal band-limited interpolation can a single-stage, FP64, direct time-domain polyphase windowed-sinc interpolator get using approximately two Cortex-A72 cores on a Raspberry Pi 4, when exceptionally low passband ripple is required, stopband attenuation is prioritized, preserved bandwidth is subsequently maximized, and a narrow Nyquist-centered transition region is an acceptable trade-off for substantially better overall performance?**