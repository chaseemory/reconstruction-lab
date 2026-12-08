# Reconstruction Lab VIII — Ordinary Decibels

**On 20 kHz transients, the sharp linear-phase DAC model moved the worst tracked crest by 0.34 ns. Its magnitude-matched minimum-phase partner moved one by 19.3 µs. On 20 kHz music, actual SoX VHQ came within −177.7 dB of the independent waveform in signal-relative RMS.** Each figure answers a different question. Bandwidth determines which part of the source survives, phase determines where features land, and final integer codes depend on the magnitude of the remaining error.

We measured six digital filter models, the actual SoX rate effect, and Standard’s existing FP64 outside-in kernel on an Apple M1. The survey covers ESS ES9039Q2M as used in the SMSL RAW-MDA1, AKM AK4493S, TI/Burr-Brown PCM1792A and Philips SAA7220. The available manufacturer specifications constrain families of possible responses. The six model results belong to the published coefficients in this study. No physical DAC was measured. [Manufacturer survey and selections](SURVEY.md) · [Measurement definitions](METHODS.md) · [Reproduction](REPRODUCE.md)

## Eight ways to reconstruct the same input

Ep is the worst absolute magnitude error from unity through 20 kHz at **48 kHz** input, expressed in relative dB. Stop is the worst leakage past each design’s stop edge. Crest is the largest successfully tracked displacement on 378 matched 20 kHz cases. The PCM column compares each path with Standard over 442,368 shared-dither comparisons on a separate analytical 20 kHz cohort. Music errors are relative to the RMS of independently reconstructed source PCM, pooled over seven stereo excerpts at their original input rates.

| Digital path | Ep, dB | Stop, dB | Worst crest | 24-bit codes changed | Original music error, dB | 20 kHz music error, dB |
|---|---:|---:|---:|---:|---:|---:|
| Sharp linear equiripple | −70.2 | −121.8 | 0.344 ns | 83.61% | −50.4 | −75.8 |
| Sharp minimum phase | −70.2 | −121.8 | 19.3 µs | 97.69% | −20.3 | −20.5 |
| Slow linear | −13.8 | −94.2 | 1.50 µs | 91.14% | −38.6 | −40.9 |
| Slow minimum phase | −13.8 | −94.2 | 9.95 µs | 95.22% | −25.6 | −26.1 |
| Sharp two-stage Kaiser | −124.8 | −123.3 | 5.11 ps | 16.49% | −51.3 | −106.1 |
| Precision linear equiripple | −120.7 | −138.7 | 35.8 ps | 35.08% | −54.3 | −125.3 |
| SoX VHQ, linear, 95% | −180.9 | −180.7 | 1.38 ns | 0.128% | −43.9 | −177.7 |
| Contour Standard | −331.6 | −333.6 | 0.117 as | 0% by definition | −65.3 | −319.9 |

The consolidated data include lengths, delays, passband ripple, peak and integrated echo, waveform and derivative errors, crest/crossing/slope and relative feature timings, PCM difference magnitudes, and workload. SoX’s spectral columns measure its recovered pre-rounding transfer. Its waveform, timing and integer results use the executable. Standard’s 16× values are consistent with its earlier all-factor certified limits of −330.07/−330.68 dB. [Consolidated comparison](comparison.csv) · [Frequency bands at both input rates](frequency.csv) · [Frequency and phase figure](frequency.png) · [Conventional designs in detail](conventional.png)

On those same 378 analytical cases, median signal-relative waveform RMS error was **−74.3 dB** for the sharp linear filter, **−124.3 dB** for precision equiripple, **−175.5 dB** for SoX and **−319.8 dB** for Standard. SoX’s worst relative error was −95.1 dB. Its fixed 32-bit boundary step accounts for a much greater fraction of a quiet signal. The slow linear design moved from −45.0 dB at the median to −12.6 dB on its worst case as the stimulus put more weight near its knee. [Per-case waveforms and metadata](transients.csv.gz) · [Distribution summaries](transient-summary.csv)

## What moves a transient

