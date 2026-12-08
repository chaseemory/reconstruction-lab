from trials import signal
from common_vi import *
from exact_vi import evaluate
from metrics import spectral,feature_data
import gzip
def native_final():
    import subprocess
    s=(tr.T/'kernel.cpp').read_text()
    s=s.replace('vst1q_f64(pos, vaddq_f64(sums[ch][v],differences[ch][v]));','''V a=sums[ch][v],b=differences[ch][v],p=a+b,z=p-a;
                    vst1q_f64(pos, (a-(p-z))+(b-z));''').replace('vst1q_f64(neg, vsubq_f64(sums[ch][v],differences[ch][v]));','''b=-b;p=a+b;z=p-a;vst1q_f64(neg,(a-(p-z))+(b-z));''')
    s=s.replace('= x[2*(i+k/2)+ch];','= 0.;')
    (TMP/'last.cpp').write_text(s)
    subprocess.run(['clang++','-O3','-ffp-contract=off','-mcpu=apple-m1','-dynamiclib',TMP/'last.cpp','-o',TMP/'last.so'],check=True)
    fn=ct.CDLL(str(TMP/'last.so')).run;fn.argtypes=tr.fn.argtypes;fn.restype=None
    return fn
def main():
    fn=native_final();rows=[];detail=[];spectra=[];contributions=[]
    ordinary=[('background',5000,160),('pair',5000,48),('pair',5000,32),('asymmetric',20000,160),('edge-rich',21500,44),('edge-burst',23500,44),('hold3',1000,44),('exact-edge',0,44)]
    for prof in PROFILES:
        for sh,bw,off in ordinary:
            s=signal(sh,bw,prof);feat=s.features();h,l=s.grid(16*s.L,off);x=h[::16].copy();xl=l[::16].copy()
            for f in ((2,4,8,16) if prof=='Standard' and sh!='exact-edge' else (16,)):
                high=h[::16//f];low=l[::16//f]
                def err(pair):return (pair[0]-high)+(pair[1]-low)
                cf=evaluate(prof,f,x,xl,'finite');finite=err(cf)
                rounded_input_ideal=evaluate(prof,f,x,None,'finite')
                cr=evaluate(prof,f,x,xl,'raw');raw=err(cr)
                cp=evaluate(prof,f,x,xl,'packed');packed=err(cp)
                def diff(a,b):return (a[0]-b[0])+(a[1]-b[1])
                ph,pl=evaluate(prof,f,x,None,'packed');pex=err((ph,pl))
                y=render(x,prof,f,'outside');total=(y-high)-low
                final=(y-ph)-pl
                components=dict(finite=finite,raw_coeff=diff(cr,cf),packing=diff(cp,cr),input=diff((ph,pl),cp))
                if f>=4:
                    k=PROFILES[prof][0];hist=x[(np.arange(k+len(x))-k//2)%len(x)]
                    st=np.stack([hist,-hist],axis=1);out=np.empty((len(x)*f,2))
                    fn(f,k,st,bank(prof,f)[4],out,len(x))
                    components.update(intermediate=final+out[:,0],last_mirror_round=-out[:,0])
                else:components['fma_and_final']=final
                assert np.max(abs(sum(components.values())-total))<1e-28+1e-14*max(abs(total))
                controls=dict(packed_exact=pex,rounded_dot=(ph-high)-low,ideal_output=-low,
                    ideal_fir_rounded_input=err(rounded_input_ideal),ideal_fir_rounded_input_rn=(rounded_input_ideal[0]-high)-low,
                    ideal_fir_exact_input_rn=(cf[0]-high)-low,ideal_fir_exact_input=finite,raw_exact_input=raw,packed_exact_input=packed,
                    terminal_round_of_exact_dot=-pl,algorithm_vs_rounded_dot=y-ph,outside=total,
                    tail4=(render(x,prof,f,'tail4')-high)-low,full=(render(x,prof,f,'full')-high)-low,
                    runtime_outside=final,runtime_tail4=(render(x,prof,f,'tail4')-ph)-pl,
                    runtime_full=(render(x,prof,f,'full')-ph)-pl)
                info=dict(profile=prof,f=f,shape=sh,hz=s.band,off=off)
                for group,vs in [('signed-stage',components),('control',controls)]:
                    for name,e in vs.items():
                        vals,res=spectral(s,e);times=lab.temporal(s,feat,off,res)
                        rows.append(dict(**info,kind=group,name=name,**vals,**times))
                        for d in feature_data(s,feat,off,res,times):
                            detail.append(dict(**info,kind=group,name=name,**d))
                        if prof=='Standard' and f==16 and sh in ('background','asymmetric','edge-rich'):
                            for j,(w,z) in enumerate(zip(res.w,res.z)):
                                power=abs(z)**2*(1 if j==0 else .5)
                                spectra.append(dict(**info,kind=group,name=name,hertz=w*48000/(2*np.pi),line_power=power,psd_per_hz=power/(48000/s.L)))
                if prof=='Standard':
                    for a,u in components.items():
                        for b,v in components.items():
                            contributions.append(dict(**info,a=a,b=b,mean_product=float(np.mean(u*v))))
            print(prof,sh,off,flush=True)
    save('stages.csv',rows);save('conditioning.csv',detail);save('covariance.csv',contributions)
    with gzip.open(D/'spectra.csv.gz','wt') as stream:
        w=csv.DictWriter(stream,spectra[0]);w.writeheader();w.writerows(spectra)
if __name__=='__main__':main()
