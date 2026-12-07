"""E9. How many stored taps equal the unwindowed sinc, exactly or within a tolerance."""
import json
from pathlib import Path
import numpy as np, mpmath as mp
C = Path(__file__).resolve().parents[1] / 'phase1_filter_design' / 'coefficients'
mp.mp.dps = 50
out = {}
for name in ('L4-N16385-B35', 'L4-N16385-B36', 'L4-N8193-B35', 'L4-N32769-B35', 'L2-N8193-B35'):
    h = np.fromfile(C / f'{name}.f64', '<f8'); l = int(name[1]); n = len(h); m = n // 2
    absd = np.zeros(n); reld = np.zeros(n); exact = np.zeros(n, bool); structural = np.zeros(n, bool)
    for i in range(n):
        j = i - m
        if j == 0: s = mp.mpf(1)
        elif j % l == 0: s = mp.mpf(0)
        else: s = mp.sin(mp.pi * mp.mpf(j) / l) / (mp.pi * mp.mpf(j) / l)
        structural[i] = (j % l == 0)
        exact[i] = float(s) == h[i]
        d = abs(mp.mpf(h[i]) - s)
        absd[i] = float(d); reld[i] = float(d / abs(s)) if s != 0 else 0.0
    nz = ~structural
    r = dict(taps=n, structural_zeros_plus_centre=int(structural.sum()),
             exact_equal_to_rounded_sinc_total=int(exact.sum()),
             exact_equal_nonstructural=int((exact & nz).sum()),
             min_abs_diff_nonstructural_db=float(20*np.log10(absd[nz].min())),
             min_rel_diff_nonstructural_db=float(20*np.log10(reld[nz].min())))
    for t in (-300, -250, -200, -180, -160, -140, -120, -100, -80, -60, -40):
        thr = 10 ** (t / 20)
        r[f'abs<={t}dB'] = dict(count_nonstructural=int((nz & (absd <= thr)).sum()),
                                pct_of_all=100*float(((absd <= thr)).sum())/n)
        r[f'rel<={t}dB'] = dict(count_nonstructural=int((nz & (reld <= thr)).sum()))
    out[name] = r
    print(name, json.dumps(r))
json.dump(out, open(Path(__file__).with_name('e9_sinc_fraction.json'), 'w'), indent=1)
