"""E8. Coherent-tone images of the research kernel (s4) and the sum/difference
prototype (sd4), measured with double-double DFT bins (period-4096 tones)."""
import json, subprocess, math
from pathlib import Path
import numpy as np
import ddfft
from ddfft import two_prod, dd_add
C = Path(__file__).resolve().parents[1] / 'phase1_filter_design' / 'coefficients'
BIN = '/private/tmp/claude-501/s/614633686666/scratchpad/kt/release/review-kernels'
W = Path('/private/tmp/claude-501/s/614633686666/scratchpad/e8'); W.mkdir(exist_ok=True)
P, L = 4096, 4
M = P * L
tw = ddfft.twiddles(M)  # exp(-2 pi i j/M), j < M/2, as [cos_hi, cos_lo, -sin_hi, -sin_lo]

def w(idx):
    idx = idx % M
    neg = idx >= M // 2
    j = np.where(neg, idx - M // 2, idx)
    s = np.where(neg, -1.0, 1.0)  # exp(-i pi) = -1
    return s * tw[0][j], s * tw[1][j], s * tw[2][j], s * tw[3][j]

def dd_sum(h, l):
    while len(h) > 1:
        if len(h) % 2: h = np.r_[h, 0.]; l = np.r_[l, 0.]
        h, l = dd_add(h[0::2], l[0::2], h[1::2], l[1::2])
    return h[0] + l[0]

def bin_dft(y, b):
    i = np.arange(len(y)) * (M // len(y))
    ch, cl, sh, sl = w(i * b)
    rh, rl = two_prod(y, ch); rl = rl + y * cl
    ih, il = two_prod(y, sh); il = il + y * sl
    return complex(dd_sum(rh, rl), dd_sum(ih, il)) / len(y)

res = []
coef = C / 'L4-N16385-B35.f64'
for k in (85, 1601, 2020, 2036):
    one = .75 * np.cos(2 * np.pi * ((k * np.arange(P)) % P) / P)
    s = np.tile(one, 3)
    np.stack([s, s], axis=1).astype('<f8').tofile(W / 'in.f64')
    ref = bin_dft(one, k)
    for kind in ('s4', 'sd4'):
        subprocess.run([BIN, 'stream', str(coef), '4', kind, str(W / 'in.f64'), '32', str(W / 'y.f64')], check=True)
        y = np.fromfile(W / 'y.f64', '<f8').reshape(-1, 2)[P * L:2 * P * L, 0].copy()
        comps = [bin_dft(y, k + j * P) / ref for j in range(L)]
        img = max(abs(c) for c in comps[1:])
        row = dict(kernel=kind, source_hz=k * 48000 / P, gain_minus_one=abs(comps[0]) - 1,
                   max_image_db=20 * math.log10(img) if img else None)
        res.append(row); print(row, flush=True)
json.dump(res, open(Path(__file__).with_name('e8_coherent.json'), 'w'), indent=1)
