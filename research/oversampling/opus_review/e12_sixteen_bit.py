"""E12. Fraction of nonzero taps 'identical to sinc' at 16-bit tolerance (2^-16),
absolute (re unit centre) and relative, for Kaiser windows from 16,385 taps to ~1M taps."""
import json
from pathlib import Path
import numpy as np
from scipy.special import i0e
tol = 2.0 ** -16
res = []
for n, l, beta in [(16385, 4, 35), (16385, 4, 20), (1015809, 16, 35), (1015809, 16, 20), (1015809, 16, 10)]:
    m = n // 2
    j = np.arange(1, m + 1)
    nz = j % l != 0
    j = j[nz]
    s = np.sinc(j / l)
    u = j / m
    x = beta * np.sqrt(1 - u * u)
    w = i0e(x) * np.exp(x - beta) / i0e(beta)          # I0(x)/I0(beta), overflow-safe
    d = np.abs(s) * (1 - w)
    res.append(dict(taps=n, L=l, beta=beta,
                    abs_within_16bit=float(np.mean(d <= tol)),
                    rel_within_16bit=float(np.mean((1 - w) <= tol))))
    print(res[-1])
json.dump(res, open(Path(__file__).with_name('e12_sixteen_bit.json'), 'w'), indent=1)
