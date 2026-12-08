"""Explore fixed windows and target-specific width in cycles per output sample."""
import csv
from pathlib import Path
import numpy as np
from scipy import fft, signal, special

ROOT = Path(__file__).resolve().parent
TARGETS = (160, 180, 200, 220, 240, 260, 280)
DB = 20 / np.log(10)


def prototype(w, factor=4, cutoff=None):
    t = np.arange(len(w)) - (len(w) - 1) / 2
    fc = 0.5 / factor if cutoff is None else cutoff
    h = 2 * fc * factor * np.sinc(2 * fc * t) * w
    if cutoff is None:
        h[(t % factor == 0) & (t != 0)] = 0
    return (h + h[::-1]) / 2


def spectrum(h, factor, size):
    # Zero-phase FFT for odd lengths, absolute linear-phase response otherwise.
    z = np.zeros(size)
    z[:len(h)] = h / factor
    r = fft.rfft(np.roll(z, -(len(h) // 2)))
    return r.real if len(h) % 2 else np.abs(r)


def windows(n, broad):
    for b in np.arange(15, 35.1, .5):
        yield 'kaiser', b, np.kaiser(n, b)
    if not broad:
        return
    for a in np.arange(140, 325, 5):
        yield 'chebyshev', a, signal.windows.chebwin(n, a)
    for b in np.arange(5, 11.01, .25):
        yield 'dpss', b, signal.windows.dpss(n, b)
    for name in ('blackmanharris', 'nuttall', 'blackman'):
        yield name, 0, signal.get_window(name, n, fftbins=False)
    for p in (8, 12, 16, 20, 24, 28, 32):
        yield 'cosine_power', p, np.sin(np.linspace(0, np.pi, n)) ** p
    for b in (19, 23, 27, 31):
        for power in (.75, 1.25, 1.5):
            yield 'kaiser_power', f'{b}/{power}', np.kaiser(n, b / power) ** power
    # Frequency sampling of normalized Gegenbauer polynomial C_(n-1)(x*cos(w/2)).
    m = n - 1
    k = np.arange(n)
    for mu in (.5, 1, 2):
        for width in (6, 8, 10, 12):
            x = np.cosh(np.pi * width / m)
            v = special.eval_gegenbauer(m, mu, x * np.cos(np.pi * k / n))
            w = np.roll(fft.ifft(v).real, m // 2)
            yield 'ultraspherical', f'{mu}/{width}', w / w[m // 2]


def run():
    with (ROOT / 'window_sweep.csv').open('w') as out:
        writer = csv.writer(out)
        writer.writerow(['taps','family','shape','target_db','pass_hz','stop_hz',
                         'symmetric_halfwidth_hz','max_pass_db','max_stop_db','stop_mean_square'])
        for m in (512,1024,2048,4096,8192,16384,32768,65536):
            size = 32 * m
            fs = 192000
            k = size // 8
            for name, param, w in windows(m + 1, m in (512,2048)):
                r = spectrum(prototype(w), 4, size)
                pe = np.maximum.accumulate(np.abs(r[:k+1] - 1))
                se = np.maximum.accumulate(np.abs(r[k:][::-1]))[::-1]
                for target in TARGETS:
                    tol = 10 ** (-target / 20)
                    p = np.searchsorted(pe, tol, side='right') - 1
                    s = len(se) - np.searchsorted(se[::-1], tol, side='right')
                    if p < 0 or s >= len(se):
                        continue
                    span = max(k - p, s)
                    p, s = k - span, k + span
                    if p < 0:
                        continue
                    writer.writerow([m+1,name,param,target,p*fs/size,s*fs/size,
                                     span*fs/size,DB * pe[p],20*np.log10(se[s-k]),
                                     np.mean(r[s:]**2)])
    # Unequal pass/stop placement and odd/even control at matched fixed edges.
    with (ROOT / 'structure.csv').open('w') as out:
        wr = csv.writer(out)
        wr.writerow(['n','cutoff_hz','pass_hz','stop_hz','ripple_db','stop_db','nonzeros','nyquist_gain','nyquist_image_limit','combined_rms_limit'])
        for n in (2560,2561,5121,8193):
            for fc, edge in ((24000,24500),(23750,24000)):
                h = prototype(np.kaiser(n,22), 4, None if fc==24000 else fc/192000)
                size = 384000
                a = spectrum(h,4,size)
                g = abs(a[48000])
                wr.writerow([n,fc,23500,edge,DB*np.max(abs(abs(a[:47001])-1)),20*np.log10(np.max(abs(a[edge*2:]))),
                             np.count_nonzero(h),g,g,np.hypot(1-g,g)])
if __name__ == '__main__':
    run()
