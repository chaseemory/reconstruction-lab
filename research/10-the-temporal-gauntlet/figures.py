"""Render spectral, distribution, conditioning, echo, and bandwidth comparisons."""
from paths import D
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_trapezoid
P=D/'figures';P.mkdir(exist_ok=True)
def read(name):return list(csv.DictReader((D/(name+'.csv')).open()))
def match(rows,**kw):return [r for r in rows if all(r[k]==str(v) for k,v in kw.items())]
def db(x):return 20*np.log10(np.maximum(x,1e-300))
def output(fig,name):
    fig.savefig(P/(name+'.png'),dpi=150,bbox_inches='tight');plt.close(fig)
N=['standard','nearest','flat','retune360','lowgain','compact','reach14','free12n32','ensemble31','ensemble420','deep','reach400R','reach400','matchedReach','free18n32','free18n48','free18n48guard12']
short=['Standard','Nearest','Flat TPDF','Retuned 360','Lower gain','Compact','Reach 14','Direct 31 / 12','Ensemble 31','Ensemble 420','Historical deep','Reach 400R','Reach 400','Matched Reach','Direct 31 / 18','Direct 48','Direct 48 / −12 guard']
styles=dict(zip(N,plt.colormaps['tab20'](np.linspace(0,1,len(N)))))
def plots():
    W=read('waveform-summary');T=read('timing-summary')
    views=['full','audio','protected-audio','source','protected-source','interior-audio','lp55']
    labels=['Full','20k literal','20k protected','Source literal','Source protected','20k soft edge','55k LP']
    def take(r):return match(r,rate=768000,bits=32,cohort='historical',stage='total')
    fig,axes=plt.subplots(1,4,figsize=(16,7.8),layout='constrained')
    for ax,feat,title in zip(axes,[None,'rise0','peak','slope'],['Waveform RMS · dBFS','Rising zero · dB Ts','Crest · dB Ts','Maximum slope · dB Ts']):
        rr=take(W) if feat is None else match(take(T),feature=feat)
        vals={(r['design'],r['view']):float(r['equal_case_rms_dbfs']) if feat is None else db(float(r['rms_Ts'])) for r in rr}
        z=np.array([[vals.get((n,v),np.nan) for v in views] for n in N]);im=ax.imshow(z,aspect='auto',cmap='viridis',vmin=-340,vmax=-60)
        ax.set_xticks(range(len(views)),labels,rotation=68,ha='right');ax.set_yticks(range(len(N)),short if ax is axes[0] else []);ax.set_title(title,fontsize=10)
    fig.colorbar(im,ax=axes,shrink=.6,label='Relative amplitude or normalized displacement (dB)')
    fig.suptitle('One delivered stream, different reconstruction bandwidths · 48 kHz, 32-bit')
    output(fig,'bandwidth')
    fig,ax=plt.subplots(2,3,figsize=(14,10),layout='constrained')
    for row,view in enumerate(('full','protected-audio')):
        for col,feat in enumerate(('rise0','peak','slope')):
            a=ax[row,col];rr={r['design']:r for r in match(take(T),view=view,feature=feat)}
            for j,n in enumerate(N):
                if n not in rr:continue
                r=rr[n];v=np.array([float(r[k]) for k in ('median_abs_s','p95_s','p99_s','worst_abs_s')])*1e12
                a.plot(v[[0,3]],[j,j],color=styles[n],lw=1);a.scatter(v,[j]*4,c=[styles[n]],s=[23,12,8,3])
            a.set_xscale('log');a.invert_yaxis();a.set_yticks(range(len(N)),short if col==0 else []);a.set_xlabel('absolute displacement (ps)');a.set_title(f'{view} · {feat}');a.grid(axis='x',alpha=.2)
    fig.suptitle('Delivered timing distributions · median, P95, P99 and observed maximum')
    output(fig,'distributions')
    S=np.load(D/'density.npz');f=S['f768000'];colors=styles
    for group,sel in enumerate(([n for n in N if n not in ('standard','nearest')][:8],[n for n in N if n not in ('standard','nearest')][8:])):
        fig,ax=plt.subplots(2,2,figsize=(11,7),layout='constrained')
        for n in sel:
            tag='768000_32_'+n;p=S['predicted_'+tag];measured=S['measured_'+tag];c=colors[n];lab=short[N.index(n)]
            ax[0,0].plot(f/1e3,10*np.log10(np.maximum(p,1e-70)*384000/2**-64),c=c,label=lab)
            ax[0,1].plot(f/1e3,10*np.log10(np.maximum(measured,1e-70)),c=c,lw=.7)
            for a,j in zip(ax[1],(0,2)):
                power=cumulative_trapezoid(p*(2*np.pi*f/48000)**(2*j),f)
                a.plot(f[1:]/1e3,10*np.log10(np.maximum(power,1e-65)),color=c)
        for a in ax.ravel():a.set_xlim(0,384);a.set_xlabel('frequency (kHz)');a.grid(alpha=.18)
        ax[0,0].set_ylim(-360,30);ax[0,0].set_ylabel('NTF gain (dB)');ax[0,0].legend(fontsize=7,ncol=2)
        ax[0,1].set_ylim(-560,-205);ax[0,1].set_ylabel('measured density (dBFS/Hz)')
        ax[1,0].set_ylabel('cumulative M0 (dBFS)');ax[1,1].set_ylabel('cumulative normalized M4 (dB)')
        output(fig,'spectra-'+str(group+1))
    fig,axes=plt.subplots(1,3,figsize=(13,4.6),layout='constrained')
    rr=read('prediction-check')
    for ax,feat in zip(axes,('rise0','peak','slope')):
        for r in match(rr,rate=768000,bits=32,view='full',cohort='holdout',feature=feat):
            n=r['design'];ax.scatter(db(float(r['normalized_predicted_rms'])),db(float(r['normalized_observed_rms'])),color=colors[n])
        lo,hi=ax.get_xlim();ax.plot([lo,hi],[lo,hi],'k:',lw=1);ax.set_title(feat);ax.set_xlabel('predicted derivative RMS (dB)');ax.set_ylabel('conditioning × timing RMS (dB)');ax.grid(alpha=.25)
    output(fig,'moments')
    fig,axes=plt.subplots(1,3,figsize=(13,4),layout='constrained')
    D1=read('stimulus-summary')
    for n in ('standard','flat','retune360','deep','reach400R','free18n48'):
        a=match(D1,fs=768000,bits=32,view='full',design=n);z=[r for r in a if float(r['crest_rms_s'])>0]
        y=[float(r['crest_rms_s'])*1e12 for r in z]
        axes[0].scatter([float(r['actual_hz'])/1000 for r in z],y,s=9,alpha=.5,c=[colors[n]],label=short[N.index(n)])
        axes[1].scatter([float(r['median_curvature']) for r in z],y,s=9,alpha=.5,c=[colors[n]])
    axes[0].set_xlabel('highest occupied frequency (kHz)');axes[0].legend(fontsize=7);axes[1].set_xscale('log');axes[1].set_xlabel('absolute curvature (FS/input frame²)')
    for a in axes[:2]:a.set_yscale('log');a.set_ylabel('crest RMS (ps)')
    for sh in ('background-5000','hold3-1000'):
        d=np.load(D/'cases'/(sh+'-768000.npz'));k=d['keys'];t=d['timing'];m=(k[:,1]==24)&(k[:,4]==0)
        x=abs(t[m,0,1])*1e12;y=abs(t[m,0,0])*1e12;axes[2].scatter(x,y,s=5,alpha=.3,label=sh)
    axes[2].set(xscale='log',yscale='log',xlabel='first-order crest prediction (ps)',ylabel='solved crest displacement (ps)');axes[2].legend(fontsize=7)
    lo,hi=axes[2].get_xlim();axes[2].plot([lo,hi],[lo,hi],'k:',lw=1)
    output(fig,'conditioning')
    fig,axes=plt.subplots(1,3,figsize=(13,4.5),layout='constrained')
    out=np.load(D/'coherent-envelope.npz')
    for n in ('standard','flat','retune360','deep','reach400R','free18n48'):
        for a,v in zip(axes[:2],('full','protected-audio')):
            z=out[n+'_'+v];a.plot((np.arange(len(z[0]))*8+4-771)/.768,db(z[0]),color=colors[n],lw=1,label=short[N.index(n)])
            a.set(xlabel='time from crest (µs)',ylabel='individual-stream RMS (dBFS)',title=v)
    axes[0].legend(fontsize=7)
    pred=read('predictions');rt=match(take(T),view='full',feature='slope')
    for r in rt:
        n=r['design'];m=match(pred,fs=768000,bits=32,view='audio',name=n)
        if m:
            x=float(m[0]['dbfs']);y=float(r['rms_s'])*1e9;axes[2].scatter(x,y,color=colors[n])
            if n in ('flat','retune360','free18n48','deep'):axes[2].annotate(short[N.index(n)],(x,y),fontsize=7)
    axes[2].set(xlabel='stationary audible quantization (dBFS)',ylabel='full-band maximum-slope RMS (ns)',yscale='log',title='Competing objectives')
    output(fig,'echo-frontier')
if __name__=='__main__':plots()
