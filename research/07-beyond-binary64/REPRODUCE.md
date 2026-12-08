# Reproducing Beyond Binary64

The study ran locally on an Apple M1. The Pi hold applied throughout. A native run needs an arm64 Mac, Apple clang and Accelerate, MPFR and GMP, NumPy, SciPy, Matplotlib and mpmath. The optional Zen 5 assembly probe uses Homebrew LLVM. The study imports the established analytical signals, exact dyadic convolution and feature estimator from Lab VI. Read the [Lab VI reproduction guide](../06-why-accurate-samples-can-shift-a-transient/REPRODUCE.md) for the dependencies. Perform a full rerun in a disposable checkout because the scripts replace measurement tables.

## Prepare the reference and native libraries

From this directory, set fresh scratch directories and use the same paths across all commands. No Pi credentials or playback service are needed.

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
export VII_TMP="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 ../06-why-accurate-samples-can-shift-a-transient/build_vi.py
python3 response.py
python3 native7.py
```

## Generate the numerical results

```sh
python3 representation.py precision
python3 representation.py corpus
python3 edge_precision.py
python3 filter_search.py
python3 extensions.py
python3 limits.py
python3 check7.py
python3 experiments.py
python3 mixed.py
python3 finalists.py full
python3 finalists.py edge
python3 finalists.py response
python3 deep.py
python3 subordinate.py
python3 audit_banks.py
python3 roots.py
python3 runtime_audit.py
python3 soft.py
python3 diagnostics.py
python3 stress.py
python3 imaging.py
python3 dsp.py
python3 portability.py
python3 arch.py
python3 dither.py
```

The regular corpus reuses every analytical signal family, all six ordinary bandwidths, four independent held-outs and Standard’s exact pass edge. Representation-only output is invariant to an integer **output** shift, so the driver evaluates each distinct residue of the archived offsets and records its multiplicity. FIR convolution has the coarser input lattice and uses the original offsets individually. The one-bit sweep covers 48–129 bits and a separate exact-edge calculation verifies the first passing widths against the full 141-case historical cohort. The candidate screen, four-probe crossover and 14-case deep diagnostics have separate identifiers. The script freezes the selected recipes in the finalist list.

Per-case native residuals and initial results are cached in scratch. Start with a fresh scratch directory after changing a kernel, generator or numerical definition. Restore the published raw data from the repository to analyze the original runs. [Representation cases](corpus-cases.csv.gz) · [Per-bit measurements](precision-cases.csv.gz) · [Convolution and stages](fir-cases.csv.gz)

## Benchmark on M1 and generate tables

```sh
python3 hardware7.py warm
python3 hardware7.py paced
python3 tile_screen.py
python3 qualify.py
python3 buffered.py
python3 reservoir.py
python3 tables.py
python3 consolidate.py
python3 diagnostic_frontier.py
python3 figures.py
python3 audit7.py
```

The main packed-digit benchmark explicitly calls the single-thread Accelerate API. The first hardware screen uses prepared ingress digits. The final comparison includes moving the history and expanding new signed input codes. The final cost table compares warm process CPU seconds with represented audio seconds. The paced experiments save pairs of binary64 seconds for every block. For the scheduled-release trials the columns give work duration and elapsed time since the scheduled release. For the reservoir they give work duration and signed completion time relative to modeled consumption. Positive values in the reservoir’s second column are late. The simulated consumer has a 48 kHz clock. These runs do not use a DAC.

The figures and the consistency audit can run on the checked-in tables. The exhaustive scratch results are needed to regenerate aggregate CSVs. Compiler scheduling counts, raw times, format conventions and uncertainty are documented separately. [Hardware evidence](hardware/) · [Arithmetic and architecture](ARCHITECTURE.md) · [Measurement details](METHODS.md)
