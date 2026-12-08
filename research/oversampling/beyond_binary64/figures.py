"""Publication figures from recorded cases and precision/cost tables."""
from collections import defaultdict
from pathlib import Path
import csv
D = Path(__file__).resolve().parent
def read(path):
    with path.open() as io:
        return list(csv.DictReader(io))
def groups(rows, keys):
    result = defaultdict(list)
    for row in rows:
        result[tuple(row[k] for k in keys)].append(row)
    return result
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def main():
    curves=read(D/'precision-curves.csv')
    fig,axes=plt.subplots(1,3,figsize=(12.5,4.3),layout='constrained',sharey=True)
    for ax,(key,title) in zip(axes,[('peak_s','Crest'),('zero_s','Zero crossing'),('slope_s','Maximum slope')]):
        for form,color in [('fixed','#bc512d'),('float','#246b8d')]:
            for co,ls in [('historical','-'),('shallow',':')]:
                z=sorted([r for r in curves if r['kind']==form and r['cohort']==co and r['metric']==key],key=lambda r:int(r['bits']))
                ax.plot([int(r['bits']) for r in z],[float(r['worst_db']) for r in z],ls,color=color,linewidth=1.5,label=f'{form}, {co}')
        ax.axhline(-330,color='#333',ls='--',lw=.8);ax.set(title=title,xlabel='Fixed storage bits or significand bits');ax.grid(alpha=.16)
    axes[0].set_ylabel('Worst timing displacement (dB relative to input interval)')
    axes[0].legend(fontsize=7)
    fig.suptitle('Rounding the analytical waveform directly • 16× at 48 kHz');fig.savefig(D/'precision.png',dpi=155);plt.close(fig)
    fr=read(D/'pareto.csv')
    colors={'q64':'#92672e','q66x88':'#bc512d','q80':'#23916c','q96':'#634586','outside':'#246b8d'}
    fig,axes=plt.subplots(2,3,figsize=(12,6.5),layout='constrained')
    for ax,(key,title) in zip(axes.flat,[('wave_rms','Waveform RMS (dBFS)'),('d1_relative','Relative first derivative'),('d2_relative','Relative second derivative'),('peak_s','Crest timing'),('zero_s','Zero-crossing timing'),('slope_s','Maximum-slope timing')]):
        r=[v for v in fr if v['metric']==key];front=sorted([v for v in r if v['pareto']=='1'],key=lambda z:float(z['relative_cost']))
        ax.plot([float(q['relative_cost']) for q in front],[float(q['db']) for q in front],color='#9aa5a4',lw=1)
        for q in r:ax.scatter(float(q['relative_cost']),float(q['db']),color=colors.get(q['method'],'#afb4b6'),s=24)
        ax.set(title=title,xscale='log',xlabel='M1 CPU cost / outside-in');ax.grid(alpha=.18)
    from matplotlib.lines import Line2D
    fig.legend([Line2D([],[],marker='o',lw=0,color=v) for v in colors.values()],['Q64','Q66 × Q88','Q80','Q96','FP64 outside-in'],loc='outside lower center',ncol=5,frameon=False)
    fig.suptitle('Realized worst-case errors on the same 141 transients • dB, lower is better');fig.savefig(D/'cost-frontier.png',dpi=155);plt.close(fig)
    rows=read(D/'subordination.csv')
    fig,ax=plt.subplots(figsize=(8.5,4.5),layout='constrained')
    for name in ['q64','q72','q80','q96','double-double','q128']:
        pairs=sorted((float(t[0]),max(float(z['ratio_db']) for z in rs)) for t,rs in groups([r for r in rows if r['method']==name],['target']).items())
        ax.plot(*zip(*pairs),marker='.',label=name)
    ax.axhline(-6,color='#333',ls='--',lw=1);ax.grid(alpha=.18);ax.legend(ncol=3)
    ax.set(title='When does the finite filter stop dominating?',xlabel='Mathematical filter accuracy target (dB of rejection at 98.09% Nyquist)',ylabel='Finite / numerical RMS (dB), worst of four probes')
    fig.savefig(D/'crossover.png',dpi=155);plt.close(fig)
if __name__=='__main__':main()
