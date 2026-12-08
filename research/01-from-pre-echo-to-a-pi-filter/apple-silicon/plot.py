"""Plot all three repeats, using the range as a shaded band."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
rows = []
for name in ('limits','fine'):
    with (HERE / (name+'.csv')).open() as f:
        rows.extend(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(7.6, 4.4), layout='constrained')
for w, color in [(1,'#2854a0'),(2,'#b05a11'),(4,'#177668')]:
    subset = [r for r in rows if int(r['workers']) == w]
    ks = sorted({int(row['k']) for row in subset})
    ratios = [[float(row['wall_per_audio']) for row in subset if int(row['k']) == k] for k in ks]
    x = (16*np.array(ks)+1)/1e6
    ax.fill_between(x,[min(a) for a in ratios],[max(a) for a in ratios],color=color,alpha=.16)
    ax.plot(x,[np.median(a) for a in ratios],'.-',linewidth=2.2,markersize=6,
            color=color,label=f'{w} worker'+('s' if w>1 else ''))
ax.axhline(1.,color='#20232b',linestyle='--',linewidth=1.2,label='Real-time limit')
ax.yaxis.set_major_formatter(PercentFormatter(1.))
ax.set(xlabel='Total FIR length (millions of taps)',ylabel='Wall time per second of stereo audio',
       title='M1 direct 16× interpolation at 48 kHz',ylim=(.40,1.65))
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,ncol=2, loc='upper left')
ax.grid(axis='y',alpha=.2)
fig.savefig(HERE/'throughput.png',dpi=155)
