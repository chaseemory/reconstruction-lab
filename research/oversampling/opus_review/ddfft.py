"""Double-double (about 106-bit) arithmetic and FFT, written independently of the
research's MPFR code so the stored-coefficient response can be re-derived.

All arrays are pairs (hi, lo) of float64 with |lo| <= ulp(hi)/2.
"""
from pathlib import Path
import numpy as np
import mpmath as mp

SPLIT = 134217729.0  # 2**27 + 1


def two_sum(a, b):
    s = a + b
    bb = s - a
    e = (a - (s - bb)) + (b - bb)
    return s, e


def quick_two_sum(a, b):
    s = a + b
    return s, b - (s - a)


def split(a):
    c = SPLIT * a
    hi = c - (c - a)
    return hi, a - hi


def two_prod(a, b):
    p = a * b
    ah, al = split(a)
    bh, bl = split(b)
    e = ((ah * bh - p) + ah * bl + al * bh) + al * bl
    return p, e


def dd_add(ah, al, bh, bl):
    s, e = two_sum(ah, bh)
    t, f = two_sum(al, bl)
    e = e + t
    s, e = quick_two_sum(s, e)
    e = e + f
    return quick_two_sum(s, e)


def dd_neg(ah, al):
    return -ah, -al


def dd_mul(ah, al, bh, bl):
    p, e = two_prod(ah, bh)
    e = e + (ah * bl + al * bh)
    return quick_two_sum(p, e)


CACHE = Path(__file__).resolve().parent / 'cache'


