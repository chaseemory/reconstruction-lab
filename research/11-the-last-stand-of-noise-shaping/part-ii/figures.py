"""Matched profile overlays and distribution figures from the frozen evidence."""
from four import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.integrate import cumulative_trapezoid
from itertools import combinations
COL={'Standard':'#827d77','TPDF':'#202831','Gentle':'#16765e','Deep':'#385eb0','Rontist':'#ba5327'}
ALL=('Standard',*PROFILES)
def pick(rows,**kw):
    return [r for r in rows if all(str(v)==r[k] for k,v in kw.items())]
def read(name):return table(HERE/(name+'.csv'))
def A(rows,key):return np.array([float(r[key]) for r in rows])
def fig(rows,cols,title):
    f,a=plt.subplots(rows,cols,squeeze=False,layout='constrained',figsize=(cols*4.35,max(3.3,rows*3.35)));f.suptitle(title);return f,a
def finish(fig,name,legend=True):
    for a in fig.axes:a.grid(alpha=.17)
    if legend:fig.axes[0].legend(fontsize=8,loc='best')
    fig.savefig(HERE/'figures'/(name+'.png'),dpi=150);plt.close(fig)
def line(ax,x,y,name,**kw):ax.plot(x,y,label=name,color=COL[name],**kw)
def main():
    spectra=np.load(HERE/'ntf.npz');tim=read('timing');w=read('waveform');attr=read('attribution');per=read('per-stimulus');S=read('spectral')
    for fs in RATES:
        f=spectra[str(fs)];src=fs/32
        g,ax=fig(2,3,f'Effective stored noise transfer · {fs/1000:g} kHz')
        h,bx=fig(2,3,f'Cumulative residual and derivative power · {fs/1000:g} kHz')
        for i,bit in enumerate((24,32)):
            for name in PROFILES:
                p=spectra[f'{fs}_{bit}_{name}']
                for j,(lo,hi) in enumerate([(0,fs/2000),(0,20),(17,90)]):
                    a=ax[i,j];line(a,f/1000,db(p),name);a.set(xlim=(lo,hi),xlabel='Frequency (kHz)',ylabel='NTF gain (dB)',title=f'{bit} bits · '+('Full band','Audible band','Source edge')[j]);a.axvline(src/1000,ls=':',color='gray',lw=.65)
                for j in range(3):
                    v=cumulative_trapezoid(p*(1+2*j)*(2*f/fs)**(2*j),2*f/fs,initial=0)
                    line(bx[i,j],f[1:]/1000,db(v[1:]),name);bx[i,j].set(xlabel='Frequency (kHz)',ylabel='dB vs total flat moment',ylim=(-60,15),title=f'{bit} bits · M{2*j}')
        finish(g,f'ntf-{fs}');finish(h,f'cumulative-{fs}')
    fs=768000;fr=spectra[str(fs)]
    h,ax=fig(2,2,'Actual delivered noise · solid measured densities, dashed stored-bank predictions')
    for i,b in enumerate((24,32)):
        q=np.load(HERE/'stream-results'/f'{fs}-{b}'/'density.npz');f=q['frequency']
        for name in PROFILES:
            for j,xlim in enumerate([(0,fs/2000),(0,65)]):
                a=ax[i,j];line(a,f/1000,db(q['multitone_'+name]),name,lw=1);a.plot(fr/1000,db(spectra[f'{fs}_{b}_{name}']*2.**(-2*b)/(fs/2)),ls='--',lw=.85,c=COL[name])
                a.set(xlim=xlim,ylim=(-450,-170) if b==32 else (-450,-120),xlabel='Frequency (kHz)',ylabel='dBFS/Hz',title=f'{b} significant bits')
    finish(h,'density')
    h,ax=fig(2,2,'Absolute band noise and full-band moment penalties · 768 kHz')
    for i,b in enumerate((24,32)):
        bands=['audio','source','20-30k','30-40k','40-50k','50-60k','60-80k','80-160k','160-384k']
        for name in PROFILES:
            rows=pick(S,fs=fs,bits=b,profile=name)
            line(ax[i,0],range(len(bands)),[float(pick(rows,band=v,moment=0)[0]['power_dbfs']) for v in bands],name,marker='o',ms=3)
            line(ax[i,1],[0,2,4],[float(pick(rows,band='full',moment=j)[0]['penalty_db']) for j in (0,2,4)],name,marker='o')
        ax[i,0].set_xticks(range(len(bands)),[v.replace('k','') for v in bands],rotation=32,ha='right');ax[i,0].set(ylabel='Integrated dBFS',title=f'{b} bits · physical bands (kHz)')
        ax[i,1].set(xticks=[0,2,4],xlabel='Moment order',ylabel='Power penalty vs TPDF (dB)',title=f'{b} bits · full band')
    finish(h,'bands-moments')
    for view in ('full','protected-audio','protected-source','lp40','lp55','lp120'):
        g,ax=fig(2,3,f'{view} · complete 768 kHz schedule · common valid features')
        for i,b in enumerate((24,32)):
            for j,feat in enumerate(('rise0','peak','slope')):
                a=ax[i,j]
                for idx,name in enumerate(ALL):
                    r=pick(tim,fs=fs,bits=b,view=view,cohort='all',feature=feat,population='common',stage='total',profile=name)[0]
                    x=np.array([float(r[k]) for k in ('median_s','p95_s','p99_s','p999_s')]);a.plot(x,[idx]*4,c=COL[name],lw=1)
                    a.scatter(x,[idx]*4,c=COL[name],s=[28,15,9,4])
                a.set(xscale='log',xlabel='Absolute timing error (seconds)',title=f'{b} bits · '+{'rise0':'rising crossing','peak':'crest','slope':'maximum slope'}[feat],yticks=range(5));a.set_yticklabels(ALL if j==0 else []);a.invert_yaxis()
        g.supxlabel('Points, largest to smallest: median, P95, P99 and P99.9. All five series use the same valid roots.')
        finish(g,'timing-'+view,False)
    h,ax=fig(2,2,'Where quantization changes Standard’s reconstruction · 768 kHz, 32 bits')
    for i,cohort in enumerate(('historical','all')):
        bw=('full','audio','source','protected-audio','protected-source','lp40','lp55','lp120')
        for name in ALL:
            a=pick(w,fs=fs,bits=32,cohort=cohort,profile=name);line(ax[i,0],range(len(bw)),[20*np.log10(float(pick(a,view=v)[0]['total_rms'])) for v in bw],name,marker='o',ms=3)
        ax[i,0].set_xticks(range(len(bw)),bw,rotation=30,ha='right');ax[i,0].set(ylabel='Total waveform RMS (dBFS)',title=cohort)
        for name in PROFILES:
            a=pick(attr,fs=fs,bits=32,cohort=cohort,profile=name,feature='peak');line(ax[i,1],range(len(bw)),[20*np.log10(float(pick(a,view=v)[0]['total_over_interp'])) for v in bw],name,marker='o',ms=3)
        ax[i,1].set_xticks(range(len(bw)),bw,rotation=30,ha='right');ax[i,1].set(ylabel='Crest RMS vs Standard (dB)',title=cohort)
    finish(h,'preservation')
    h,ax=fig(2,3,'Stimulus dependence · full band · 768 kHz, 32 bits')
    for j,feat in enumerate(('rise0','peak','slope')):
        for name in PROFILES:
            a=pick(per,fs=fs,bits=32,profile=name,view='full',feature=feat)
            ax[0,j].scatter(A(a,'occupied_hz')/1000,20*np.log10(A(a,'total_s')/np.maximum(A(a,'interp_s'),1e-100)),c=COL[name],s=9,alpha=.6,label=name)
            ax[1,j].scatter(A(a,'conditioning_inverse_rms'),A(a,'quant_s'),c=COL[name],s=9,alpha=.6,label=name)
        ax[0,j].set(title=feat,xlabel='Occupied input frequency (kHz)',ylabel='RMS vs Standard (dB)')
        ax[1,j].set(xscale='log',yscale='log',xlabel='Inverse local derivative (input-frame units)',ylabel='Incremental RMS shift (s)')
    finish(h,'stimulus-conditioning')
    h,ax=fig(2,3,'Independent timing predictions · held-out per-stimulus RMS · 768 kHz')
    for j,feat in enumerate(('rise0','peak','slope')):
        for i,k in enumerate(('stationary_prediction_s','local_prediction_s')):
            a=ax[i,j]
            for name in PROFILES:
                rows=[r for r in pick(per,fs=fs,profile=name,feature=feat) if r['shape'].startswith('hold') and r['view'] in ('full','protected-source','lp40')]
                a.scatter(A(rows,k),A(rows,'quant_s'),c=COL[name],s=10,alpha=.65,label=name)
            a.set(xscale='log',yscale='log',xlabel='Predicted RMS shift (s)',ylabel='Observed RMS shift (s)',title=feat+' · '+('spectral moments' if i==0 else 'local perturbation'))
            xlim=a.get_xlim();ylim=a.get_ylim();lim=(min(xlim[0],ylim[0]),max(xlim[1],ylim[1]));a.plot(lim,lim,':',c='grey',lw=.8);a.set(xlim=lim,ylim=lim)
    finish(h,'prediction')
    h,ax=fig(2,3,'Transient error around the pulse · 768 kHz, 32 bits · 32 independent draws')
    traces=np.load(HERE/'coherent-envelope.npz')
    for j,v in enumerate(('full','protected-audio','protected-source')):
        for i,st in enumerate(('individual-stream RMS','coherent mean')):
            for name in ALL:
                z=traces[name+'_'+v][i];line(ax[i,j],(np.arange(len(z))*8+4-771)/768,db(z*z),name,lw=.9)
            ax[i,j].set(title=v+' · '+st,xlabel='Time relative to crest (ms)',ylabel='Local RMS (dBFS)')
    finish(h,'echo')
    h,ax=fig(2,2,'Generic downstream models · 768 kHz, 32 bits')
    non=table(HERE/'stream-results/768000-32/nonlinear.csv');models=('full','lp40','lp55','lp120','protected-source')
    for j,feat in enumerate(('peak','slope')):
        for name in ALL:
            a=pick(tim,fs=fs,bits=32,cohort='historical',feature=feat,population='common',stage='total',profile=name)
            line(ax[0,j],range(len(models)),[float(pick(a,view=v)[0]['rms_s']) for v in models],name,marker='o',ms=3)
        ax[0,j].set_xticks(range(len(models)),models,rotation=18);ax[0,j].set(yscale='log',ylabel='Total RMS shift (s)',title=feat)
        for name in PROFILES:
            a=pick(non,profile=name,fixture='multitone',treatment=('absolute','equal-total')[j])
            line(ax[1,j],[0,1,2],[np.mean(A(a,k+'_dbfs')) for k in ('signal_noise','noise_noise_dc','noise_noise_ac')],name,marker='o',ms=3)
        ax[1,j].set_xticks([0,1,2],['signal × noise','noise × noise','AC only']);ax[1,j].set(ylabel='Audible-band power (dBFS)',title=('Actual residual amplitude','Equal broadband power')[j])
    finish(h,'downstream')
    h,ax=fig(2,3,'Differences between delivered PCM streams · 768 kHz, 32 bits · matched draws')
    z=np.load(HERE/'stream-results/768000-32/density.npz');f=z['frequency']
    for a,(first,second) in zip(ax.ravel(),combinations(PROFILES,2)):
        p=z[f'multitone_pair_{first}_{second}_shared'];a.plot(f/1000,db(p),c=COL[second],label='Full difference')
        a.plot(f/1000,db(np.maximum(p*weight_for('lp40',f,fs),1e-99)),c=COL[first],ls='--',label='After LP40')
        a.axvspan(0,20,color='grey',alpha=.08);a.axvline(24,c='grey',ls=':',lw=.7);a.set(xlabel='Frequency (kHz)',ylabel='dBFS/Hz',title=first+' / '+second)
    finish(h,'pairwise')
    h,ax=fig(2,2,'Native execution, numerical margins and switching · 768 kHz')
    cert=table(HERE/'implementation/rail-certificates.csv');bench=read('native-cost');sw=read('switch-windows')
    for j,b in enumerate((24,32)):
        for i,name in enumerate(PROFILES):
            a=pick(bench,profile=name,bits=b,fs=fs,mode=4);ax[0,0].scatter(i+j*.16,np.median(A(a,'cpu_pct')),marker=('o','x')[j],color=COL[name])
            a=pick(cert,profile=name,bits=b,fs=fs)[0];ax[0,1].scatter(i+j*.16,float(a['positive_codes']),marker=('o','x')[j],color=COL[name])
        for name in ('Gentle','Deep','Rontist'):
            a=pick(sw,source='TPDF',dest=name,bits=b,fs=fs,view='protected-source',policy='reset');line(ax[1,j],A(a,'window')*512/fs*1000,A(a,'ratio_db'),name)
        ax[1,j].set(xlabel='Time after switch (ms)',ylabel='dB vs warm destination power',title=f'TPDF → destination · {b} bits')
    for a in ax[0]:a.set_xticks(range(4),PROFILES)
    ax[0,0].set(ylabel='% of one M1 core',title='Stereo SIMD (circle 24-bit, cross 32-bit)');ax[0,1].set(ylabel='Positive rail reserve (codes)',title='Unclipped innovation bounds')
    ax[1,0].legend(fontsize=8);finish(h,'implementation',False)
def weight_for(v,f,fs):return abs(transfer(v,f,fs))**2
if __name__=='__main__':main()
