# Lab notes

- Use the actual 16× β=36 family from the M1 study. Preserve the original verified 65,537-, 1,048,577- and 1,572,865-tap banks by hash. The parameter is held fixed for all comparisons.
- The main timing experiment uses periodic analytical Fourier packets. Periodic extension supplies exact input history and a unique, explicitly specified trigonometric interpolant for runtime output. A separate nonperiodic sinc-squared pulse checks sensitivity to periodization. Keep all native rendering at FP64 and use high precision for the analytical grid and attribution.
- Strong phase-coherent high-frequency components deliberately stress transition and image rejection; report separately from common-passband observations. No gain, phase, delay or best-fit adjustments.

## December 6 results and checks

- Matched the three overlapping long banks against their previously qualified canonical and packed hashes. Verified the continuous pass and stop bands of all eight primary prototypes and the separate β=10 control. Selected high-precision test positions include the new edge points where the two long filters diverge.
- Evaluated the main and dense sweeps with both native backends. The copy branch, stereo sign relation and fractional-grid equivalence were checked at render time. Direct nonperiodic sinc² checks retained all required input history, including nonzero tails.
- At 23.5 kHz, the selected edge-heavy packet exposed a 66-fold finite-prototype improvement under high-precision summation. Input and coefficient rounding, packing where applicable, and FP64 summation explain the crossover. In RMS the two primary filters traded places over 916 matched cases. At 23.9 kHz the image term moved a symmetric crest as its offset changed, with opposite extrema at 1/4 and 3/4 sample.
- Added an 80-decimal independent reconstruction check on the worst common-band crest, crest-pair and maximum-slope times. Large stress distortions can defeat the sufficient local uniqueness gate. These entries retain waveform measurements and omit the uncertain temporal quantity.
- Six figures and the underlying tables cover length, absolute bandwidth, sub-sample position, waveform overlays, error mechanisms and frequency-resolved residuals. The 24-bit comparison uses the existing TPDF implementation. The stated physical comparison uses published specifications, with no listening or analog-chain measurement.
