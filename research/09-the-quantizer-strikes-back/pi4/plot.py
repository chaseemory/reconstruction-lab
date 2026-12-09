"""Physical Pi occupancy and measured error tradeoffs from the archived runs."""
from verify import read,P
import numpy as np
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
def main():
    palette={'compact':'#225988','lowgain':'#168060','deep':'#bb6125'}
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4),layout='constrained')
    runs=sorted((r for r in read('usb-playback.csv') if r['queue_blocks']=='32'),key=lambda r:(int(r['rate']),int(r['bits'])))
    for i,r in enumerate(runs):
        for j,stage in enumerate(['fir','peq','quant']):
            a.bar(i+(j-1)*.24,float(r[stage+'_cpu_pct']),.23,label=['Standard FIR','12-band PEQ','Quantizer'][j] if i==0 else None,color=['#738497','#dd9859','#225988'][j])
    a.set_xticks(range(len(runs)),[f"{int(r['rate'])/1000:g} kHz\n{r['bits']}-bit" for r in runs]);a.set_ylabel('Thread CPU / audio duration (%)');a.set_title('Pinned workers during USB playback');a.legend(fontsize=8)
    costs={(r['bank'],r['bits']):float(r['quant_cpu_pct']) for r in read('capture-runs.csv') if r['fs']=='768000'}
    for r in read('usb-noise.csv'):
        if r['fs']!='768000':continue
        name,bits=r['bank'],r['bits'];x=costs[name,bits];y=float(r['audible'])
        b.scatter(x,y,marker='o' if bits=='32' else '^',color=palette[name]);b.annotate(f'{name}, {bits}',(x,y),xytext=(3,-12 if name=='lowgain' and bits=='32' else 5),textcoords='offset points',fontsize=8)
    b.axhline(-330,color='#666',ls=':');b.set_title('768 kHz USB-bound PCM');b.set_xlabel('Quantizer core occupancy (%)');b.set_ylabel('Integrated DC–20 kHz error (dBFS)');b.margins(x=.24,y=.16)
    for ax in (a,b):ax.grid(axis='y',alpha=.2);ax.spines[['top','right']].set_visible(False)
    fig.savefig(P/'physical-results.png',dpi=160)
if __name__=='__main__':main()
