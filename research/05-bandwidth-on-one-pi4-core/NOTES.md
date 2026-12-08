# Measurement decisions

The initial screen uses the previous 128-source-frame stereo NEON kernel, CPU 2 at regular Linux scheduling priority, 48 kHz input and 768 kHz output. Each call advances interleaved history. Completion latency is measured from the planned release. An elapsed interval starts at the common origin and includes late wakes and earlier overruns. The budget is 2,666.667 µs.

For selection, use process CPU seconds per audio second on a process pinned to one core. Treat the named occupancies as approximate ceilings, with at most two percentage points tolerance and separately state strict-cap results. Require P99.9 release-to-finish no higher than 90% of the period and zero observed deadline misses to call a trial comfortable. Repeat promising candidates in longer interleaved runs. Report failures and investigate block-size sensitivity separately. These gates describe the measurements on this host. They are engineering choices for this study.

## Coefficient and numerical decisions

Four previously certified recipes replayed with identical raw and packed SHA-256 digests. Three added nominal bands filled the requested grid. We screened nearby recipes, then certified the furthest measured bandwidth of each fixed bank at 0.01 percentage point resolution. Two searches (labels 9865 and 9870) found the same K, β and packed bytes. They have one hardware trace family.

Short screens used two randomized orders at 128 input frames. The first longer cohort used two 120-second trials per profile. We added short probes above the original finalists and measured 256 or 512 input frames where necessary. A newly selected block configuration required two runs of at least 90 seconds. Selection retains any earlier miss at the same profile and block size. Block-size changes leave all coefficients, input history and FIR arithmetic intact. The Pi was running its normal services. The study used no privileged scheduling changes.

The numerical comparison samples the ideal finite FIR, rounded raw coefficients, input rounding, direct packing and native stereo FP64 output. The effective coefficient error is the signed raw-coefficient error plus the signed packing contribution at each sample. RMS is taken after adding those terms. Exact-edge attribution includes all output phases near the crest as well as phase-varied points around the period. The shared-TPDF counts use the earlier NumPy quantizer with two identical streams per candidate/reference pair.

Independent controls check the exact rational band edge, pure-copy signed zeros, symmetry, impulse responses and all packed words. A time-origin control shifts analytical harmonics and residual bins by exactly half a period. The offset is fractional for odd source-period lengths. The 80-decimal root control retains the earlier implementation. Full-scale waveform errors, coefficient response dB and seconds of feature displacement have separate units.

A second build in an empty scratch directory regenerated all 22 nominal recipes and replayed their nominal and extended four-factor certificates. The 49 portable Pi-bundle members matched byte for byte, including source, coefficients, analytical fixture data and expected Mac output hashes.

## Change in host conditions

A separate Rust compilation affected confirm256/9808-r2. See build-event.md for the measurements and eligibility rule. The first-pass selection is provisional. The primary selection uses controlled.py, preserving earlier baseline misses and including all compiler-clear repeats. The original controller was stopped during the 65% tier. Only lab-owned benchmark control was changed.
