# Benchmark source revisions

Each patch maps the final inspected research source to the earlier main and kernel source used for a cohort. In a disposable copy of phase2_convolution, apply the named patch with `patch -p1 < …/screen.patch`, then build the named binary with the recorded flags. The current source builds the final recovery and short-block verification cohort.

| Patch | Native data |
|---|---|
| screen | screen, secondary |
| wings | wings, paced, instructions, pmu, kernels.asm |
| queue | queue, envelope |
| sliding | sliding, final, clock-validation, final-isolated |
| soak | soak, limits, limits-confirm, slide-kernels.asm |

The later standalone accuracy, history and isolated drivers can coexist in a checkout. During the earliest rounds the named benchmark binary was interp-lab. At all stages the isolated research manifest points to Contour DSP and the integer quantizer at the base revision. The recovered octet vectors for the final full-tile and arbitrary-block kernels are compared by digest.
