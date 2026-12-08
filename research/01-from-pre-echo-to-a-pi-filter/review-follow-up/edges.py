"""Combined desired-tone and three image residuals at the practical transition edges."""
import csv
import math
from scipy.optimize import brentq
from filter_check import HERE, np
from validate import ev

with (HERE/'practical-edges.csv').open('w') as f:
    table = csv.writer(f)
    table.writerow(['n','beta','combined_db','input_hz'])
    for n in (8193,16385,32769):
        h = np.fromfile(HERE/f'coefficients/L4-N{n}-B36.f64', '<f8')
        def residual(hz):
            a = hz / 192000
            return math.hypot(*(ev(h,n,4,a+j/4,int(j==0)) for j in range(4)))
        for db in (-120,-60):
            cutoff = brentq(lambda hz: residual(hz)-10**(db/20),23000,24000)
            table.writerow([n,36,db,round(cutoff,4)])
