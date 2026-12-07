"""Standalone publication-size figures for the mathematical and native comparisons."""
from pathlib import Path
import csv,json,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
from scipy import fft,signal
from summarize import D,K,P,R,csvrows
sys.path.insert(0,str(D))
from temporal import grid,matched
from sweep import spectrum
COLORS=['#0072B2','#D55E00','#009E73','#8F58A1','#443D46']
plt.rcParams.update({'figure.dpi':145,'savefig.dpi':170,'font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.grid':True,'grid.alpha':.22,'legend.frameon':False})
def mathplot():
    fig,ax=plt.subplots(1,2,figsize=(11.5,4.3),layout='constrained')
    rows=csvrows(R/'joint-frontier.csv')
    for target,color in zip((160,200,240,280),COLORS):
        d={}
        for row in rows:
            if int(row['target_db'])==target:
                n=int(row['n']);d[n]=float(row['guard_hz'])
        ax[0].loglog(list(d.keys()),list(d.values()),'o-',ms=4,color=color,label=f'{target} dB')
    ax[0].set(title='Bandwidth cost of deeper rejection',xlabel='Prototype coefficients',ylabel='Guard below 24 kHz (Hz)')
    ax[0].legend(title='Linear-error target',ncol=2)
    prof=csvrows(D/'transition_profiles.csv')
    for mode,color in [('centered',COLORS[0]),('strict',COLORS[1])]:
        d=[v for v in prof if v['mode']==mode]
        f=np.array([float(v['input_hz']) for v in d])/1000
        ax[1].plot(f,[float(v['desired_gain']) for v in d],color=color,label=mode.capitalize()+' desired')
        ax[1].plot(f,[float(v['peak_image']) for v in d],'--',color=color,label=mode.capitalize()+' image')
    ax[1].set(title='Matched preserved edge at 23.865 kHz',xlabel='Input tone frequency (kHz)',ylabel='Linear gain relative to input',xlim=(23.855,24.001),ylim=(-.025,1.05))
    ax[1].legend(fontsize=9)
    fig.savefig(R/'bandwidth-and-images.png');plt.close(fig)
def echoes():
    fig,ax=plt.subplots(1,2,figsize=(11.5,4.3),layout='constrained')
    designs=matched();size=65536;l=2;edge=.22
    for name,h,_,_ in [designs[3],designs[4]]:
        er=np.empty(size//2+1);assert grid(h,len(h),size,l,er)
        f=np.arange(len(er))/size;keep=f<=edge;color=COLORS[0 if name.startswith('kaiser') else 1]
        label=('Kaiser' if name.startswith('kaiser') else 'Equiripple')+f', {len(h)} taps'
        ax[0].plot(f[keep]*96,er[keep]*1e6,color=color,linewidth=1.1,label=label)
        pulse=signal.windows.chebwin(round(.00027*96000)|1,140)
        X=spectrum(pulse,1,size);X[~keep]=0;X/=max(abs(fft.irfft(X)))
        t=fft.fftshift(fft.irfft(X*er));lag=(np.arange(size)-size//2)/96
        ax[1].plot(lag,20*np.log10(np.maximum(abs(t),1e-20)),color=color,linewidth=1.2,label=label)
    ax[0].set(title='Signed passband error',xlabel='Frequency (kHz)',ylabel='Deviation from unity (parts per million)')
    ax[1].set(title='Delay-aligned broadband pulse residual',xlabel='Time relative to pulse center (ms)',ylabel='dB relative to probe peak',xlim=(-1.15,1.15),ylim=(-200,-130))
    ax[1].axvspan(-.13,.13,color='grey',alpha=.12,label='Main probe interval')
    for a in ax:a.legend(fontsize=9)
    fig.savefig(R/'matched-echo.png');plt.close(fig)
def hardware():
    fig,ax=plt.subplots(1,2,figsize=(11.5,4.3),layout='constrained')
    rows=csvrows(P/'sliding.csv')
    for color,(k,m,label) in zip(COLORS,[('w4','time','Outside-in, 2 cores'),('s4','time','Rotating, 2 cores'),('s4','single','Rotating, 1 core'),('t8','time','Forward, 2 cores')]):
        ns=[8193,16385,32769]
        ax[0].plot(ns,[np.median([float(r['p50_us'])for r in rows if (r['kernel'],r['split'],r['l'],int(r['n']))==(k,m,'4',n)]) for n in ns],'o-',label=label,color=color)
    ax[0].axhline(128/192000*1e6,color='#444',ls='--',label='128-frame quantum')
    ax[0].set(xlabel='Prototype coefficients',ylabel='Median block processing (µs)',title='Physical Pi 4, stereo 48 → 192 kHz')
    ax[0].legend(fontsize=8.5)
    r=csvrows(P/'final.csv')[6:]
    for n,color in [(16385,COLORS[0]),(32769,COLORS[1])]:
        sel=[v for v in r if int(v['n'])==n]
        for j,v in enumerate(sel):
            ax[1].plot([0,1,2,3],[float(v[q])/1000 for q in ('p50_us','p99_us','p999_us','max_us')],'o-',alpha=.75,ms=4,color=color,label=f'{n:,} taps' if j==0 else None)
    ax[1].axhline(128/192,color='#444',ls='--',label='128-frame quantum')
    ax[1].set(yscale='log',xticks=[0,1,2,3],xticklabels=['Median','P99','P99.9','Maximum'],ylabel='Work including 128-band PEQ (ms)',title='Repeat-to-repeat timing tails, 30 s trials')
    ax[1].set_yticks([.25,.4,.667,1,2,4],labels=['0.25','0.4','0.667','1','2','4'])
    ax[1].minorticks_off()
    ax[1].legend(fontsize=9)
    fig.savefig(R/'hardware-frontier.png');plt.close(fig)
def queues():
    rows = []
    for name in ('soak','recovery','same-length','aggressive'):
        rows.extend(csvrows(P / (name+'.csv')))
    labels = ['16,385 · two (first)', '8,193 · one', '16,385 · two (repeat)',
              '16,385 · one', '32,769 · two']
    y = np.arange(len(rows))
    fig, ax = plt.subplots(figsize=(9.2,4.0), layout='constrained')
    for i, r in enumerate(rows):
        work = float(r['max_us'])/1000
        queue = float(r['max_required_queue_us'])/1000
        ax.plot([work,queue],[i,i],color='#aaa',lw=1.8,zorder=1)
        ax.scatter(work,i,color=COLORS[0],s=42,label='Longest block computation' if i==0 else None)
        ax.scatter(queue,i,color=COLORS[1],marker='D',s=36,label='Maximum queue required' if i==0 else None)
        ax.annotate(f'{queue:.2f} ms',(queue,i),xytext=(5,-4),textcoords='offset points',fontsize=9)
    for reserve, style in [(4,'--'),(20,':')]:
        ax.axvline(reserve,color='#555',ls=style,lw=1.2,label=f'{reserve} ms reserve')
    ax.set(yticks=y,yticklabels=labels,xlabel='Time (ms)',ylabel='Prototype taps · workers',
           title='Five-minute Pi 4 trials at 48 → 192 kHz, 128 active PEQ bands')
    ax.set_xlim(0, max(float(r['max_required_queue_us']) for r in rows)/1000*1.19)
    ax.invert_yaxis()
    ax.legend(fontsize=9,ncol=2,loc='upper center',bbox_to_anchor=(.5,-.20))
    fig.savefig(R/'long-run-queue.png')
    plt.close(fig)


if __name__=='__main__':
    mathplot()
    echoes()
    hardware()
    queues()
