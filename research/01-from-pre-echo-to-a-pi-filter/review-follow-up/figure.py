"""Render the comparisons that changed the production recommendation."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

D=Path(__file__).resolve().parent
with (D/'paired-shapes.csv').open() as f:
    draws=list(csv.DictReader(f))
fig,axes=plt.subplots(1,3,figsize=(12.4,3.9),layout='constrained',gridspec_kw={'width_ratios':[1,1,1.42]})
blue='#235987'
for ax,field,title,ylabel in zip(axes[:2],['stop_grid_db','pulse_base_energy_db'],
        ['Stopband attenuation','Projected pulse residual'],['Attenuation (dB, higher is better)','Relative energy (dB, lower is better)']):
    pairs=np.array([float(row[field]) for row in draws]).reshape(-1,2)
    for p in pairs[1:]:
        ax.plot([0,1],p,color='#afbfc6',alpha=.7,lw=.95,marker='o',ms=2)
    ax.plot([0,1],pairs[0],lw=2.3,color=blue,marker='o',ms=5,label='Archived shape')
    ax.set(xticks=[0,1],xticklabels=['β = 35','β = 36'],xlim=(-.23,1.23),title=title,ylabel=ylabel)
axes[0].legend(loc='upper left',fontsize=8,frameon=False)
a=axes[2]
with (D/'pi-isolated.csv').open() as f: isolated=list(csv.DictReader(f))
with (D/'pi-paced.csv').open() as f: paced=list(csv.DictReader(f))
with (D.parent/'independent-review/e6_m1_timing.csv').open() as f: m1=dict((r[3],float(r[5])) for r in csv.reader(f))
med=lambda key:np.median([float(r['median_us']) for r in isolated if r['kernel']==key and r['beta']=='36'])
ratios=[m1['sd4']/m1['s4'],med('sd4')/med('s4'),float(paced[1]['p50_us'])/float(paced[0]['p50_us'])]
with (D/'pi-tile-isolated.csv').open() as f: revised=list(csv.DictReader(f))
with (D/'pi-tile-paced.csv').open() as f: revised_paced=next(csv.DictReader(f))
median=lambda kernel:np.median([float(r['median_us']) for r in revised if r['kernel']==kernel])
ratios.extend([median('sd4')/median('s4'),float(revised_paced['p50_us'])/float(paced[0]['p50_us'])])
vals=100*(np.asarray(ratios)-1)
pos=[4,3,2,1,0]
a.barh(pos,vals,color=[blue,'#a04a21','#a04a21',blue,blue],height=.56)
for y,v in zip(pos,vals):
    a.text(v/2 if v<0 else v+1,y,f'{v:+.1f}%',ha='center' if v<0 else 'left',va='center',color='white' if v<0 else '#442f25',fontsize=9)
a.axvline(0,lw=1,color='#39464b')
a.set(xlim=(-38,16),yticks=pos,yticklabels=['Submitted · M1 isolated','Submitted · Pi isolated','Submitted · Pi with EQ','Revised · Pi isolated','Revised · Pi with EQ'],title='Sum/difference kernel',xlabel='Change in time per block vs. original (%)')
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.set_axisbelow(True); ax.grid(axis='x' if ax is a else 'y',alpha=.18)
fig.savefig(D/'review-comparisons.png',dpi=180)
