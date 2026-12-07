"""E2b. Golden-section refinement of stopband peaks with direct mpmath sums,
to confirm the dd-grid peaks do not exceed the research's enclosures."""
import json, math, sys
from pathlib import Path
import numpy as np
import ddfft
C = Path(__file__).resolve().parents[1] / 'phase1_filter_design' / 'coefficients'
out = {}
for line in open(Path(__file__).with_name('e2_response.jsonl')):
    r = json.loads(line)
    if r['name'] in out or r['name'] not in ('L4-N16385-B36', 'L4-N16385-B35'):
        continue
    h = np.fromfile(C / f"{r['name']}.f64", '<f8'); l = 4; n = len(h)
    f0 = r['stop_peak_freq']; w = 1.0 / (128 * (n - 1))
    g = lambda f: abs(float(ddfft.direct_error(h, l, f, dps=40)))
    a, b = f0 - w, f0 + w
    phi = (math.sqrt(5) - 1) / 2
    c, d = b - phi * (b - a), a + phi * (b - a)
    gc, gd = g(c), g(d)
    for _ in range(18):
        if gc > gd:
            b, d, gd = d, c, gc; c = b - phi * (b - a); gc = g(c)
        else:
            a, c, gc = c, d, gd; d = a + phi * (b - a); gd = g(d)
    pk = max(gc, gd)
    out[r['name']] = dict(freq=(a + b) / 2, peak=pk, attenuation_db=-20 * math.log10(pk))
    print(r['name'], out[r['name']], flush=True)
json.dump(out, open(Path(__file__).with_name('e2b_peak_refine.json'), 'w'), indent=1)
