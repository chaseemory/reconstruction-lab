# Reference for Attokin and Contour

**Implement all four modes at both depths, including 24-bit Deep.** Attokin is the intended shared DSP library for these algorithms. Contour’s default remains flat TPDF. Gentle is an optional source-protection mode. Deep and Rontist are experimental source-preservation and derivative-fidelity modes. All four need the same implementation quality, reproducibility and lifecycle verification. The listening protocol below tests a separate perceptual question. [Historical names and exact provenance](../../../../references/QUANTIZER-PROFILES.md)

Select by **(profile, input rate, output rate, significant bits)**. The supported inputs are 44,100 and 48,000 Hz, each with exactly 16× output and true signed 24- or 32-bit codes. Reject any other tuple. Use TPDF if the user requests the default. A left-justified 24-bit transport word is formed only after quantization to 24 significant bits.

| Mode | Coefficient selection | SOS count | Positive / negative reserve, output codes |
|---|---|---:|---:|
| TPDF | Identity, both rates and depths | 0 | 3 / 2 |
| Gentle | Lab XI `one_relaxed`, both rates and depths | 1 | 5 / 4 |
| Deep | Four separate absolute-target records, selected by rate and depth | 16 | 41 / 40 at 24 bits, 25 / 24 at 32 bits |
| Rontist | Lab XI `hump2`, two rate-specific records shared across depths | 9 | 21 / 20 |

The positive reserve is relative to +1 full scale and includes the asymmetric positive rail. For a common listening setup, use the largest common reserve at each depth plus headroom for actual source, interpolation and PEQ peaks. The reserve bounds assume unclipped innovations and correctly maintained states. All absolute numerical bounds and their floating-arithmetic allowances are recorded in the [rail certificates](rail-certificates.csv). [Selection table with complete words and digests](banks.json)

## Recurrence and test oracle

The NTF acts on the quantizer innovation. Its direct coefficient is one, its feedback path is strictly causal and signal transfer is unity. Each section row in the archive is monic. The nominal order is b₁, b₂, a₁, a₂. The *stored* row is δ₁, δ₂, a₁, a₂, where the two deltas are the rounded binary64 differences b₁−a₁ and b₂−a₂. Import the packed hex values directly. The hex and decimal arrays round-trip exactly. SHA-256 covers concatenated little-endian binary64 words in section order. A digest of an empty byte string identifies the identity bank.

The [scalar oracle](oracle.py) is standalone Python 3.13+ with explicit binary64 FMA. It requires only the adjacent coefficient archive and the standard library. It implements the following order of operations for each channel and frame.

1. Obtain two upper-32-bit SplitMix64 draws per channel. Their signed difference times 2⁻³² is the TPDF sample in output-LSB units. The left seed is the supplied unsigned 64-bit seed. The right seed is its XOR with 0xd1b54a32d192ed03. RNG advances on overloaded and nonfinite frames.
2. Multiply the incoming binary64 by the exact power of two 2⁽ᵇ⁻¹⁾. The base is nearest even. Subtract the base to obtain the fraction. Sum the first state of each section in order using ordinary binary64 additions. Form u = fraction + feedback. The offset is floor((u + dither) + 0.5). Return base + offset on an ordinary unclipped frame. Preserve the parentheses, binary64 rounding and rounding mode.
3. Take w = offset − u. In each section preserve its old first state s. Evaluate the new first state as fma(δ₁, w, fma(−a₁, s, old_second)). Evaluate the new second state as fma(δ₂, w, round(−a₂ × s)). Then add s to w before the next section. TPDF uses the same rounding and dither path with zero sections.
4. Saturate finite overload to the relevant signed rail. Nonfinite input produces zero. Clear both section states for the affected channel on either event. The opposite channel retains its state. At an ordinary block or gapless boundary retain all states and both RNG streams.

The [vectors](vectors.json) contain signed integer outputs, little-endian int32 sequence hashes and exact binary64 stereo input words, including signed zero, NaN and infinities. All 16 configurations matched the independently written scalar oracle. The zero-state reference accepts an absolute RNG frame index for transport tests.

```python
from oracle import Quantizer
q = Quantizer("Gentle", 48000, 768000, 24, seed=97)
left, right = q.sample(0.25, 0), q.sample(-0.25, 1)
```

## Transport and blinded comparisons

- **Gapless playback.** Retain unchanged format, profile, section states and RNG histories. Arbitrary block partitioning reproduced every code on the native fixture.
- **Profile or format change.** Switch at a documented stereo frame. Initialize zero feedback for the new realization and carry the two RNG positions forward. A seek may start a new reproducible epoch with a documented seed. Copying section states between profiles has no mathematical basis in this architecture.
- **Explicit digital mute.** Emit zero integer codes, advance both RNG streams for elapsed output frames and clear feedback before resuming. Signal silence under normal playback continues to receive TPDF. Decide whether paused transport advances the frame counter and apply that convention consistently.
- **Listening trials.** Render whole, randomized intervals in advance using identical source history, Standard interpolation, unity or matched PEQ, output rate, depth, shared gain and common headroom. Prewarm each destination with the real preceding samples. Use identical between-interval mutes and transport timing. Omit the splice from scored audio, balance seeds and presentation order, and hide UI, filenames and timing indicators. Include same-profile/different-seed trials. Log clips/faults and reject a nominally matched trial if either counter changes.

A cold switch can have a short source-projected error transient. Prewarming reproduces the continuously warm destination words once selected. The change of noise distribution across the splice remains visible to a noncausal projection. Use the [event-aligned trials](../switch-recovery.csv) to interpret those two effects. A CPU timing measurement or small PCM difference does not establish audibility.

Formal verification should cover exact FMA and rounding semantics, both rails, independent RNG advancement on every branch, sample-rate/depth rejection, transport state transitions, and cross-target output hashes. Device-level scheduling, transport packing and physical playback remain integration qualifications.
