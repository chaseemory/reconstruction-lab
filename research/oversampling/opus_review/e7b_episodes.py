"""E7b. Attribute every block late against the 4 ms model to the largest work
time and release delay in the preceding six blocks, and locate the largest work
spikes within the harness's 30 s edit cycle (45,000 blocks)."""
import gzip, json
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parents[1] / 'phase3_pi4_benchmarks'
res = {}
for name in ('same-length-single', 'recovery-single', 'recovery-time', 'aggressive-time'):
    r = np.loadtxt(gzip.open(P / f'{name}-trace.csv.gz'), delimiter=',', dtype=np.int64)
    resp = r[:, 0] / 1e3; work = r[:, 1] / 1e3; n = np.arange(len(r))
    lag = resp + 1e6 * np.ceil((n + 1) * 128 / 384) * 384 / 192000 - 1e6 * n * 128 / 192000
    late = [dict(block=int(k), max_work_prev6_us=round(float(work[max(0, k - 6):k + 1].max())),
                 max_release_delay_prev6_us=round(float((resp - work)[max(0, k - 6):k + 1].max())))
            for k in np.flatnonzero(lag > 4000)]
    ph = n % 45000
    top = np.argsort(work)[-6:][::-1]
    win = (ph >= 2850) & (ph <= 2900)
    res[name] = dict(late_blocks=late, top_work=[(int(k), int(ph[k]), round(float(work[k]))) for k in top],
                     phase_2850_2900_max_us=round(float(work[win].max())),
                     phase_2850_2900_median_us=round(float(np.median(work[win]))))
json.dump(res, open(Path(__file__).with_name('e7b_episodes.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
