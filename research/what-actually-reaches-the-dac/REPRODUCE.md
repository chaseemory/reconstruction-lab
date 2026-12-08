# Reproduce the headroom follow-up

The [review report](README.md) gives the findings. The renderer imports the production Contour DSP, loudness curve and auto-preamp calculation from the repository. Its four nonflat test conditions are defined in `renderer/src/main.rs`. The baseline is a flat unity-gain stream. The measurement retains stereo native sample rates and uses one separately reset render per recording and profile.

From the repository root, set `MUSIC_FOLDER` to the local collection used by the original review and `PACKED_STREAM` to the directly rounded `packed-stream` executable from the [previous reproduction guide](../01-from-pre-echo-to-a-pi-filter/review-follow-up/README.md). Use a private temporary directory for the decoded PCM and analysis windows. Excerpts require roughly 28 GB including the complete source files. The numerical outputs use anonymous indices.

```sh
D=research/what-actually-reaches-the-dac
WORK=$(mktemp -d)
export CARGO_TARGET_DIR="$WORK/target"
RUSTFLAGS='-C target-cpu=native' cargo build --release --offline --locked --manifest-path "$D/renderer/Cargo.toml"
RUN="$CARGO_TARGET_DIR/release/headroom-survey"
python3 "$D/survey.py" excerpts "$MUSIC_FOLDER" "$WORK/audio" "$RUN" --packed "$PACKED_STREAM"
python3 "$D/survey.py" full "$MUSIC_FOLDER" "$WORK/audio" "$RUN"
python3 "$D/verify.py" "$RUN" "$PACKED_STREAM"
python3 "$D/survey.py" full2 "$MUSIC_FOLDER" "$WORK/audio" "$RUN"
python3 "$D/validate_music.py" "$WORK/audio/source" "$RUN" "$PACKED_STREAM"
python3 "$D/hybrid.py" "$WORK/audio/source" "$RUN" "$PACKED_STREAM"
python3 "$D/summarize.py"
python3 "$D/figure.py"
python3 "$D/limiter.py" "$WORK/audio"
python3 "$D/limiter_summary.py"
python3 "$D/limiter_transients.py"
```

`full.jsonl` contains the post-EQ peak and the 4× peak before any extra pad. Its four ordered `levels` entries correspond to 0, 1, 2 and 3 dB. Each entry counts affected stereo device frames, individual channel samples, contiguous runs of frames and the longest run. `source_over` uses the same four pads before interpolation. A frame is over if either magnitude exceeds unity by more than 10⁻¹² after the pad. `limiter` records a separate no-pad experiment on the same device frames. Here `input_energy` is Σ(L²+R²), `delta_cross` is Σ(L²+R²)(1−g), and `delta_energy` is Σ(L²+R²)(1−g)² for limiter gain g. The summary uses these to compute stereo RMS shift and residual after one constant RMS-matching gain per track. The original renderer's host rate and all thresholds are explicit in the sources.

`excerpts.jsonl` contains the five directly rendered ten-second windows per track, the resolved preamp and the actual decoded source frame count. `verification.json` compares the offline full-track measurement against the real packed streaming kernel over both sample rates, all profiles and all pads, including ragged calls, exact rails, nonzero track ends and FFT block boundaries. The independent NumPy limiter verifies gain-reduction duty, residual energy, ceiling and peak. Further excerpt-specific measurements and the transient probe are described in [the limiter method](LIMITER.md). Only numeric aggregates and experiment code belong in the research tree.

The companion `full2.jsonl` and `summary-2x.json` use the 8,193-tap 2× even subset of the primary 4× bank and a new limiter envelope on the 2× grid. `worst-tracks-verified.json` cross-checks the maximum complete recording for every 4× profile, plus a 48 kHz example, against the actual packed kernel. `hybrid-2db.json` rerenders each residual 2 dB crossing case through the streaming kernel and measures the additional linked limiting.
