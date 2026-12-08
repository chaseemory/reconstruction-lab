"""E10. Can a window leave a large fraction of taps exactly sinc and keep ~320 dB?

Screen at N=4097, L=4 (transition widths scale with length when measured in
prototype bins, 1/(N-1) cycles/sample). Coefficients are computed at 30 digits
and evaluated as double-double (no binary64 rounding floor), so the screen
measures the window shape itself.

Families (u = |j|/m, m = (N-1)/2):
  A(phi, beta): w = 1 for u <= phi, else Kaiser_beta((u-phi)/(1-phi))   [flat + half-Kaiser taper]
  B(phi, beta): flat rectangle convolved with a discrete Kaiser bump, taper length (1-phi) m
  C(p, beta):   w = Kaiser_beta(u**p)   [smooth, numerically flat near the centre]
phi = 0 (A) and p = 1 (C) are the ordinary Kaiser window.

For each design: the symmetric guard (in prototype bins) needed so that both the
passband error and the stopband magnitude stay below each target, and the
fraction of nonzero taps whose binary64 value equals binary64(sinc).
"""
import json, math, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy import fft
import ddfft

N, L = 4097, 4
M = 64 * (N - 1)
m = (N - 1) // 2
TARGETS = (320, 300, 280, 260, 240, 200, 160)
DPS = 30


def sinc_table():
    mp.mp.dps = DPS
    s = [mp.mpf(1)]
    for j in range(1, m + 1):
        s.append(mp.mpf(0) if j % L == 0 else mp.sin(mp.pi * j / L) / (mp.pi * mp.mpf(j) / L))
    return s


def kaiser(beta, v):
    return mp.besseli(0, beta * mp.sqrt(1 - v * v)) / mp.besseli(0, beta)


def window(family, par, beta):
    mp.mp.dps = DPS
    b = mp.mpf(beta)
    w = [mp.mpf(1)] * (m + 1)
    if family == 'A':
        phi = mp.mpf(par)
        den = mp.besseli(0, b)
        for j in range(m + 1):
            u = mp.mpf(j) / m
            if u > phi:
                v = (u - phi) / (1 - phi)
                w[j] = mp.besseli(0, b * mp.sqrt(max(0, 1 - v * v))) / den
    elif family == 'B':
        half = int(round((1 - par) * m / 2))
        if half < 1:
            return None
        den = mp.besseli(0, b)
        kv = [mp.besseli(0, b * mp.sqrt(max(0, 1 - (mp.mpf(k) / half) ** 2))) / den for k in range(-half, half + 1)]
        total = mp.fsum(kv)
        prefix = [mp.mpf(0)]
        for v in kv:
            prefix.append(prefix[-1] + v)
        # w(j) = 1 - P(j - (m - half) - 1)/S, where P(i) sums kv over k <= i (index i+half)
        for j in range(m + 1):
            i = j - (m - half) - 1  # bump index in [-half, half]
            if i >= -half:
                w[j] = 1 - prefix[i + half + 1] / total
    elif family == 'C':
        p = par
        den = mp.besseli(0, b)
        for j in range(m + 1):
            s = (mp.mpf(j) / m) ** p
            w[j] = mp.besseli(0, b * mp.sqrt(max(0, 1 - s * s))) / den
    return w


SINC = None


def design(args):
    family, par, beta = args
    global SINC
    if SINC is None:
        SINC = sinc_table()
    w = window(family, par, beta)
    if w is None:
        return None
    mp.mp.dps = DPS
    half_hi = np.empty(m + 1); half_lo = np.empty(m + 1); exact = 0; nonzero = 0
    for j in range(m + 1):
        v = SINC[j] * w[j]
        hi = float(v); half_hi[j] = hi; half_lo[j] = float(v - hi)
        if j and j % L:
            nonzero += 1
            exact += hi == float(SINC[j])
    hi = np.r_[half_hi[:0:-1], half_hi]; lo = np.r_[half_lo[:0:-1], half_lo]
    f, e, _ = ddfft.zero_phase_error(hi, L, M)
    z = np.zeros(M); t = np.arange(N) - m; z[t % M] = lo
    e = e + fft.rfft(z).real / L
    d = np.abs(f - 0.5 / L)
    order = np.argsort(-d)
    env = np.maximum.accumulate(np.abs(e[order]))  # max |E| over distance >= d
    dist = d[order]
    guards = {}
    for t in TARGETS:
        ok = env <= 10 ** (-t / 20)
        # smallest distance such that all points at >= that distance are within target
        k = np.argmin(ok) if not ok.all() else len(ok)
        guards[t] = float(dist[k - 1] * (N - 1)) if k > 0 else None
    return dict(family=family, par=par, beta=beta, exact_fraction=exact / nonzero,
                exact_taps=exact, nonzero_taps=nonzero, guard_bins=guards)


if __name__ == '__main__':
    ddfft.twiddles(M)
    betas = [float(b) for b in np.arange(14, 44.01, 0.5)]
    jobs = []
    for phi in (0.0, 0.05, 0.1, 0.3, 0.5):
        jobs += [('A', phi, b) for b in betas]
    for phi in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
        jobs += [('B', phi, b) for b in betas]
    for p in (2, 3, 4, 6, 8, 12, 16, 24, 32):
        jobs += [('C', p, b) for b in betas]
    out = Path(__file__).with_name('e10_flat_windows.jsonl')
    with Pool(7) as pool, out.open('w') as fh:
        for i, r in enumerate(pool.imap_unordered(design, jobs, chunksize=2)):
            if r is not None:
                fh.write(json.dumps(r) + '\n'); fh.flush()
            if i % 100 == 0:
                print(i, len(jobs), flush=True)
