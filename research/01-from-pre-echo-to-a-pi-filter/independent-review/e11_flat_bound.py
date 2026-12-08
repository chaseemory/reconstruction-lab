"""E11. (a) Family C with an extended beta range. (b) An upper bound for ANY
window with an exactly-sinc central fraction phi: minimax linear programming
over every remaining (taper) tap, which is the most general window with that
flat region. Done at N=513, L=4, 100 dB (float64 LP is reliable there) and
compared with Kaiser and the flat-top family B at the same length and level.
Reported quantity: guard (prototype bins) needed to reach the target, and its
ratio to the unconstrained (phi=0) LP optimum and to Kaiser."""
import json, math
from pathlib import Path
import numpy as np
from scipy import optimize, fft, signal
import e10_flat_windows as e10

OUT = {}
# (a) family C, wider beta
c_rows = []
for p in (2, 4, 8, 16):
    best = None
    for beta in np.arange(36, 121, 4.0):
        r = e10.design(('C', p, float(beta)))
        g = r['guard_bins'].get(320) or r['guard_bins'].get('320')
        if g is not None and (best is None or g < best[0]):
            best = (g, float(beta), r['exact_fraction'])
    c_rows.append(dict(p=p, guard320=best[0], beta=best[1], exact_fraction=best[2], ratio_to_kaiser=best[0] / 11.140625))
    print('C', c_rows[-1], flush=True)
OUT['family_C_wide_beta'] = c_rows

# (b) LP bound
N, L = 513, 4
m = (N - 1) // 2
TARGET = 10 ** (-100 / 20)
G = 16 * (N - 1)
f = np.arange(G // 2 + 1) / G
j = np.arange(1, m + 1)
sinc = np.sinc(j / L)
C = 2 * np.cos(2 * np.pi * np.outer(f, j)) / L   # contribution of a symmetric pair


def lp_error(phi, guard):
    free = (j > phi * m) & (j % L != 0)
    fixed = (j <= phi * m) & (j % L != 0)
    base = (1.0 / L) + C[:, fixed] @ sinc[fixed]   # centre tap 1 plus fixed sinc taps
    desired = (f <= 1 / (2 * L)).astype(float)
    band = np.abs(f - 1 / (2 * L)) >= guard / (N - 1)
    A = C[band][:, free]; r = (desired - base)[band]
    nv = A.shape[1]
    # minimise d subject to |A x - r| <= d
    Aub = np.vstack([np.c_[A, -np.ones(len(r))], np.c_[-A, -np.ones(len(r))]])
    bub = np.r_[r, -r]
    res = optimize.linprog(np.r_[np.zeros(nv), 1], A_ub=Aub, b_ub=bub,
                           bounds=[(None, None)] * nv + [(0, None)], method='highs')
    return res.fun if res.success else math.inf


def min_guard(phi):
    lo, hi = 0.5, 60.0
    if lp_error(phi, hi) > TARGET:
        return None
    for _ in range(14):
        mid = (lo + hi) / 2
        if lp_error(phi, mid) <= TARGET: hi = mid
        else: lo = mid
    return hi


def window_guard(w):
    t = np.arange(N) - m
    h = np.sinc(t / L) * w
    h[(t % L == 0) & (t != 0)] = 0
    z = np.zeros(G); z[t % G] = h / L
    a = fft.rfft(z).real
    e = a - (f <= 1 / (2 * L))
    d = np.abs(f - 1 / (2 * L)); o = np.argsort(-d)
    env = np.maximum.accumulate(np.abs(e[o])); ok = env <= TARGET
    k = np.argmin(ok) if not ok.all() else len(ok)
    return d[o][k - 1] * (N - 1)


kai = min(window_guard(np.kaiser(N, b)) for b in np.arange(6, 16, .125))


def b_window(phi, beta):
    half = int(round((1 - phi) * m / 2)); k = np.kaiser(2 * half + 1, beta)
    P = np.r_[0, np.cumsum(k)] / k.sum()
    w = np.ones(m + 1)
    for jj in range(m + 1):
        i = jj - (m - half) - 1
        if i >= -half: w[jj] = 1 - P[i + half + 1]
    return np.r_[w[:0:-1], w]


rows = []
lp0 = min_guard(0.0)
for phi in (0.0, 0.1, 0.2, 0.3, 0.5, 0.7):
    g = min_guard(phi)
    gb = min(window_guard(b_window(phi, b)) for b in np.arange(4, 16, .25))
    rows.append(dict(phi=phi, lp_guard=g, lp_ratio_to_lp0=g / lp0, lp_ratio_to_kaiser=g / kai,
                     familyB_guard=gb, familyB_ratio_to_kaiser=gb / kai, bound_2_over_1_minus_phi=2 / (1 - phi)))
    print(rows[-1], flush=True)
OUT['lp_bound_N513_100dB'] = dict(kaiser_guard=kai, rows=rows)
json.dump(OUT, open(Path(__file__).with_name('e11_flat_bound.json'), 'w'), indent=1)
