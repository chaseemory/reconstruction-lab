# Reconstruction Lab VII — Beyond Binary64

**A 66-bit input, 88-bit coefficients and an 88-bit output were sufficient to take all three historical timing features below −330 dB on the M1.** At stereo 48 → 768 kHz, the 23,841-tap prototype preserved 98.09% of input Nyquist. Worst crest displacement fell from 1.95 attoseconds with Standard outside-in FP64 to 14.4 yoctoseconds. Worst maximum-slope displacement fell from 180 attoseconds to 108 yoctoseconds. The mixed-width design cost 6.59× as much warmed CPU time and met every single-block deadline in a 20-second trial. It is the operating point I would use for further high-precision playback experiments. [Consolidated measurements](architecture-comparison.csv) · [Reproduce the study](REPRODUCE.md)

## What changed the result

Three 22-bit digits describe each signed input and four describe each coefficient. Twelve digit-pair dots per output phase suffice. Accelerate computes those dots in binary64 on integer-valued operands. A bound checked for each coefficient column guarantees that every product and partial sum is exact. Integer recombination retains the full result until rounding the output once. For the selected 16× bank the largest phase absolute coefficient sum was 4.289, and 156 signed accumulator bits suffice even for full-range input. The same coefficient recipe supplies 2×, 4× and 8× by aligned selection. [Exactness proof and processor analysis](ARCHITECTURE.md) · [Bounds by bank and width](integer-bounds.csv) · [Independent convolution checks](native-verification.csv)

Changing arithmetic alone reached a plateau. On the original 19,777-tap Standard prototype, Q80, scalar double-double and SIMD double-double all gave approximately −339 dB crest and −301 dB maximum-slope timing. The underlying finite filter had become visible. Retuning Kaiser β and adding 4,064 taps at the **same bandwidth** took the effective mixed-width family below −405.2 dB passband error and stopband leakage at all four factors. Its worst projected broadband pre/post-echo was −435.8 dB. A less expensive 21,377-tap, 66 × 76-bit design passed the preliminary timing screen but reached only −318.5 dB for maximum-slope timing on the expanded cohort. [Effective response certificates](effective-certificates.csv) · [Broadband echo](broadband.csv) · [Feature extrema and cases](feature-summary.csv)

### Matched 141-case results

Each column gives the worst valid result for that metric. The corpus covers the historical common-passband transients, fractional positions and the exact certified edge. Timing dB use the 48 kHz input interval as reference. Waveform RMS uses full scale. The cost column gives warm M1 process CPU time relative to outside-in.

| Input × coefficients → output | 16× taps | Waveform RMS, FS | Crest, dB | Zero crossing, dB | Maximum slope, dB | M1 cost |
|---|---:|---:|---:|---:|---:|---:|
| FP64 outside-in | 19,777 | 4.22e−17 | −260.6 | −305.7 | −221.3 | 1.00× |
| FP64 four-row compensation | 19,777 | 3.55e−17 | −265.4 | −307.2 | −225.3 | 1.10× |
| Fully compensated FP64 | 19,777 | 2.27e−17 | −263.4 | −307.2 | −224.9 | 11.21× |
| Q64 × Q64 → Q64 | 19,777 | 3.46e−18 | −305.1 | −334.6 | −263.2 | 5.01× |
| SIMD double-double | 19,777 | 3.34e−18 | −339.1 | −348.6 | −301.4 | 25.50× |
| Q64 × Q88 → Q88 | 23,841 | 3.57e−20 | −352.0 | −351.8 | −331.4 | 6.62× |
| **Q66 × Q88 → Q88** | **23,841** | **8.91e−21** | **−363.2** | **−366.5** | **−345.7** | **6.59×** |
| Q80 × Q80 → Q80 | 26,913 | 1.11e−23 | −403.4 | −431.5 | −364.5 | 9.32× |
| Q96 × Q96 → Q96 | 36,097 | 1.63e−28 | −496.6 | −520.7 | −453.7 | 18.48× |

Q66 × Q88 delivered 60.33 timing bits at the worst crest, 60.88 at the worst crossing and 57.43 at the worst slope maximum. Its worst first-, second- and third-derivative RMS errors relative to the corresponding analytical derivative were 3.41e−19, 3.29e−18 and 2.80e−17. Differentiation amplifies high-frequency residuals, and local curvature determines how far a crest moves. A deliberately shallow held-out crest still shifted by 3.51e−20 seconds, or −295.5 dB. A universal timing-bit guarantee would conceal that dependence. [Waveform, derivative and timing frontier](pareto.csv) · [Held-out and attribution data](fir-cases.csv.gz) · [Estimator validation and units](METHODS.md)

![Measured timing and derivative error against warm M1 cost](cost-frontier.png)

## Which bits matter?

