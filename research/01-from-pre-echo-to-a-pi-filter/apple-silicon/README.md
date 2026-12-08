# Reproducing the M1 16× experiment

Run from the Contour repository root on an Apple Silicon Mac. The native benchmark uses Apple clang, Accelerate with the public single-thread BLAS API, NEON and the Mach monotonic clock. The offline checks use the Python environment from the [existing research](../REPRODUCE.md), with NumPy, SciPy, Matplotlib and mpmath. The commands assume Homebrew MPFR and its headers under /opt/homebrew. On the research Mac, adding /tmp/contour-rebuttal-python to PYTHONPATH exposed the existing mpmath installation.

```bash
dir=research/01-from-pre-echo-to-a-pi-filter/apple-silicon
clang++ -std=c++20 -O3 -mcpu=apple-m1 -framework Accelerate -pthread "$dir/bench.cpp" -o /tmp/contour-m1-16bench
cc -O3 -I/opt/homebrew/include -L/opt/homebrew/lib "$dir/precise.c" -lmpfr -o /tmp/contour-m1-coeff
cc -O3 -shared -fPIC -I/opt/homebrew/include -L/opt/homebrew/lib research/01-from-pre-echo-to-a-pi-filter/filter-design/response.c -lmpfr -o /tmp/contour-os-response.so
banks=/tmp/contour-m1-16x-banks
precise=/tmp/contour-m1-qualified
python3 "$dir/design.py" "$banks" --precise 4096
python3 "$dir/measure.py" screen
python3 "$dir/measure.py" blocks
python3 "$dir/measure.py" tiles
python3 "$dir/measure.py" limits --repeats 3
python3 "$dir/measure.py" neon_limits --repeats 2
python3 "$dir/measure.py" fine --repeats 3
bash "$dir/qualify.sh" "$precise" "$banks"
python3 "$dir/measure.py" paced --banks "$precise"
python3 "$dir/measure.py" minute --banks "$precise"
python3 "$dir/verify.py" "$precise"
python3 "$dir/response.py" "$precise"
python3 "$dir/measure.py" million --banks "$precise"
python3 "$dir/measure.py" buffered --banks "$precise"
python3 "$dir/measure.py" neon_paced
python3 "$dir/measure.py" large_blocks
python3 "$dir/plot.py"
python3 "$dir/measure.py" neon_four
```

The sweep uses 32 untimed warm-up blocks per process and a deterministic shuffle within each repetition. Run stages sequentially. Each stage replaces its own result file. The raw traces exist temporarily while measure.py computes the queue counts and service-time summaries. CSV column k gives the number of taps per non-copy phase. Total prototype length is 16k + 1. The tile column describes only the strided BLAS kernel. The other kernels use their own layouts.

wall_per_audio divides elapsed wall time by the simulated audio duration. Use this column for unpaced capacity. For paced work, mean_work_us divided by budget_us gives service demand, and max_response_us includes dispatch lateness and accumulated backlog relative to the intended release. cpu_per_audio divides aggregate user and system process CPU time by nominal audio duration. It measures CPU seconds per audio second. over_one_period, over_four_periods and over_eight_periods count completions over each respective threshold. The unpaced harness uses service time for those columns.

qualify.sh generates high-precision banks for the paced BLAS cases, checks the 65,537-tap bank against the older 80-digit generator, and records SHA-256 hashes. The other screen banks use fast binary64 design for timing. verify.py compares the output against the canonical rounded taps with the original 192-bit direct convolution oracle. response.py applies the earlier 160-bit transfer-grid and continuous-band enclosure to the 65,537-tap canonical bank, and checks selected frequencies for each longer high-precision bank.
