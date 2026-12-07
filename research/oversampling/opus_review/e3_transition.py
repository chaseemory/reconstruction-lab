"""E3. Near-Nyquist desired/image gains and the white-input combined residual,
recomputed by direct float64 cosine sums (errors here are >= 1e-12, so
float64 is ample)."""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / 'phase1_filter_design' / 'coefficients'


def response(h, l, f):
    c = len(h) // 2
    j = np.arange(1, c + 1)
    hj = h[c + 1:]
    nz = hj != 0
    j, hj = j[nz], hj[nz]
    out = np.empty(len(f))
    for s in range(0, len(f), 256):
        ff = f[s:s + 256, None]
        out[s:s + 256] = (h[c] + 2 * (hj * np.cos(2 * np.pi * ff * j)).sum(1)) / l
    return out


def tone(h, l, fin_hz, fout):
    f0 = fin_hz / fout
    gains = [response(h, l, np.array([abs((f0 + j / l + .5) % 1 - .5)]))[0] for j in range(l)]
    return gains


res = {}
fout = 192000.
for name in ('L4-N16385-B35', 'L4-N8193-B35', 'L4-N32769-B35', 'strict-L4-N32769-B35'):
    h = np.fromfile(C / f'{name}.f64', '<f8')
    l = 4
    r = {}
    for hz in (23865.23, 23932.62, 23986.52, 23999.0):
        g = tone(h, l, hz, fout)
        r[str(hz)] = dict(desired=g[0], image_nearest=g[3], image_nearest_db=float(20 * np.log10(abs(g[3]) + 1e-300)),
                          residual=float(np.sqrt((1 - g[0]) ** 2 + sum(x * x for x in g[1:]))))
    # combined relative RMS residual for white input over [0, Fin/2):
    # only the last few hundred Hz contribute; integrate densely there.
    lo = 24000 - 600.
    hz = np.linspace(lo, 24000, 60001)[:-1]
    f0 = hz / fout
    g0 = response(h, l, f0)
    gi = [response(h, l, np.abs((f0 + j / l + .5) % 1 - .5)) for j in (1, 2, 3)]
    r2 = (1 - g0) ** 2 + sum(g * g for g in gi)
    integral = np.trapezoid(r2, hz)
    r['white_input_relative_rms'] = float(np.sqrt(integral / 24000))
    r['residual_power_equivalent_hz'] = float(integral)
    # width over which the combined residual exceeds -120 dB and -60 dB
    for thr in (1e-3, 1e-6):
        above = hz[np.sqrt(r2) > thr]
        r[f'residual_above_{thr:g}_from_hz'] = float(above.min()) if len(above) else None
    res[name] = r
json.dump(res, open(Path(__file__).with_name('e3_transition.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