Directly rounding the analytical waveform isolates the output word. For −330 dB the first passing signed fixed widths were **55 bits for waveform RMS, 65 for crest, 61 for crossing and 72 for maximum slope**. Floating-point significands required 52, 64, 54 and 70 bits respectively. For maximum-slope targets of −360, −400, −500 and −600 dB the fixed widths rose to 76, 82, 100 and 117 bits. The one-bit sweep was checked against the exact-edge cases. A 64-bit fixed *input* can still meet the historical −330 dB timing target when the coefficients and output are wider, as the matched table shows. [One-bit curves](precision.png) · [Thresholds for all four metrics](precision-thresholds.csv)

At fixed 98.09% bandwidth, the shortest certified Kaiser prototypes found for mathematical targets of −330, −360, −400, −450, −500 and −600 dB had 19,553, 21,377, 23,841, 26,913, 29,985 and 36,097 taps. These are search results within the tested window family. On four matched probes, making finite-filter RMS at least 6 dB smaller than total numerical RMS first required the −360 class for Q64, −500 for Q80 and −600 for Q96. On a separate 14-case diagnostic, Q128 with a 48,417-tap filter reached −745.0 dBFS waveform RMS, −690.5 dB crest and −653.4 dB maximum-slope timing. Independent multiprecision roots and a higher-precision coefficient replay support the scale of these results. They describe mathematical waveform displacement. [Certified length search](filter-frontier.csv) · [Other bandwidths](extended-frontier.csv) · [Finite-error crossover](crossover.png) · [Deep diagnostic cohort](deep-summary.csv) · [Independent roots](root-validation.csv)

## How much fits on the M1?

The selected mixed-width kernel used 33.7% of one core-equivalent warmed and 51.1% in the 512-frame paced trial, including history movement and input conversion. Across 1,875 scheduled releases its P99, P99.9 and maximum completion times were 7.325, 7.422 and 7.479 ms against a 10.667 ms deadline. The panel occupied 715,200 bytes, history 96,096 bytes and matrix workspace 3,763,200 bytes at this block size. The test measures a single-threaded producer and a modeled audio clock. [Warm CPU and counters](final-cost.csv) · [Scheduled block measurements](buffered-stream.csv)

For music playback with render-ahead, a second trial started with 32 blocks queued and refilled at 16. The 66 × 88-bit design completed all 2,048 blocks with at least 151 ms in reserve. **Q80 was the highest-accuracy retuned design that sustained this buffered trial**, with 110 ms minimum reserve and 53.7% CPU. It missed 245 individual deadlines under the one-block schedule. Q96 used 103.2% CPU with render-ahead and delivered 1,514 blocks late. The reservoir experiments lasted about 22 seconds of modeled audio each. Physical DAC and long-duration application qualification remain open. The Pi hold stayed in effect. The Cortex-A72 and Zen 5 results describe instruction semantics and costs, with physical Pi occupancy available for the earlier FP64 baseline. [Reservoir measurements](reservoir.csv) · [Raw block traces](hardware/) · [Architecture-specific analysis](ARCHITECTURE.md)

The separate 14-case comparison includes the original FP64 paths, rounded-output controls, exact finite FIR, both double-double kernels, software binary128 and deep Q128 on exactly the same input signals. The software binary128 kernel took about 36–40 CPU-seconds per second of stereo audio in its 96-frame diagnostic. Binary128 RN(dot) gives a separate upper-precision control with a single rounded dot. [Matched diagnostic comparison](diagnostic-comparison.csv) · [Software binary128 runtime](binary128-native.csv) · [Floating-point error by operation](floating-stages.csv)

## What reaches delivered PCM?

Exact reconstruction of already quantized input still contains the source’s quantization error relative to the original signal. An integer PCM input can be transported losslessly into a wider word and needs fewer digit products. A binary64 PEQ before interpolation has already rounded its state and output. A binary64 PEQ after interpolation rounds the high-precision result again. A fixed-point grid also trades away floating point’s low-level relative accuracy. For the 5 kHz probe, reducing amplitude by 24 octaves changed Q64’s relative error from roughly −385 to −240 dB while binary64 stayed near −327 dB. [Source attribution](crossover.csv) · [PEQ ordering](peq-order.csv) · [Amplitude sweep](amplitude.csv) · [Block scaling control](block-scaling.csv)

In **209,190,912 paired outputs per format**, Q66 × Q88 and the analytical reference changed exactly the same eight 32-bit codes relative to outside-in FP64. Four increased by one and four decreased by one. Zero 24-bit codes changed. The exact discrete-dither expectation was 8.65 changes at 32 bits. Previous four-row compensation changed six codes in this cohort. With 24-bit source quantization imposed on both paths, five 32-bit codes differed for the high-precision source-matched comparison. These finite counts quantify how rarely the internal improvement crossed an output threshold on these signals and seeds. [Counts and uncertainty](dither-summary.csv) · [Changed samples](dither-locations.csv)

For scientific work, use the mixed-width design when the historical −330 dB timing class is the goal, and Q80 with render-ahead when deeper accuracy is worth the cost. For present Contour playback, the evidence supports retaining the existing FP64 implementation. Further precision is valuable when the input, filter, intermediate arithmetic and destination can all carry it. [Full comparison and storage](architecture-comparison.csv) · [Operating points by budget](cost-classes.csv) · [Experiment decisions](NOTES.md)
