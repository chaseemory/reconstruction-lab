# Reconstruction Lab

How accurately can a finite filter reconstruct the music between recorded samples, and what does that accuracy cost on real hardware? This lab grew out of Contour’s playback research. It contains direct, single-stage polyphase interpolators in floating-point and fixed-point arithmetic, independently generated references, coefficient banks, native benchmark traces, and the experiments that challenged the original conclusions.

[Research index](research/README.md) · [Reproduce an experiment](REPRODUCE.md) · [Coefficient catalog](coefficients/README.md) · [Original research brief](research/oversampling/BRIEF.md)

## Findings

**Exact mixed-width convolution took all three historical timing features below −330 dB.** At stereo 48 → 768 kHz, 66-bit input and 88-bit coefficients reduced the worst crest displacement from 1.95 attoseconds to 14.4 yoctoseconds. The 23,841-tap filter met all 1,875 M1 block deadlines at 6.59× the warmed cost of outside-in FP64. [Beyond Binary64](research/oversampling/beyond_binary64/README.md)

**FP64 arithmetic can improve transient reconstruction after the filter response has reached −330 dB.** Compensating four of Standard’s 618 folded rows reduced worst crest displacement from 1.95 to 1.12 as on the historical cohort, with 8.3% more warmed M1 CPU time. A deliberately shallow held-out crest moved farther, and even directly rounding the ideal waveform to FP64 left measurable timing errors. [Arithmetic, conditioning and timing study](research/oversampling/arithmetic_vi/README.md)

**One physical Pi 4 core sustained stereo 48 → 768 kHz at 98.85% of input Nyquist.** The high-bandwidth profile averaged 84.6% CPU, while a 98.09% profile averaged 51.8%. All four recommended families meet −330 dB coefficient-domain bounds across 2×–16×. The study reports scheduled-release completion times, competing-build failures and the finite-filter contribution on exact-edge transients. [Single-core bandwidth and timing study](research/oversampling/pi4_bandwidth/README.md)

**A 4,097-tap filter makes 16× interpolation practical on the Pi 4 within a 20 kHz passband at 44.1 kHz input.** A 3,841-tap design was the shortest found to meet the −320 dB coefficient limits at all four factors. Adding 16 taps per phase gave the 4,097-tap design at least 330 dB of rejection and reduced finite-filter error on difficult near-edge transients. Both completed one-minute stereo 48 → 768 kHz compute trials on a single Pi worker. [Minimum-cost interpolation study](research/oversampling/minimum_cost/README.md)

**A million taps bought another 126.34 Hz of passband at 48 kHz input.** In 916 matched transient cases inside the 65,537-tap filter’s preserved band, median RMS error was 1.280 × 10⁻¹⁷ of full scale with 65,537 taps and 1.282 × 10⁻¹⁷ with 1,048,577. Where the shorter filter attenuated wanted content, the difference was large. On a burst reaching 23,990 Hz, the shorter filter shifted the crest by 686 ns. The longer filter reconstructed that burst to a peak waveform error of 2.49 × 10⁻¹⁶ of full scale. [Transient reconstruction study](research/oversampling/TRANSIENT_RECONSTRUCTION.md)

![Waveforms and magnified reconstruction residuals in the common passband and near Nyquist](research/oversampling/transient_reconstruction/waveforms.png)

**One prototype supplies four interpolation factors.** Selecting every eighth, fourth, second, or first coefficient of a 65,537-tap 16× bank reproduced the independently generated 2×, 4×, 8×, and 16× coefficients bit for bit at equal input-time support. A single dense Kaiser β=36.03125 bank gave at least 327.43 dB of effective stopband rejection after packing. The β=36 design with its directly rounded packed companion reproduced the existing 4× deployment bank byte for byte. These rejection figures describe filter response. The reports measure runtime rounding and 24-bit delivery separately. [Canonical kernel study](research/oversampling/CANONICAL_KERNEL_REUSE.md)

**A single Pi 4 worker handled the primary 16,385-tap 4× design.** In a five-minute 48 → 192 kHz run with live EQ gestures, the revised kernel took 356.52 µs at P99 per 32 source frames, within a 666.67 µs audio interval. The review and follow-up explain why both coefficient packing and the assumed device queue mattered to that conclusion. [Review and corrected native measurements](research/oversampling/OPUS_REBUTTAL.md)

**The M1 sustained a million-tap stereo FIR at 48 → 768 kHz.** The original Accelerate implementation used 85.7% of the playback interval in a one-worker, one-minute trial. In a separate matched timing series, outside-in Accelerate took 18.09 ms per 1,024-frame block versus 64.83 ms for outside-in NEON. Instruction samples identified FP64 matrix operations in Accelerate. Worker counts describe application threads, and the follow-up measures CPU use separately. [M1 length sweep](research/oversampling/apple_M1.md) · [AMX and numerical residuals](research/oversampling/apple_M1_AMX.md)

**Reconstruction can put real music over full scale.** Across 91 complete recordings, 2 dB of extra headroom left 13 flat-EQ over-range stereo frames across seven tracks at 4×. A 3 dB pad left one frame. The study also measured saved EQ profiles and how often a limiter actually applied gain reduction. [Headroom and limiter study](research/oversampling/CLIPPING_HEADROOM_FOLLOWUP.md)

## Working in the lab

Start with the [research index](research/README.md) to find a report, its measurements, and the scripts that produced them. The [Contour final report and addenda](research/oversampling/FINAL_REPORT.md) record how the recommendation evolved. The [import record](references/IMPORT.md) identifies the source revisions and files captured here.

From a fresh checkout, run `python3 tools/check_banks.py` to verify the archived coefficient hashes and rebuild both recommended coefficient layouts into temporary storage. The [reproduction guide](REPRODUCE.md) covers full reruns and hardware-specific requirements.

Released under [GPL-3.0-or-later](LICENSE).
