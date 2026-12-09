"""Publication figures from the archived spectra, frontiers and actual native measurements."""
from base import *
from verify_xi import imported
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from collections import defaultdict
C={'flat':'#30343b','feather':'#b9a432','gentle':'#937236','moderate':'#217e60','source2':'#468aab','bridge':'#8656a1','deep125':'#9c4580','hump2':'#ef864a','hump4':'#a13c21','one_strict':'#226bc0','one_relaxed':'#16336a','twopole':'#6879af','retune360':'#637375','deep':'#84888d','free18n48':'#a6a7a9'}
def match(table,**kwargs):
    return [r for r in table if all(str(r[k])==str(val) for k,val in kwargs.items())]
def arr(rows,k):return np.array([float(r[k]) for r in rows])
def fig(r,c,w,h):return plt.subplots(r,c,figsize=(w,h),layout='constrained',squeeze=False)
def save(f,name):
    for a in f.axes:a.grid(alpha=.17)
    f.savefig(D/'figures'/(name+'.png'),dpi=155);plt.close(f)
def main():
    R=rows('measured-response.csv');F=rows('frontier.csv');I=rows('ideal.csv')
    fs=768000;b=32
    for policy in ('source','audio'):
        ff,aa=fig(2,3,13,8)
        for ri,rate in enumerate(RATES):
            for j,objective_name in enumerate(('M0','M2','M4')):
                a=aa[ri,j]
                for shape,color in [('free','#bc592e'),('strict','#236b95')]:
                    sel=match(I,fs=rate,policy=policy,envelope=shape,objective_name=objective_name)
                    a.plot(arr(sel,'S'),db(arr(sel,'objective')),ls='--',c=color,label=f'{shape} ideal')
                    sel=match(F,fs=rate,policy=policy,envelope=shape,objective=objective_name)
                    a.plot(arr(sel,'target'),arr(sel,'cost_db'),c=color,label=f'{shape} finite')
                for name in ['flat','moderate','one_relaxed','deep125','hump2','hump4','retune360','deep','free18n48']:
                    r=match(R,fs=rate,bits=b,name=name)[0];a.scatter(float(r[policy]),float(r['J'+str(2*j)+'_db']),marker='x' if name in ('retune360','deep','free18n48') else 'o',s=18,c=C[name],clip_on=True)
                a.axhline(0,c='grey',lw=.6);a.set(xlim=(-2,155),xlabel=f'{policy}-band suppression (dB)',ylabel=f'J{2*j} penalty (dB)',title=f'{rate/1000:g} kHz · {objective_name}')
                if ri==0 and j==0:a.legend(fontsize=8)
        ff.suptitle('Minimum cost of suppressing '+policy+'-band noise · circles are measured-bank spectra, crosses historical')
        save(ff,'frontier-'+policy)
    ff,aa=fig(2,2,11,8)
    budget=rows('pooled-budgets.csv')
    for shape,color in [('free','#bc592e'),('strict','#236b95'),('relaxed','#4a896d'),('soft','#88729d')]:
        sel=match(budget,fs=fs,policy='source',envelope=shape)
        aa[0,0].plot(arr(sel,'budget_db'),arr(sel,'achieved'),'.-',c=color,label=shape)
        subset=match(F,fs=fs,policy='source',objective='M4',envelope=shape)
        aa[0,1].plot(arr(subset,'target'),arr(subset,'cost_db'),c=color,label=shape)
    for obj in ('M0','M2','M4','minimax'):
        sel=match(I,fs=fs,policy='source',envelope='strict',objective_name=obj)
        x=arr(sel,'S');y=db(arr(sel,'objective'));aa[1,0].plot((x[1:]+x[:-1])/2,np.diff(y)/np.diff(x),label=obj)
        aa[1,1].plot(x,10**(y/20),label=obj)
    aa[0,0].set(xlabel='cap on every moment (dB)',ylabel='best sampled source suppression (dB)');aa[0,1].set(xlabel='source suppression (dB)',ylabel='second-derivative penalty (dB)')
    aa[1,0].set(xlabel='source suppression (dB)',ylabel='marginal dB cost per dB');aa[1,1].set(xlabel='source suppression (dB)',ylabel='RMS ratio to flat, linear scale')
    for a in aa.ravel():a.legend(fontsize=8)
    save(ff,'budget-and-knee')
    s=dict((n,so) for n,so,*_ in imported(fs,32));f=np.linspace(0,fs/2,16385);u=f/(fs/2)
    ff,aa=fig(2,2,12,8)
    for name in ('flat','one_strict','one_relaxed','gentle','moderate','deep125','hump2','hump4'):
        P=abs(response(s[name],f,fs))**2
        for ax in aa[0]:ax.plot(f/1000,db(P),c=C[name],label=name)
        for j in range(2):aa[1,j].plot(f/1000,db(P)+10*np.log10(2**(-2*(24 if j==0 else 32))/(fs/2)),c=C[name])
    aa[0,0].set(xlim=(0,384),ylim=(-53,27),ylabel='NTF gain (dB)',title='Full output bandwidth');aa[0,1].set(xlim=(12,90),ylim=(-55,27),title='Source edge and near-ultrasonic energy')
    for j in range(2):aa[1,j].set(ylabel='one-sided dBFS/Hz',title=f'{24 if j==0 else 32} significant bits')
    for a in aa.ravel():a.set_xlabel('frequency (kHz)');a.axvline(24,ls=':',c='grey')
    aa[0,0].legend(ncol=2,fontsize=8)
    save(ff,'stored-responses')
    ff,aa=fig(2,3,14,7.7);spectra=np.load(D/'ideal-spectra.npz');fh=spectra['frequency']/1000
    for j,target in enumerate((0,20,60)):
        for shape,ls in [('free','-'),('strict','--')]:
            for obj,c in [('M2','#3886a2'),('M4','#ae4c36')]:
                P=spectra[f'{shape}_{obj}_{target}'];aa[0,j].plot(fh,db(P),ls,c=c,label=shape+' '+obj)
        aa[0,j].set(title=f'{target} dB source suppression',xlabel='frequency (kHz)',ylabel='ideal NTF gain (dB)',xlim=(0,384))
        for name in ('flat','one_relaxed','moderate','hump2','hump4','deep125'):
            P=abs(response(s[name],f,fs))**2;v=cumulative_trapezoid(P*(1+2*j)*u**(2*j),u,initial=0.)
            aa[1,j].plot(f[1:]/1e3,db(v[1:]),color=C[name],label=name)
        aa[1,j].set(title=f'Cumulative J{2*j}',xlabel='frequency (kHz)',ylabel='power relative to complete flat moment (dB)',ylim=(-45,13))
    aa[0,0].legend(fontsize=8);aa[1,0].legend(fontsize=8);save(ff,'hump-and-moments')
    ff,aa=fig(2,2,11,8)
    for pol,c in [('audio','#999'),('source','#226bc0'),('joint','#af7137'),('smooth','#238064')]:
        sel=match(F,fs=fs,policy=pol,envelope='strict',objective='minimax')
        aa[0,0].plot(arr(sel,'audio'),arr(sel,'cost_db'),c=c,label=pol);aa[0,1].plot(arr(sel,'audio'),arr(sel,'source'),c=c,label=pol)
    for name in ('flat','one_relaxed','moderate','hump2','hump4','deep125','retune360','free18n48'):
        r=match(R,fs=fs,bits=b,name=name)[0];vals=[float(r[k]) for k in ('J2','lp120_J2','lp55_J2','lp40_J2','protected-source_J2')]
        aa[1,0].plot(range(5),db(vals),'.-',color=C[name],label=name)
        r=match(rows('nonlinear.csv'),fs=fs,bits=b,name=name,treatment='absolute')
        if r:aa[1,1].scatter(float(r[0]['signal_noise']),float(r[0]['noise_noise_ac']),c=C[name],label=name)
    aa[0,0].set(xlabel='audible suppression (dB)',ylabel='worst normalized moment (dB)');aa[0,1].set(xlabel='audible suppression (dB)',ylabel='source suppression (dB)')
    aa[1,0].set_xticks(range(5),['full','LP120','LP55','LP40','source']);aa[1,0].set_ylabel('first-derivative power vs matched flat (dB)')
    aa[1,1].set(xlabel='modeled signal × noise (dBFS)',ylabel='modeled noise × noise AC (dBFS)')
    for a in aa.ravel():a.legend(fontsize=7)
    save(ff,'protected-and-downstream')
    T=rows('timing.csv');pred=rows('moment-predictions.csv');cost=rows('m1-cost.csv')
    ff,aa=fig(2,3,14,8);names=['flat','gentle','feather','one_strict','one_relaxed','twopole','moderate','source2','hump2','hump4','bridge','deep125','retune360','deep','free18n48']
    for j,feat in enumerate(('rise0','peak','slope')):
        for vi,view in enumerate(('full','protected-source')):
            a=aa[vi,j];tr=match(T,fs=fs,bits=b,cohort='historical',view=view,population='common',stage='total',feature=feat)
            for i,name in enumerate(names):
                r=match(tr,name=name)[0];val=np.array([float(r[k]) for k in ('median_s','p95_s','p99_s')])*1e12
                a.plot(val[[0,2]],[i,i],c=C[name],lw=1);a.scatter(val,[i]*3,s=[19,10,4],c=C[name])
            a.set_xscale('log');a.set_yticks(range(len(names)),names if j==0 else []);a.invert_yaxis();a.set(xlabel='absolute shift (ps), median / P95 / P99',title=f'{view} · {feat}')
    save(ff,'gauntlet')
    ff,aa=fig(1,3,13,4.7)
    for r in match(pred,fs=fs,bits=32,cohort='holdout',view='full'):
        name=r['name']
        if name not in C:continue
        marker={'rise0':'o','peak':'s','slope':'^'}[r['feature']]
        aa[0,0].scatter(float(r['predicted_s'])*1e12,float(r['measured_s'])*1e12,c=C[name],marker=marker,s=23)
    aa[0,0].plot([.001,1e4],[.001,1e4],'k:',lw=1);aa[0,0].set(xscale='log',yscale='log',xlabel='predicted RMS shift (ps)',ylabel='held-out measured RMS (ps)')
    for name in names:
        r=match(R,fs=fs,bits=b,name=name)[0];cpu=match(cost,fs=fs,bits=b,name=name)
        if cpu:aa[0,1].scatter(float(r['source']),np.median(arr(cpu,'cpu_pct')),c=C[name]);aa[0,1].annotate(name,(float(r['source']),np.median(arr(cpu,'cpu_pct'))),fontsize=6,rotation=20)
        aa[0,2].scatter(float(r['source']),float(r['order']),c=C[name])
    aa[0,1].set(xlabel='source suppression (dB)',ylabel='M1 CPU time (% of one core)');aa[0,2].set(xlabel='source suppression (dB)',ylabel='NTF order');save(ff,'prediction-and-cost')
if __name__=='__main__':main()
