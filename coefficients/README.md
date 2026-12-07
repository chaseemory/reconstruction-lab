# Coefficient catalog

The masters are little-endian IEEE 754 binary64 words in causal tap order. An input copy lands on the exact unit center, with exact zeros at all other integer input offsets. In the original canonical family each dense prototype spans 4,096 input sample intervals and delays the signal by 2,048 input samples, or 42.667 ms at 48 kHz. The same words apply within either the 44.1 or 48 kHz family at a given integer factor. [Derivation and measured limits](../research/oversampling/CANONICAL_KERNEL_REUSE.md)

| Intended use | Source | Offline construction |
|---|---|---|
| One dense master for new deployments | [Kaiser β=36.03125 master](../research/oversampling/canonical_reuse/banks/L16-B36.03125-derived.f64) | Select dense taps, then compute mirrored sum/difference weights in FP64. |
| Preserve existing Contour deployment bytes | [Kaiser β=36 master](../research/oversampling/canonical_reuse/banks/L16-B36-derived.f64) and [directly rounded packed companion](../research/oversampling/canonical_reuse/banks/L16-B36-direct.packed) | Select dense taps from the first file and packed phase columns from the second. |
| Reproduce the window and length sweeps | [Initial design banks](../research/oversampling/phase1_filter_design/coefficients/) and [review-response banks](../research/oversampling/rebuttal/coefficients/) | Use the exact length, window and packing specified by the experiment. |

| Factor | Master stride | Prototype taps | Packed bytes |
|---:|---:|---:|---:|
| 2× | 8 | 8,193 | 16,384 |
| 4× | 4 | 16,385 | 49,152 |
| 8× | 2 | 32,769 | 114,688 |
| 16× | 1 | 65,537 | 245,760 |

The independent bespoke designs, rounded and direct-packed controls, and all four derived sets live beside the canonical study. Different input-time support requires a separately designed window. See the short 4× fallback and longer 2× case before selecting a profile for a new workload. [All canonical study banks](../research/oversampling/canonical_reuse/banks/) · [SHA-256 manifest](../research/oversampling/canonical_reuse/sha256.txt) · [Support comparison](../research/oversampling/canonical_reuse/support.csv)

The [single-core Pi 4 collection](../research/oversampling/pi4_bandwidth/README.md) adds four shorter operating points for stereo 48 → 768 kHz. Its [ready-to-use dense and direct-packed subsets](../research/oversampling/pi4_bandwidth/banks/) and [recipe table](../research/oversampling/pi4_bandwidth/recipes.csv) specify each profile’s support, bandwidth, delay and coefficient storage.

## Derive a set

Run from the repository root. Both commands write a dense and a packed file per factor into a new temporary directory.

```sh
study=research/oversampling/canonical_reuse
out=$(mktemp -d)
python3 "$study/derive.py" "$study/banks/L16-B36.03125-derived.f64" "$out/dense"
python3 "$study/derive.py" "$study/banks/L16-B36-derived.f64" "$out/compatible" \
  --packed-master "$study/banks/L16-B36-direct.packed"
```

The [offline check](../tools/check_banks.py) runs both constructions and compares their output bytes with the archived dense, bespoke and packed references.