def twiddles(m):
    """exp(-2 pi i j/m) for j < m/2 as double-double, via mpmath at 40 digits."""
    CACHE.mkdir(exist_ok=True)
    path = CACHE / f'tw{m}.npy'
    if path.exists():
        return np.load(path)
    mp.mp.dps = 40
    q = m // 8  # exact octant symmetry keeps the mpmath work small
    c = np.empty((2, q + 1))
    s = np.empty((2, q + 1))
    for j in range(q + 1):
        cv = mp.cospi(mp.mpf(2 * j) / m)
        sv = mp.sinpi(mp.mpf(2 * j) / m)
        c[0, j] = float(cv); c[1, j] = float(cv - mp.mpf(c[0, j]))
        s[0, j] = float(sv); s[1, j] = float(sv - mp.mpf(s[0, j]))
    j = np.arange(m // 2)
    cos = np.empty((2, m // 2)); sin = np.empty((2, m // 2))
    # cos(2 pi j/m), sin(2 pi j/m) for j in [0, m/2) using octant reflections.
    a = j.copy()
    # Quadrant 0: j <= m/4 ; quadrant 1: j > m/4 uses cos(pi/2+x)=-sin x
    first = a <= m // 4
    b = np.where(first, a, a - m // 4)
    # within quarter: b in [0, m/4]; use octant reflection
    lowo = b <= q
    idx = np.where(lowo, b, m // 4 - b)
    cq = np.where(lowo, c[:, idx], s[:, idx])  # cos(2 pi b/m)
    sq = np.where(lowo, s[:, idx], c[:, idx])  # sin(2 pi b/m)
    cos = np.where(first, cq, -sq)
    sin = np.where(first, sq, cq)
    out = np.stack([cos[0], cos[1], -sin[0], -sin[1]])
    np.save(path, out)
    return out


def fft_dd(rh, rl, ih, il):
    """In-place style radix-2 DIT FFT of a double-double complex vector."""
    m = len(rh)
    bits = m.bit_length() - 1
    assert 1 << bits == m
    rev = np.zeros(m, dtype=np.int64)
    idx = np.arange(m)
    for b in range(bits):
        rev |= ((idx >> b) & 1) << (bits - 1 - b)
    rh, rl, ih, il = rh[rev], rl[rev], ih[rev], il[rev]
    tw = twiddles(m)
    size = 2
    while size <= m:
        half = size // 2
        step = m // size
        wrh, wrl, wih, wil = (t[::step][:half] for t in tw)
        shape = (m // size, size)
        Rh, Rl, Ih, Il = (v.reshape(shape) for v in (rh, rl, ih, il))
        brh, brl, bih, bil = Rh[:, half:], Rl[:, half:], Ih[:, half:], Il[:, half:]
        # t = b * w
        p1 = dd_mul(brh, brl, wrh, wrl)
        p2 = dd_mul(bih, bil, wih, wil)
        trh, trl = dd_add(*p1, *dd_neg(*p2))
        p3 = dd_mul(brh, brl, wih, wil)
        p4 = dd_mul(bih, bil, wrh, wrl)
        tih, til = dd_add(*p3, *p4)
        arh, arl, aih, ail = Rh[:, :half], Rl[:, :half], Ih[:, :half], Il[:, :half]
        nrh0, nrl0 = dd_add(arh, arl, trh, trl)
        nih0, nil0 = dd_add(aih, ail, tih, til)
        nrh1, nrl1 = dd_add(arh, arl, -trh, -trl)
        nih1, nil1 = dd_add(aih, ail, -tih, -til)
        rh = np.concatenate([nrh0, nrh1], axis=1).reshape(m)
        rl = np.concatenate([nrl0, nrl1], axis=1).reshape(m)
        ih = np.concatenate([nih0, nih1], axis=1).reshape(m)
        il = np.concatenate([nil0, nil1], axis=1).reshape(m)
        size *= 2
    return rh, rl, ih, il


def zero_phase_error(h, factor, m, shift_half=False):
    """Return E(k/m) = A(k/m)/factor - [k/m <= 1/(2 factor)] for k in [0, m/2],
    computed in double-double from the exact binary64 coefficients.
    A is the delay-removed (zero-phase) response of the odd symmetric FIR h.
    With shift_half the grid is (k+1/2)/m instead (an independent sampling)."""
    n = len(h); c = n // 2
    rh = np.zeros(m); rl = np.zeros(m); ih = np.zeros(m); il = np.zeros(m)
    t = np.arange(n) - c
    if not shift_half:
        rh[t % m] = h
    else:
        # pre-twist by exp(-i pi t/m) in double-double
        mp.mp.dps = 40
        # angle -pi t/m ; t ranges over [-c, c]; compute twist for |t|<=c
        tt = np.arange(c + 1)
        cs = np.empty((2, c + 1)); sn = np.empty((2, c + 1))
        for j in tt:
            cv = mp.cospi(mp.mpf(int(j)) / m); sv = mp.sinpi(mp.mpf(int(j)) / m)
            cs[0, j] = float(cv); cs[1, j] = float(cv - mp.mpf(cs[0, j]))
            sn[0, j] = float(sv); sn[1, j] = float(sv - mp.mpf(sn[0, j]))
        a = np.abs(t); sg = np.sign(t)
        # h_t * exp(-i pi t/m) = h_t cos - i h_t sin(pi t/m)
        ph, pl = dd_mul(h, np.zeros(n), cs[0, a], cs[1, a])
        qh, ql = dd_mul(h, np.zeros(n), sn[0, a], sn[1, a])
        rh[t % m] = ph; rl[t % m] = pl
        ih[t % m] = -sg * qh; il[t % m] = -sg * ql
    rh, rl, ih, il = fft_dd(rh, rl, ih, il)
    k = np.arange(m // 2 + 1)
    vh, vl = rh[: m // 2 + 1] / factor, rl[: m // 2 + 1] / factor  # exact for factor in {2,4}
    f = (k + (0.5 if shift_half else 0.0)) / m
    one = (f <= 0.5 / factor).astype(float)
    eh, el = dd_add(vh, vl, -one, np.zeros_like(one))
    return f, eh + el, ih[: m // 2 + 1] / factor


def direct_error(h, factor, freq, dps=45):
    """mpmath direct cosine sum, used to spot-check the double-double grid."""
    mp.mp.dps = dps
    n = len(h); c = n // 2
    f = mp.mpf(freq)
    s = mp.mpf(h[c])
    for j in range(1, c + 1):
        if h[c + j] != 0.0:
            s += 2 * mp.mpf(h[c + j]) * mp.cospi(2 * f * j)
    s /= factor
    if f <= mp.mpf(1) / (2 * factor):
        s -= 1
    return s
