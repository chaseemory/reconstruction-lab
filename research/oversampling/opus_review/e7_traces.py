"""E7. Re-derive queue requirements from the native per-block traces and
separate computation spikes from release (wakeup) delays."""
import gzip, json, math
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parents[1] / 'phase3_pi4_benchmarks'
OUT = 192000.; B = 32 * 4; HW = 384
res = {}
for name in ('same-length-single', 'recovery-single', 'recovery-time', 'aggressive-time'):
    rows = np.loadtxt(gzip.open(P / f'{name}-trace.csv.gz'), delimiter=',', dtype=np.int64)
    resp = rows[:, 0] / 1e3; work = rows[:, 1] / 1e3  # µs
    n = np.arange(len(rows))
    consumed = np.ceil((n + 1) * B / HW) * HW
    lag = resp + 1e6 * consumed / OUT - 1e6 * n * B / OUT
    late4 = lag > 4000; late20 = lag > 20000
    ep4 = int(np.count_nonzero(np.diff(np.r_[0, late4.astype(int)]) == 1))
    first = n % 3 == 0
    start_delay = resp - work
    r = dict(blocks=len(rows), max_queue_ms=float(lag.max() / 1e3), late_4ms=int(late4.sum()), episodes_4ms=ep4,
             late_20ms=int(late20.sum()), structural_queue_floor_ms=float(np.median(lag) / 1e3),
             work_us=dict(p50=float(np.median(work)), p99=float(np.quantile(work, .99)), p9999=float(np.quantile(work, .9999)), max=float(work.max())),
             blocks_work_over_1ms=int(np.sum(work > 1000)), blocks_work_over_0p667ms=int(np.sum(work > 666.7)),
             burst_first_start_delay_us=dict(p50=float(np.median(start_delay[first])), p9999=float(np.quantile(start_delay[first], .9999)), max=float(start_delay[first].max())))
    # what drove the worst block: own work, or delay before it started
    k = int(np.argmax(lag))
    r['worst_block'] = dict(index=k, lag_ms=float(lag[k] / 1e3), work_us=float(work[k]), start_delay_us=float(start_delay[k]),
                            preceding_10_work_us=[round(float(v)) for v in work[max(0, k - 10):k]])
    res[name] = r
for e in ('same-length', 'aggressive', 'recovery'):
    temps = []
    for line in open(P / f'{e}-environment.jsonl'):
        v = json.loads(line)
        if isinstance(v, list) and len(v) > 3:
            try: temps.append((v[-5] if isinstance(v[-5], float) else v[1], int(v[-4]) / 1000))
            except Exception: pass
    if temps:
        t = np.array(temps)
        res[f'{e}_temperature'] = dict(samples=len(t), first_minute_mean=float(t[:30, 1].mean()), last_minute_mean=float(t[-30:, 1].mean()), max=float(t[:, 1].max()))
json.dump(res, open(Path(__file__).with_name('e7_traces.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