The two sharp phase controls differ by less than 5 × 10⁻⁹ in normalized magnitude across the native spectrum. For an 18 kHz asymmetric pulse shifted 44/256 of a source frame, the sharp minimum-phase filter moved the crest **4.253 µs** after removing its DC group delay. Applying its desired-component phase alone predicted **4.254 µs**. For the sharp linear filter, low- and upper-band magnitude contributions of approximately +140 and −138 ps nearly canceled. Images shifted the crest further, leaving −6.26 ps overall. Image energy can have an outsized effect on maximum slope because each differentiation weights higher frequencies more heavily. [Signed mechanism experiments](mechanisms.csv) · [Independent roots](root-checks.csv)

Timing also depends on the alignment convention and on which crest can be identified. A fixed linear delay fit across the band moved the minimum-phase example to −10.03 µs. Across all 1,727 cases, 19 sharp minimum-phase crests had no eligible root in the search neighbourhood and 19 had multiple eligible roots. Both outcomes remain in the record. At 20 kHz the sharp linear worst crest came from the background transient at 80/256 of a frame, the sharp minimum-phase worst from the edge-rich burst at 32/256, and SoX’s worst from the quiet pulse at 7/256. At 20 kHz, the 95th-percentile relative disagreement between first-order and measured sharp minimum-phase crest displacements was about 79%. Widths, rise/decay durations and crest separations provide complementary measurements under a change in bulk delay. [Feature validity](feature-status.csv) · [Delay sensitivity](alignment.csv) · [Timing distributions](timing.png) · [All timing and derivative statistics](transient-summary.csv)

## What the broadband pulse revealed

On the common 14 kHz Chebyshev pulse, pre/post residual peaks were **−82.1/−82.1 dB** for sharp linear and **−62.2/−61.5 dB** for its minimum-phase partner. In this test, concentrating impulse energy toward the front increased the reconstruction residual on both sides of the analytical pulse. The two-stage Kaiser reached **−148.7 dB** on each side while satisfying the same sharp pass/stop envelope. Its ripple was concentrated where this pulse had little energy. The precision equiripple model reached −127.4 dB, SoX’s digital transfer −202.7 dB, and Standard −346.7 dB. Widening the pulse spectrum changes these results. [Full, projected, desired-only and image-only pulse results](echo.csv) · [Impulse, pulse and waveform figure](time.png)

## What reaches the delivered PCM

On **20 kHz music** the precision equiripple path differed from Standard on 42.83% of 24-bit codes, yet the RMS difference across all samples was only **0.769 LSB**. The corresponding sharp linear results were **99.70% and 195 LSB**. SoX differed on **0.125%** of 24-bit codes, with **0.0354 LSB RMS**. At 32 bits its values were 32.69% and 0.573 LSB. The actual executable’s signed 32-bit effect boundaries were measurable even with float64 file I/O. Replaying those conversions around the two recovered FIR stages reproduced every tested output code across 15 diagnostic cases. [Music PCM distributions](music-pcm.csv) · [SoX stage replay](sox-rounding.csv)

On **original-band music**, SoX differed from Standard on **94.66%** of 24-bit codes, with **7,642 LSB RMS**. Its earlier roll-off affects source content retained by Standard. Even Standard’s error relative to ideal cardinal interpolation rose from −319.9 to −65.3 dB on the pooled music when that upper-band content was admitted. Above-20-kHz source energy varied from 0.0000093% to 0.172% across the measured channels. Doubling the enclosing source history changed the ideal reference by at most 3.98 × 10⁻⁶ FS RMS. The direct candidate-to-Standard PCM comparison uses identical source frames. [Music summaries](music-summary.csv) · [Direct paired residuals](music-vs-standard.csv) · [Source energy](source-band-energy.csv) · [PSD and PCM figure](music-pcm.png)

On the 1,634,304 historical-subset dither comparisons, Standard matched the analytical reference at both 24 and 32 bits. Lab VII’s longer run resolved eight one-code differences at 32 bits in 209,190,912 comparisons. Repeated dither draws reuse the same waveforms. The figures measure digital reconstruction and delivered-code differences. A listening threshold or an analog output measurement would require separate evidence. [Historical subset and fixed-band counts](analytical-pcm.csv) · [Lab VII results](../07-beyond-binary64/dither-summary.csv)

For a conventional sharp design, transition width alone was a poor guide to in-band accuracy, and magnitude alone was a poor guide to transient timing. SoX approached Standard closely on band-limited music at 24-bit delivery. With original-band music the different transition responses were large enough to dominate the code comparison. Which specification matters most depends on the occupied bandwidth, the temporal feature, and the output depth.
