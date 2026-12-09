"""Generate reproducible static research figures plus the combined, feasible search envelopes."""
from study import *
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/reconstruction-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import gzip
def read(file):
    with (P/file).open() as f:return list(csv.DictReader(f))
def combined():
    with gzip.open(P/'screen.csv.gz','rt') as f:pool=list(csv.DictReader(f))
    for i,r in enumerate(pool):
        r['label']=r['kind']+('-warp' if r.get('warp') else '');r['source']='screen.csv.gz';r['source_data_row']=i+1
    for fn in ['shelves.csv','bounded-search.csv','free-sos.csv']:
        for i,r in enumerate(read(fn)):
            r['source']=fn;r['source_data_row']=i+1
            if r.get('feasible','True')!='True':continue
            r['label']=r.get('policy') or ('two-shelf' if fn=='shelves.csv' else 'bounded-shelf')
            r['n']=int(r.get('order',0)) or int(r['n'])+int(r['m'])
            pool.append(r)
    from stability import policies
    for label,fs,b,s in policies(False):
        if not len(s):continue
        val=metrics(s,fs,8192)
        pool.append(dict(label=label+'-'+str(b),fs=fs,n=sum(1+int(v[1]!=0 or v[3]!=0) for v in s),
                 source='historical-controls',source_data_row=f'{label}/{fs}/{b}',**val))
    numeric=['peak','audio_gain','total_gain','g40000','fs','n','p0_20000','p20000_30000','p30000_40000','p40000_50000','p50000_60000','p60000_80000','p80000_160000']
    for r in pool:
        for k in numeric:r[k]=float(r[k])
    out=[];cost=[]
    for fs in RATES:
        for ceiling in [0,-3,-6,-12,-20]:
            feasible=[r for r in pool if r['fs']==fs and r['g40000']<=ceiling]
            for cap in CAPS:
                ok=[r for r in feasible if r['peak']<=cap]
                if not ok:continue
                r=min(ok,key=lambda r:r['audio_gain'])
                for b in [24,32]:
                    a=40000/fs;g=a;u=1-2*a
                    lower=(-a*r['audio_gain']-g*ceiling)/u
                    high=float(r[f'p160000_{fs//2}'])
                    ultra=sum(10**(r[k]/10) for k in ['p40000_50000','p50000_60000','p60000_80000','p80000_160000'])+10**(high/10)
                    out.append(dict(fs=fs,bits=b,guard_ceiling=ceiling,cap=cap,order=r['n'],winner=r['label'],predicted_dbfs=flat(fs,b)+r['audio_gain'],
                        source=r['source'],source_data_row=r['source_data_row'],peak=r['peak'],guard=r['g40000'],total_dbfs=-20*b*np.log10(2)+r['total_gain'],ultra_dbfs=-20*b*np.log10(2)+db(ultra),
                        jensen_min_ultra_dbfs=-20*b*np.log10(2)+db(u)+lower,jensen_min_peak=lower))
            for b in [24,32]:
                for t in [-280,-300,-330,-360,-400,-420,-450,-480,-500,-520,-550,-600,-700]:
                    ok=[r for r in feasible if flat(fs,b)+r['audio_gain']<=t]
                    for obj in ['total_gain','peak','n']:
                        if not ok:continue
                        r=min(ok,key=lambda r:(r[obj],r['peak'],r['n']))
                        cost.append(dict(fs=fs,bits=b,target=t,ceiling=ceiling,objective=obj,order=r['n'],winner=r['label'],
                            source=r['source'],source_data_row=r['source_data_row'],predicted_dbfs=flat(fs,b)+r['audio_gain'],peak=r['peak'],total_dbfs=-20*b*np.log10(2)+r['total_gain'],guard=r['g40000']))
    save('combined-frontier.csv',out);save('combined-cost.csv',cost)
    return out
def main():
    rows=combined();fig,ax=plt.subplots(2,2,figsize=(11,7),sharex=True,layout='constrained')
    for a,fs in zip(ax.flat,RATES):
        for ceiling in [0,-6,-12,-20]:
            z=[r for r in rows if r['fs']==fs and r['bits']==32 and r['guard_ceiling']==ceiling]
            a.plot([r['cap'] for r in z],[r['predicted_dbfs'] for r in z],'.-',label=f'{ceiling} dB guard')
        a.set(title=f'{fs/1000:g} kHz · 32 significant bits',ylabel='Predicted DC–20 kHz RMS (dBFS)',xlabel='Peak gain ceiling (dB)')
        a.grid(alpha=.25)
    ax[0,0].legend(fontsize=8);fig.savefig(P/'gain-frontier.png',dpi=150);plt.close(fig)
    from stability import policies
    from free_qual import selected
    entries=list(policies(True))+list(selected())
    names=['compact','lowgain','deep','free18n32','free18n48']
    fig,axes=plt.subplots(2,len(names),figsize=(14,5.8),layout='constrained')
    for j,name in enumerate(names):
        s=next((s for n,f,b,s in entries if (n,f,b)==(name,768000,32)),None)
        if s is None:continue
        for ax,zoom in zip(axes[:,j],[False,True]):
            t=np.linspace(0,2*np.pi,601);ax.plot(np.cos(t),np.sin(t),color='#bbb',lw=.8)
            for k,marker,col,lab in [(0,'o','#11756c','zero'),(2,'x','#ae4d1b','pole')]:
                zz=np.concatenate([np.roots([1,*r[k:k+2]]) for r in s]);zz=zz[abs(zz)>1e-12]
                ax.scatter(zz.real,zz.imag,s=22,marker=marker,c='none' if k==0 else col,edgecolors=col if k==0 else None,label=lab)
            ax.set_aspect('equal');ax.set_xlim((.76,1.015) if zoom else (-1.1,1.1));ax.set_ylim((-.26,.26) if zoom else (-1.1,1.1));ax.grid(alpha=.2)
        axes[0,j].set_title(name)
    axes[0,0].legend(fontsize=8);axes[0,0].set_ylabel('Imaginary');axes[1,0].set_ylabel('Near z = 1');fig.savefig(P/'poles-zeros.png',dpi=160);plt.close(fig)
    rs=read('reference-runtime.csv');fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained')
    for name in ['shelf18','shelf24','shelf36']:
        for mode,style in [('split','-'),('double-double','--')]:
            z=[r for r in rs if (r['policy'],r['mode'],r['fs'],r['bits'])==(name,mode,'768000','32')]
            ax.plot([int(r['n']) for r in z],[float(r['stationary_dbfs']) for r in z],style,marker='o',label=f"{name[5:]} dB · {mode}")
    ax.set_xscale('log',base=2);ax.set(xlabel='Samples per high-precision transform',ylabel='Stationary DC–20 kHz RMS (dBFS)',title='Window leakage and arithmetic separate as record length increases');ax.grid(alpha=.25);ax.legend(fontsize=8,ncols=2);fig.savefig(P/'precision-frontier.png',dpi=150);plt.close(fig)
if __name__=='__main__':main()
