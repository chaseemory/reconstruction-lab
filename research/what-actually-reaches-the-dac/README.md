# Clipping and headroom for Contour’s 2× and 4× output

The closing chapter covers two effects at the device output. For changes in the delivered integer codes, see the [shared-dither arithmetic comparisons](../07-beyond-binary64/dither-summary.csv) and [conventional filters on music](../08-ordinary-decibels/README.md#what-reaches-the-delivered-pcm). The whole-track study below measures intersample overshoot and available headroom. [Reproduce the recordings survey](REPRODUCE.md) · [Limiter experiment](LIMITER.md)

December 6, 2026 · Physical Pi profiles, offline Apple M1 rendering · Contour revision `4fbdee3`

**For the implementation, keep Contour’s existing profile headroom and meter the post-FIR output. Offer 2 dB of extra pad as a practical fixed option. Reserve a limiter for an explicit peak-protection mode.** On all 91 complete recordings, both saved Pi profiles stayed below full scale without extra attenuation. In flat 4× playback, 2 dB reduced 2,463,716 over-range device frames to **13 frames across seven tracks**. A 3 dB pad left **one frame on one channel**, 0.0047 dB above full scale. A 3.1 dB fixed pad covered this collection. New recordings can have higher peaks.

A linked limiter with no extra pad also held every measured device frame within range. It preserved much more playback level than a clean fixed pad, at the cost of dynamically changing the waveform. On flat material it reduced gain by more than 0.1 dB for 2.45% of the playing time. **A 2 dB fixed pad followed by the limiter** caught the 13 remaining flat-EQ over-range frames and applied more than 0.1 dB of additional reduction for **0.127 seconds across the entire 5.4 hours**.

## Whole-track peaks at 4×

The test used the same 91 stereo files as the original survey, this time from the first frame through the full FIR tail. They contain 5 h 24 min of source audio from 12 album/album-artist tag groups. There were 90 ALAC files and one MP3, 89 at 44.1 kHz and two at 48 kHz. Each profile produced 3,436,413,392 stereo device frames at 176.4 or 192 kHz. The unit below is the **maximum absolute sample in either channel of one complete track**, measured after the FIR and before integer conversion. Each percentile weights every recording equally.

| Profile and setting | Existing resolved preamp | Median peak | P95 peak | P99 peak | Highest peak |
|---|---:|---:|---:|---:|---:|
| Flat, unity gain | 0.0 dB | +1.104 dBFS | +2.127 | +2.719 | **+3.005** |
| Mild cut, −2 dB bell at 250 Hz, Q 1 | −1.0 dB | +0.077 | +1.245 | +1.800 | **+2.101** |
| Saved Listening profile, +6 dB bell at 60 Hz, Q 8 | −7.0 dB | −4.912 | −4.225 | −4.132 | −3.895 |
| Saved headphone EQ, loudness off | −3.6 dB | −1.013 | −0.383 | −0.333 | −0.251 |
| Saved headphone EQ, active −23 dB loudness setting | −7.4 dB | −1.320 | −0.577 | −0.477 | −0.432 |

All peak columns are in dBFS before the extra pad. Subtract exactly 1, 2 or 3 dB from each column for the corresponding post-pad distribution. For example, flat median/P95/maximum peaks after a 2 dB pad were −0.896/+0.127/+1.005 dBFS. The worst flat recording was lossless. Its source peak was 0.99884, and its reconstructed peak was 1.41330. Only one decoded flat source crossed unity, while 80 crossed it after 4× reconstruction. [Per-track results](full.jsonl) · [Aggregated distributions](summary.json)

![Fraction of complete tracks whose reconstructed peak exceeds each threshold, with vertical lines at the four tested pad values.](peak-distribution.png)

## Clipping at 0, 1, 2 and 3 dB

Each cell gives **tracks affected out of 91 / over-range stereo device frames**. A frame counts once when either channel exceeds the ideal ±1 ceiling after the pad, before saturation. Exact rail values are excluded. The 10⁻¹² comparison tolerance avoids classifying FFT roundoff as an over.

| Profile | 0 dB extra | 1 dB extra | 2 dB extra | 3 dB extra |
|---|---:|---:|---:|---:|
| Flat | 80 / 2,463,716 | 51 / 891 | 7 / 13 | 1 / 1 |
| Mild cut | 51 / 549 | 9 / 32 | 1 / 1 | 0 / 0 |
| Listening profile | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Headphone EQ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Headphone EQ + loudness | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

Incidence and severity tell different stories. With flat EQ, **51 tracks** still crossed the 1 dB pad, but across the entire collection those crossings occupied only **5.05 ms**, down from 13.97 s at zero pad. At 2 dB the 13 frames formed ten runs and the longest lasted 0.017 ms. At 3 dB the sole remaining frame lasted 0.0057 ms and exceeded the rail by 0.000543 in normalized amplitude. With the mild cut at zero extra pad, 47 of the 51 affected tracks had stayed in range at the source-rate EQ output. The anonymous per-track results include run counts, longest runs, individual channel-sample counts and source-side overs for all four pads. [Counts and durations](summary.json)

The original ten-second windows understated the upper tail. They gave a flat maximum of +1.803 dBFS and zero over-range frames at 2 dB. Rerendering those same windows reproduced all 91 original flat clip counts. The full-track scan found the additional peaks documented above. [Directly rendered excerpt results](excerpts.jsonl) · [Original survey](../01-from-pre-echo-to-a-pi-filter/review-follow-up/program-peaks.csv)

## Does 2× need less headroom?

The implementation plan’s 8,193-tap 2× bank is the even subset of the primary 4× bank. I measured 44.1→88.2 and 48→96 kHz over all 91 complete files and all five profiles. Each profile produced 1,718,206,696 stereo device frames. The highest peak in each profile landed on an even phase, so **the worst-case pad required for this collection was the same at 2× and 4×**. Other peaks fell between the 2× samples. The number of crossings changed accordingly.

| 2× profile | Median / P95 / maximum peak, dBFS | 0 dB tracks / frames | 1 dB tracks / frames | 2 dB tracks / frames | 3 dB tracks / frames |
|---|---:|---:|---:|---:|---:|
| Flat | +1.104 / +2.127 / +3.005 | 79 / 933,788 | 51 / 571 | 7 / 10 | 1 / 1 |
| Mild cut | +0.062 / +1.245 / +2.101 | 51 / 318 | 9 / 23 | 1 / 1 | 0 / 0 |
| Listening profile | −4.912 / −4.225 / −3.895 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Headphone EQ | −1.029 / −0.387 / −0.251 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Headphone EQ + loudness | −1.320 / −0.589 / −0.432 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

With the unpadded limiter operating on the 2× grid, flat playback spent 2.389% of its time above 0.1 dB reduction, versus 2.445% at 4×. Both stayed within their own device-sample ceilings. These runs cover the actual native rates in the music collection. [2× per-track results](full2.jsonl) · [2× distributions and limiter results](summary-2x.json)

## What a limiter buys at 4×

The research limiter applies the same gain to both channels after 4× reconstruction. It uses approximately 1 ms peak blocks, a dB-linear gain ramp and a release of 20 dB/s. A streaming version would need up to two blocks of lookahead, approximately 2 ms. The ceiling was 0 dBFS, with no makeup gain and no additional pad for this comparison.

| Full-track limiter result | Flat | Mild cut | Each saved-profile condition |
|---|---:|---:|---:|
| Over-range device frames | 0 | 0 | 0 |
| Maximum gain reduction | 3.005 dB | 2.101 dB | 0 dB |
| Tracks with more than 0.1 dB reduction | 78 / 91 | 44 / 91 | 0 / 91 |
| Playing time with more than 0.1 dB reduction | 2.445% | 0.0187% | 0% |
| Median change in whole-track stereo RMS | −0.0060 dB | <0.00001 dB loss | 0 dB |
| Largest loss in whole-track stereo RMS | 0.1931 dB | 0.0024 dB | 0 dB |
| Pooled waveform residual after per-track RMS matching | −42.04 dBr | −59.11 dBr | Zero |

A 3.1 dB clean fixed pad reduces every track’s RMS by 3.1 dB and preserves its waveform exactly after compensating for that constant gain. The limiter instead kept the median flat track within 0.006 dB of its original RMS. Its gain envelope affected neighboring samples. In the independently analyzed flat excerpts, it reduced **4.38%** of already in-range, relatively loud frames (peak at least 0.5) by more than 0.1 dB. In a stereo transient test a +3 dBFS left-channel burst reduced a clean right-channel burst by **2.43 dB** after a 25 ms gap and by **0.93 dB** after 100 ms. [Full-track limiter results](summary.json) · [Excerpt comparison](limiter-summary.csv) · [Transient measurements](limiter-transients.csv)

The ten-second excerpts also permit a direct waveform-error comparison against hard saturation. On flat material, after matching each excerpt’s stereo RMS to the unmodified FP64 reference, the pooled residual was −63.23 dBr for unpadded saturation, −84.72 dBr for a 1 dB pad plus saturation and −42.73 dBr for the unpadded limiter. The 2 dB pad was entirely clean on those excerpts. The limiter’s higher residual reflects a longer gain change around peaks. These measurements establish the peak and level tradeoff. They do not establish which distortion listeners prefer.

**For an optional strict-ceiling mode, the 2 dB pad plus limiter kept gain movement rare.** I rerendered every complete track/profile pair where the 2 dB pad alone left an over. On flat playback, five tracks needed more than 0.1 dB of dynamic reduction, for 0.00065% of the total time. The deepest additional reduction was 1.005 dB. With the mild cut, one track needed 0.101 dB, with 1.04 ms above the 0.1 dB threshold. The other profile conditions needed no limiting. All five conditions held the tested ceiling. The cost is a constant 2 dB level reduction plus the limiter’s lookahead. A listener prioritizing original level can use the limiter alone, with correspondingly more gain movement. [Per-track hybrid results](hybrid-2db.json)

## Test conditions and implementation scope

- The two saved profiles were read through the Pi’s existing read-only Contour API. The headphone profile was `7hz_Zero3_Soup_v2`. Its seven linked bells and requested −3 dB manual preamp were reproduced, with the production preamp ceiling applied at each source rate. The −23 dB setting selects Contour’s frequency-dependent loudness curve. Tone tilt and trim were zero. The saved Listening profile was tested with loudness off. The mild cut is a constructed near-unity case. [Profile harness](renderer/src/main.rs) · [Production headroom calculation](https://github.com/chaseemory/contour/blob/4fbdee3f47909a27c6fa2483ff5b2731603118e6/crates/contourd/src/headroom.rs)
- Files were decoded without peak normalization. Each track started with zero history, stationary source-rate EQ and the existing resolved preamp. The full-track survey used binary64 overlap-save convolution with the 16,385-tap β=36 canonical bank and the exact delayed copy phase. The device-rate policy comparison used that output with an extra linear pad. The original excerpts used the directly rounded production-candidate bank and the actual four-phase streaming kernel. I rerendered the peak recording from each profile using the directly rounded 4× kernel. Every clipping count matched at all four pads, and the largest discrepancy in peak amplitude was 2.23×10⁻¹⁶. Synthetic tests also covered both sample rates, chunk boundaries, ragged calls, limiter gain and natural FIR drains. [Worst-recording cross-checks](worst-tracks-verified.json) · [Numerical verification](verification.json) · [Reproduction and data index](REPRODUCE.md)
- These are device-rate floating-point sample peaks. Integer rail mapping, dither, downstream DAC reconstruction, dynamic EQ edits, cross-track transitions and listener audibility were outside this experiment. The saved-profile results describe these settings and recordings. They cannot guarantee clip-free output for other EQ or music.

