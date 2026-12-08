"""Empirical distribution of the whole-track peaks, before the extra pad."""
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from summarize import D,NAMES
data=[json.loads(l) for l in (D/'full.jsonl').open()]
fig,ax=plt.subplots(figsize=(8.2,4.1),layout='constrained')
colors=['#1a5680','#b64e26','#78834e','#674a99','#287c76']
for (name,title),color in zip(NAMES.items(),colors):
    levels=np.sort([20*np.log10(r['peak']) for r in data if r['profile']==name])
    assert len(levels)==91
    xs=np.r_[-16,levels,4]
    ys=np.r_[100,100*(len(levels)-np.arange(1,1+len(levels)))/len(levels),0]
    ax.step(xs,ys,where='post',lw=1.8,label=title,color=color)
for n in range(4):ax.axvline(n,color='#858585',lw=.8,ls='--',zorder=0)
ax.set(xlim=(-9,3.6),ylim=(-1,103),xlabel='Whole-track 4× peak threshold (dBFS)',ylabel='Tracks above threshold (%)')
ax.grid(axis='y',alpha=.18);ax.spines[['right','top']].set_visible(False)
ax.legend(loc='lower left',fontsize=9,frameon=True);fig.savefig(D/'peak-distribution.png',dpi=170)
