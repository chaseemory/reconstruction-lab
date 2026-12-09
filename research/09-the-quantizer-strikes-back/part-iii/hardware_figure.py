"""Summarize the physical hour cohort and the matched 768 kHz heavy-EQ layout comparison."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
P=Path(__file__).resolve().parent

def read(name):
    with (P/name).open() as stream:
        return list(csv.DictReader(stream))

def main():
    hours=sorted(read('hours.csv'),key=lambda r:(int(r['rate']),int(r['bits'])))
    layouts=[r for r in read('layouts.csv') if r['status']=='completed' and r['fs']=='768000' and r['bands']=='30']
    fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.4),layout='constrained')
    y=np.arange(len(hours))
    for key,label,marker,color in [('quant_p99','P99','o','#106b78'),('quant_p999','P99.9','s','#b15e12'),
                                  ('quant_max','Worst block','x','#89395d')]:
        work=[100*float(r[key])/float(r['budget_us']) for r in hours]
        a.scatter(work,y,label=label,marker=marker,color=color,s=41)
    a.axvline(100,ls='--',color='0.45',lw=1)
    a.set_yticks(y,[f"{int(r['rate'])/1000:g} kHz · {r['bits']} bit" for r in hours])
    a.invert_yaxis();a.set_xlabel('Quantizer work / one output period (%)')
    a.set_title('USB trials with completed block traces');a.legend(loc='best',fontsize=8)
    names={'lowgain':'Lower gain','deep':'Inverse Chebyshev 19','bounded18n32':'Two-shelf 31','free18n32':'Direct 31','free18n48':'Direct 48'}
    for offset,mode,field,label,color in [(-.21,'0','peq_cpu_pct','Separate PEQ','#398698'),
                                        (0,'0','quant_cpu_pct','Separate quantizer','#7f528f'),
                                        (.21,'1','peq_cpu_pct','Combined core','#ad651f')]:
        for i,(code,name) in enumerate(names.items()):
            record=next((r for r in layouts if r['bank']==code and r['together']==mode),None)
            if record:
                b.barh(i+offset,float(record[field]),height=.19,color=color,label=label if i==0 else None)
    b.set_yticks(range(len(names)),list(names.values()));b.invert_yaxis()
    b.set_xlabel('CPU time / audio duration (% of one core)')
    b.set_title('768 kHz · 30 moving/static bells and FFT');b.legend(loc='best',fontsize=8)
    for ax in [a,b]:ax.grid(axis='x',alpha=.2);ax.set_axisbelow(True)
    fig.savefig(P/'physical-frontier.png',dpi=170);plt.close(fig)
if __name__=='__main__':main()
