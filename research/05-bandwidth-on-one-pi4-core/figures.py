"""Draw occupancy and real-time margins, and the error mechanisms at the exact band edge."""
from shared import HERE,load
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def figures():
    recipes={int(r['label']):r for r in load('recipes.csv')}
    summaries=load('streaming.csv');numbers={int(r['label']):r for r in load('numerical.csv')}
    chosen=json.loads((HERE/'results/selection.json').read_text())
    by_key={(int(r['label']),int(r['block']),r['scope']):r for r in summaries}
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    points=[r for r in summaries if r['scope']=='eligible' and r['block']=='128']
    ax.scatter([100*float(recipes[int(r['label'])]['edge']) for r in points],[100*float(r['cpu_avg']) for r in points],color='#667884',s=23)
    ticks=[];fin=[];peak=[];band=[]
    for budget,item in chosen.items():
        l=item['label'];r=by_key[l,item['block'],'eligible-long'];frac=float(recipes[l]['edge'])*100
        ticks.append(f"{frac:.2f}%\n{item['block']} frames")
        ax.scatter(frac,100*float(r['cpu_avg']),color='#b44d28',marker='D',s=31)
        period=item['block']/48000*1e6
        band.append(100*float(r['p99_us'])/period);fin.append(100*float(r['p999_us'])/period)
        peak.append(100*float(r['max_us'])/period)
    ax.set(xlabel='Certified bandwidth (% of input Nyquist)',ylabel='Single-core occupancy (%)')
    x=np.arange(len(ticks))
    bx.scatter(x,band,label='P99',s=45);bx.scatter(x,fin,marker='x',label='P99.9',s=45)
    bx.scatter(x,peak,marker='^',label='Maximum',s=40)
    bx.axhline(90,color='#888',linestyle='--',linewidth=1,label='P99.9 ceiling');bx.axhline(100,color='#222',linewidth=1)
    bx.set(xticks=x,xticklabels=ticks,ylabel='Release-to-finish (% of block period)')
    bx.legend(frameon=False,fontsize=8,ncol=2,loc='lower right')
    for a in (ax,bx):a.grid(axis='y',alpha=.2)
    fig.savefig(HERE/'pi-streaming.png',dpi=165);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7.5,3.2),layout='constrained')
    for i,(field,title,color) in enumerate([('finite_edge_rms16','Finite FIR','#4d7886'),('effective_edge_rms16','Stored coefficients incl. packing','#c47842'),('arithmetic_edge_rms16','Runtime arithmetic','#294466')]):
        vals=[float(numbers[t['label']][field]) for t in chosen.values()]
        ax.scatter(x+(i-1)*.13,vals,label=title,color=color,s=40)
    ax.set(yscale='log',xticks=x,xticklabels=[t.split('\n')[0] for t in ticks],xlabel='Certified bandwidth (% of input Nyquist)',ylabel='Exact-edge burst error (FS RMS)')
    ax.grid(axis='y',which='both',alpha=.2);ax.legend(frameon=False,loc='lower right',fontsize=8)
    fig.savefig(HERE/'exact-edge-stages.png',dpi=165);plt.close(fig)
if __name__=='__main__':figures()
