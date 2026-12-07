# Fixed attenuation and an optional peak limiter

Measurements compare the same stereo samples after 4× reconstruction. All policies use a 0 dBFS ceiling and a saturating output. Fixed pads of 0, 1, 2, 3 and 6 dB show the effect of selectable headroom. Three additional fixed-gain controls use the minimum attenuation that covers the observed peak in one excerpt, one profile or the complete corpus. These retrospective pads require peak knowledge. A new track can exceed the observed maximum.

Across the 91 ten-second excerpts per profile, the smallest common clean pad was 1.803 dB (rounded). A 2 dB pad covered all five profiles. The limiter also covered all five while passing every sample through at unity on the saved tonal profile, the corrective profile at its saved listening level, and corrective EQ with loudness disabled.

| Excerpt result | Flat | Mild cut |
|---|---:|---:|
| Tracks with overs before protection | 71 / 91 | 12 / 91 |
| Tracks still clipping after 1 dB pad | 11 / 91 | 2 / 91 |
| Peak limiter reduction | 1.803 dB | 1.176 dB |
| Limiter time above 0.1 dB reduction | 2.025% | 0.0274% |
| Already-safe loud frames reduced by more than 0.1 dB | 4.378% | 0.0474% |
| Median excerpt RMS change with limiter | −0.00246 dB | 0 dB |
| RMS-matched residual with limiter, pooled | −42.73 dBr | −59.14 dBr |
| RMS-matched residual with 0 dB pad and saturation, pooled | −63.23 dBr | −82.02 dBr |
| RMS-matched residual with 1 dB pad and saturation, pooled | −84.72 dBr | −103.50 dBr |
| RMS-matched residual with 2 dB pad | Zero | Zero |

In the flat excerpts, unpadded saturation altered 0.504 seconds of stereo frames across 910 seconds. The limiter spread its gain change around those peaks. It preserved almost all of the original RMS level and produced a larger waveform residual than saturation. The fixed clean pad preserved the shape of the floating-point signal at a lower output level. These figures describe the measured ten-second windows. Full songs can require more headroom.

The prototype links left and right gain. Each approximately 1 ms block measures its largest absolute sample on either channel. The gain reduction at each block boundary covers the peaks of both adjacent blocks, and the release can recover at most 20 dB per second. Linear interpolation in dB keeps both endpoints and every intermediate gain safe for the current block. A streaming implementation would need up to two blocks of lookahead. Each excerpt resets the envelope, with its first block's reduction already known. The ceiling applies on the tested 4× output grid. The prototype does not measure subsequent analog or software reconstruction, dither, integer conversion, perceptual loudness or additional latency from the oversampling filter.

The per-track CSV counts output frames with either channel above ceiling by more than 1e-12 before saturation. It measures RMS change and rescales each candidate's stereo RMS to the unmodified floating-point reference for the residual calculation. The residual measures waveform change. A clean static attenuation cancels under matching. For the pooled residual we sum time-weighted residual energy and divide by time-weighted reference energy across tracks, using a separate matching gain for each excerpt. Gain-reduction duty counts time above 0.1 dB. A fixed pad therefore has 100% duty when it exceeds 0.1 dB. The clean-loud figure separately counts the share of already-safe frames with at least one channel between 0.5 and 1 in absolute magnitude (both channels at or below 1) that incur more than 0.1 dB of attenuation. A blank percentage means there were no such frames. The measurements do not establish audibility.

The transient check applies a normalized 4 ms Hann-windowed 1 kHz burst to the left channel and a later −6 dBFS burst to the right. Two sub-ceiling bursts pass bit-for-bit. Following a +3 dBFS burst, the second burst loses 2.43 dB at a 25 ms silent gap and 0.93 dB at 100 ms. At 300 ms it has recovered. Following a +6 dBFS burst, the 100 ms loss is 3.93 dB. A fixed clean pad loses the same 3 or 6 dB on every burst while preserving their relative level. The example isolates one consequence of stereo-linked release, including reduction of a clean event on the opposite channel.

Run `python3 limiter.py /path/to/arrays` with `{flat,tonal,corrective,corrective_eq,mild_cut}/NNN.npy` stereo FP64 excerpts. Then run `python3 limiter_summary.py` and `python3 limiter_transients.py`. The scripts require NumPy. Per-track IDs and native rates come from the original peak survey.
