from filters import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
colors={'sharp-L':'#a52e27','sharp-M':'#dc7248','slow-L':'#235497','slow-M':'#498bb4','sharp-K':'#39804d','precise-L':'#8b4da0','SoX':'#526064','Standard':'#131418'}
def lines(ax,x,y,k,**opts):
    ax.plot(x,y,label=k,color=colors[k],ls='--' if k.endswith('-M') else '-',lw=1.25,**opts)
def make(rows,cols,title,size):
    fig,axs=plt.subplots(rows,cols,figsize=size,layout='constrained');fig.suptitle(title)
    return fig,np.ravel(axs)
def finish(fig,ax,name):
    for a in ax:a.grid(alpha=.17)
    handles,labels=ax[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside lower center',ncol=4,frameon=False,fontsize=8)
    fig.savefig(D/(name+'.png'),dpi=155);plt.close(fig)
def main():
    rows=read('frequency-curves.csv')
    fig,ax=make(2,2,'Digital filter response at 48 kHz input',(11,7))
    for k in colors:
        r=[v for v in rows if v['name']==k];x=np.array([float(v['fin'])*48 for v in r])
        for a,field in zip(ax,['gain_db','phase_rad','amp_error_db','image_db']):
            y=np.array([float(v[field]) for v in r]);lines(a,x,y,k)
    for a,title,ylim in zip(ax,['Transition, desired component (dB)','Phase after bulk-delay removal (radians)','Absolute gain error (dB relative to unity)','Largest native image (dB)'],[(-55,1),None,(-355,10),(-355,10)]):
        a.set(title=title,xlabel='Input frequency (kHz)')
        if ylim:a.set_ylim(*ylim)
    ax[0].set_xlim(17,24);finish(fig,ax,'frequency')
    fig,ax=make(1,2,'Conventional design detail at 48 kHz input',(11,4.7))
    for k in colors:
        if k in ('Standard','SoX'):continue
        r=[v for v in rows if v['name']==k];x=np.array([float(v['fin'])*48 for v in r])
        lines(ax[0],x,[float(v['amp_error_db']) for v in r],k)
        bulk=float(next(v['bulk_frames'] for v in read('filters.csv') if v['name']==k))
        lines(ax[1],x,[float(v['gd_frames'])-bulk for v in r],k)
    ax[0].set(xlim=(12,24),ylim=(-165,3),xlabel='Input frequency (kHz)',ylabel='Absolute gain error (dB relative to unity)')
    ax[1].set(xlim=(0,22),ylim=(-.5,10),xlabel='Input frequency (kHz)',ylabel='Group delay relative to DC (source frames)')
    finish(fig,ax,'conventional')
    fig,ax=make(2,2,'Impulse, pre/post-echo and an asymmetric 20 kHz transient',(11,7))
    traces=dict(np.load(D/'echo-traces.npz'));plots={}
    archived=dict(np.load(D/'analytical-trace.npz')) if (D/'analytical-trace.npz').exists() else {}
    for k,m in banks().items():
        t=(np.arange(len(m.h))-m.delay)/m.f/48000*1e6
        lines(ax[0],t,m.h,k)
        e=traces[k+'common'];t=(np.arange(len(e))-len(e)//2)/768000*1e6
        lines(ax[1],t,db(np.maximum(abs(e),1e-21)),k)
        path=W/f'trace-{k}.npz'
        if path.exists():
            with np.load(path) as z:
                y=z['y'];e=z['e'];ideal=z['ideal'];source=z['input']
            x=(np.arange(len(y))/16-len(y)/32-44/256)/48000*1e6
        else:
            x=archived['t_us'];ideal=archived['ideal'];source=archived['input']
            e=archived[k];y=ideal+e
        lines(ax[2],x,y,k);lines(ax[3],x,db(np.maximum(abs(e),1e-21)),k)
        plots[k]=e
        if k=='Standard':
            ax[2].plot(x,ideal,':',lw=2,color='black',label='analytic')
            ax[2].scatter(x[::16],source,s=14,color='black',zorder=5)
            plots.update(t_us=x,ideal=ideal,input=source)
    np.savez_compressed(D/'analytical-trace.npz',**plots)
    for a,tit,xlim,ylim in zip(ax,['Impulse around bulk delay','14 kHz projected pulse residual (dB)','Output and original samples (FS)','Waveform residual (dBFS)'],[(-240,240),(-700,700),(-150,150),(-150,150)],[None,(-380,-40),None,(-360,4)]):
        a.set(title=tit,xlabel='Time (µs)',xlim=xlim)
        if ylim:a.set_ylim(ylim)
    finish(fig,ax,'time')
    fr=read('transient-summary.csv');fig,ax=make(1,3,'Timing displacement across 20 kHz transients',(12,4.8))
    for a,metric,title in zip(ax,['peak_s','zero_s','slope_s'],['Crest','Zero crossing','Maximum slope']):
        for k in colors:
            r=next(v for v in fr if v['name']==k and v['metric']==metric and v['cohort']=='edge20000')
            v=np.array([float(r[s]) for s in ('median','p95','p99','worst')])
            lines(a,range(4),db(v*48000),k,marker='.')
        a.set(title=title,xticks=range(4),xticklabels=['Median','P95','P99','Max'],ylabel='dB relative to input period')
    finish(fig,ax,'timing')
    fig,ax=make(2,2,'Recorded music and delivered PCM',(11,7))
    music=read('music.csv');psd=np.load(D/'music-psd.npz')['psd']
    assert len(psd)==len(music)
    d=read('analytical-pcm-bins.csv')
    for k in colors:
        for a,mode in zip(ax[:2],['original','20k']):
            # Compare native 44.1 kHz spectra on identical physical bins.
            q=[j for j,r in enumerate(music) if r['name']==k and r['mode']==mode and r['fs']=='44100']
            p=psd[q].mean(axis=0);hz=np.fft.rfftfreq(8192,1/(44100*16))
            lines(a,hz[1:]/1000,10*np.log10(np.maximum(p[1:],1e-45)),k);a.set(xscale='log',xlim=(.2,350),ylim=(-400,-25),xlabel='Frequency (kHz)',ylabel='dBFS²/Hz',title=mode+' music residual PSD')
        for a,bit in zip(ax[2:],['24','32']):
            g=[r for r in d if r['name']==k and r['cohort']=='20000Hz' and r['bits']==bit and r['reference']=='Standard']
            n=sum(int(r['count']) for r in g);p=np.zeros(34)
            for r in g:p[abs(int(r['signed_bin']))]+=int(r['count'])/n
            lines(a,np.arange(len(p)),np.where(p>0,p,np.nan),k,marker='.')
            a.set(title=bit+'-bit PCM, 20 kHz analytical signals',xlabel='Absolute difference bin (0 = identical, 1 = one LSB)',ylabel='Fraction of all codes',yscale='log',ylim=(1e-6,1.3))
    finish(fig,ax,'music-pcm')
if __name__=='__main__':main()
