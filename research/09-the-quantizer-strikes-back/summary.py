"""Compile operating points and plots directly from measured trials."""
from measure import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def matches(rows,**kwargs):return [r for r in rows if all(str(v)==r[k] for k,v in kwargs.items())]
def main():
    raw=read('runtime.csv');mus=read('music.csv');verified=read('verification.csv');cost=read('bench-m1.csv');rows=[]
    for p in finalists():
        key=dict(fs=p['fs'],bits=p['bits'],policy=p['policy'])
        v=matches(verified,**key)[0]
        series=matches(raw,**key,shape='multitone',method='split')
        a=np.array([float(t['audible']) for t in series])
        sample=series[0];m=matches(mus,**key,method='split');cycle=matches(cost,fs=p['fs'],bits=p['bits'],order=p['n'],mode=4,block=2048,paced=0) if p['policy']=='target' else []
        rows.append(dict(**key,order=p['n'],family=p['kind'],unshaped_dbfs=flat(p['fs'],p['bits']),**{k:v[k] for k in ('quad_dbfs','guard_bound_db','peak_bound_db','total_gain','rail_pad_lsb','pad_db')},
            seeds=len(a),mean_measured_dbfs=db(np.mean(10**(a/10))),seed_min=a.min(),seed_max=a.max(),seed_sd=a.std(ddof=1),
            **{k:sample[k] for k in ('guard','40_80','80_160','160_nyq','total','max_audio_psd','max_ultra_psd','ultra_peak_hz','instantaneous_peak','fb_lsb','state_lsb')},
            music_excerpts=len(m),music_min=min([float(t['audible']) for t in m],default=None),music_max=max([float(t['audible']) for t in m],default=None),
            m1_hot_pct=cycle[0]['cpu_pct'] if cycle else None))
    save('operating-points.csv',rows)
    plt.rcParams.update({'figure.dpi':150,'axes.spines.top':False,'axes.spines.right':False,'font.size':9})
    fig,axs=plt.subplots(1,2,figsize=(10,4),sharey=True,layout='constrained');front=read('frontier.csv')
    for b,ax in zip([24,32],axs):
        for fs in rates:
            r=matches(front,bits=b,fs=fs,guard=40000)
            ax.plot([int(x['cap']) for x in r if x['cap']!='1000'],[float(x['predicted']) for x in r if x['cap']!='1000'],'o-',ms=3,label=f'{fs/1000:g} kHz')
        ax.axhline(-330,ls=':',color='black');ax.set_title(f'{b} significant bits');ax.set_xlabel('Allowed peak noise gain (dB)');ax.grid(alpha=.2)
    axs[0].set_ylabel('Predicted DC–20 kHz RMS (dBFS)');axs[0].legend(fontsize=7);fig.savefig(D/'frontier.png');plt.close(fig)
    fig,axs=plt.subplots(2,1,figsize=(9,6),layout='constrained')
    for b,ax in zip([24,32],axs):
        p=next(v for v in getchoices() if v['fs']==768000 and v['bits']==b)
        x=stimulus('multitone',2**19,768000,b)
        for name,q in [('Unshaped TPDF',Quant([],b)),('Split FP64',Quant(p['sos'],b))]:
            h,l=residual(x,q.process(x)[0],b);f,P=psd(h,l,768000);ax.plot(f/1000,db(P),linewidth=.6,label=name)
        ax.axvspan(0,20,color='#137243',alpha=.08);ax.axvline(40,color='#555555',ls=':');ax.set_xscale('symlog',linthresh=20);ax.set_xticks([0,10,20,40,80,160,384],labels=['0','10','20','40','80','160','384']);ax.set_xlim(0,384);ax.set_ylabel('dBFS/Hz');ax.set_title(f'{b}-bit output at 768 kHz');ax.legend();ax.grid(alpha=.2)
    axs[-1].set_xlabel('Frequency (kHz)');fig.savefig(D/'noise-density.png');plt.close(fig)
if __name__=='__main__':main()
