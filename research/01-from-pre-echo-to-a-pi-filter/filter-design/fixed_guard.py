"""Test whether small beta changes improve every finalist at its existing band edges."""
import csv
import math

import mpmath as mp
import numpy as np

from enclose import enclosure
from generate import generate
from sweep import ROOT, DB
from temporal import grid


def main():
    mp.mp.dps = 80
    with (ROOT / 'fixed_guard.csv').open('w', buffering=1) as stream:
        out = csv.writer(stream)
        out.writerow(['factor','n','beta','guard_bins','pass_bound_db','stop_lower_db'])
        for n in (8193, 16385, 32769):
            for beta in (35, 35.5, 36, 36.25):
                master = np.asarray(generate(n, 4, beta), dtype='f8')
                if n == 16385 and beta == 36:
                    master.astype('<f8').tofile(ROOT / 'coefficients/L4-N16385-B36.f64')
                for l, h in ((4, master), (2, np.ascontiguousarray(master[::2]))):
                    size = 64 * (len(h)-1)
                    residual = np.empty(size//2+1)
                    assert grid(h, len(h), size, l, residual)
                    ny, guard = size//(2*l), 736
                    def bound(samples):
                        return enclosure(samples, np.sum(abs(h))/l, math.pi/64)
                    pass_error = bound(residual[:ny-guard+1])
                    stop_error = bound(residual[ny+guard:])
                    out.writerow([l,len(h),beta,11.5,-DB*np.log1p(-pass_error),-20*np.log10(stop_error)])


if __name__ == '__main__':
    main()
