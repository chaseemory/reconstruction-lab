# Reproducing the research

## A first check on any machine

From the root of this checkout, run the following with Python 3. It uses the standard library and writes its derived files into a temporary directory.

```sh
python3 tools/check_banks.py
```

This verifies the SHA-256 manifest of 68 canonical study banks and the recorded digests of research sources. It then derives all four factors for the dense-only and compatibility configurations, compares the dense results with independently generated bespoke banks, and checks the packed β=36 4× result against the deployment SHA-256 recorded in the study. To save a set of your own, use the [coefficient catalog](coefficients/README.md).

The [chapter index](research/README.md) links the reproduction guide for each study. The final-stage quantizer has a standalone numerical replay and a separate private-music and worker pipeline replay. [Quantizer reproduction guide](research/09-the-quantizer-strikes-back/REPRODUCE.md) · [Native Pi and USB replay](research/09-the-quantizer-strikes-back/pi4/README.md)

## Repeating measurements

Use a fresh checkout or a separate Git worktree for a rerun. Several of the historical scripts intentionally write CSV, JSON, or figures alongside their source. Each study guide gives its working directory, command order, fixtures, and environment. The original guide’s Contour revision identifies the base used during the research. The review kernel, analytical references and coefficient derivation live here. Some historical drivers also tested Contour itself. The requirements below identify those dependencies.

| Experiment | Requirements and entry point |
|---|---|
| FIR design, MPFR response bounds, broadband echo | A C compiler, MPFR and scientific Python. Start in the Mac filter generation section of the [original reproduction guide](research/01-from-pre-echo-to-a-pi-filter/REPRODUCE.md). |
| Rust polyphase kernels and 24-bit conversion | The independent review kernel uses Rust with 2024 edition support. The Phase 2 application workload and device quantizer need a separate Contour checkout. The original guide gives the fixture generator, public trumpet input and locked Cargo build. [Kernel reproduction](research/01-from-pre-echo-to-a-pi-filter/REPRODUCE.md#kernels-music-and-correctness) |
| Pi throughput, queue traces and rebuttal | The original application workload needs Contour and a physical Cortex-A72 Pi for comparable timings. Existing traces, queue reconstruction scripts, workload definitions and cohort patches are in the repo. [Native runs](research/01-from-pre-echo-to-a-pi-filter/REPRODUCE.md#physical-a72) · [Rebuttal methods](research/01-from-pre-echo-to-a-pi-filter/review-follow-up/README.md) |
| M1 throughput and acceleration | Apple Silicon, Accelerate and Xcode command-line tools. The optional comparison against the deployed kernel needs Contour. The guides distinguish timed runs, profiling runs and arithmetic probes. [M1 playback](research/01-from-pre-echo-to-a-pi-filter/apple-silicon/README.md) · [AMX experiments](research/01-from-pre-echo-to-a-pi-filter/apple-silicon/amx/README.md) |
| Analytical transient reconstruction | Apple Silicon for the recorded native kernels. The FP64 native measurement library and MPFR reference build here. The original all-in-one driver also builds a wrapper around Contour’s 24-bit quantizer. [Stimuli, timing estimator and rerun commands](research/02-what-a-million-taps-bought/REPRODUCE.md) |
| Canonical and bespoke kernel comparison | The published tables and banks are included. The full historical study also used the Contour low-factor kernel and device quantizer. [Canonical rerun guide](research/03-one-prototype-for-2x-4x-8x-and-16x/REPRODUCE.md) |
| Whole-recording headroom | The anonymized numerical outputs and limiter probes are included. Rerendering requires the Contour DSP and the original 91 recordings. [Corpus and renderer instructions](research/what-actually-reaches-the-dac/REPRODUCE.md) |

## Independent native builds on Apple Silicon

From the repository root, build the review kernel and the FP64 transient measurement library into temporary storage. The latter uses Accelerate and MPFR. The commands below use Homebrew’s MPFR and GMP headers.

```sh
out=$(mktemp -d)
cargo build --release --locked --target-dir "$out/rust" --manifest-path research/01-from-pre-echo-to-a-pi-filter/independent-review/kernels/Cargo.toml
mpfr_prefix=$(brew --prefix mpfr)
gmp_prefix=$(brew --prefix gmp)
clang++ -O3 -std=c++20 -mcpu=apple-m1 -dynamiclib -I"$mpfr_prefix/include" -I"$gmp_prefix/include" -L"$mpfr_prefix/lib" \
  research/02-what-a-million-taps-bought/native.cpp -framework Accelerate -lmpfr -o "$out/native.so"
```

For a historical application comparison, use a separate scratch checkout of Contour with the current `research/` directory alongside Contour’s `crates/` directory. The headroom renderer originally linked `renderer/src/loudness.rs` and `renderer/src/loudness` to their namesakes under `crates/contourd/src/`. Recreate those links only in that scratch checkout if running the corpus renderer. The initial workload used Contour revision `4fbdee3`. The later low-factor comparison records the exact NEON source digest in its [provenance record](research/03-one-prototype-for-2x-4x-8x-and-16x/provenance.json).
