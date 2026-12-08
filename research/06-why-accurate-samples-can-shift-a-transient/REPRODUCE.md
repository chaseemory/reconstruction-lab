# Reproducing the M1 investigation

Use a disposable checkout on an Apple Silicon Mac. The scripts write result files next to the source. The original measurements used Apple M1, macOS 27.2.1, Apple clang 21.0.0 and Python 3.15.2. Install NumPy, SciPy, mpmath, Matplotlib, FFmpeg and Homebrew MPFR/GMP. The previous guide identifies the public trumpet probe and its download command. [Fixture and earlier setup](../01-from-pre-echo-to-a-pi-filter/REPRODUCE.md#kernels-music-and-correctness)

Run these commands from this directory. Keep the same two scratch directories for each step. The corpus driver resumes completed jobs. Use fresh scratch directories after making algorithm or reference changes.

```sh
export MINCOST_TMP="$(mktemp -d)"
export VI_TMP="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1
export VI_JOBS=3
python3 ../04-shortest-fp64-limited-filter/build.py
python3 ../04-shortest-fp64-limited-filter/kernel.py
python3 build_vi.py
python3 baseline.py /tmp/contour-os-trumpet.ogg
python3 verify_vi.py
python3 trials.py screen
python3 orders.py
python3 trials.py corpus
python3 trials.py hold
python3 trials.py edge
python3 aggregate.py
python3 analytic_vi.py
python3 domain_checks.py
python3 stages.py
python3 stress_vi.py
python3 packing_control.py
python3 dither_vi.py
python3 asm_vi.py
python3 crossbuild.py
```

The archived shortlist freezes the selection made on the original 133 cases. Regenerating the continuous pass/stop bounds requires both the high-precision response library and the previous filter generator. The comparison explicitly checks all 12 archived packed banks.

## Repeat local hardware trials

Workloads include history movement and 256 stereo input frames per block. Run the timing section separately from other heavy work. The binaries and raw measurements go to scratch. The prior physical Pi results used in the report are already in the repository.

```sh
study="$PWD"
(cd "$VI_TMP" && python3 hardware.py m1 screen)
(cd "$VI_TMP" && python3 hardware.py m1 paced outside wing1 tail1 tail4 tail12 full)
(cd "$VI_TMP/orders" && python3 hardware.py m1 screen)
clang++ -O3 -ffp-contract=off -std=c++17 -mcpu=apple-m1 "$VI_TMP/variants.cpp" cache.cpp -o "$VI_TMP/cache"
(cd "$VI_TMP" && ./cache) > "$study/cache.csv"
python3 frontier_vi.py
python3 figures.py
python3 audit.py
```

For a data-only replay, `python3 figures.py` reads the published case arrays and summary tables. `python3 audit.py` checks their consistency without native builds. A fresh hardware run will vary with scheduler activity, frequency and simultaneous work. The per-method CPU ranking uses the matching outside-in control in the same randomized hardware cohort. [Raw results](hardware/) · [Evidence and measurement conventions](METHODS.md)
