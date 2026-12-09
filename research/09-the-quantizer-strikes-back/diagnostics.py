from measure import *
import mpmath as mp
from fractions import Fraction
from scipy.stats import f as fdist

def independent_meter():
    rows=[];floors=[]
    for fs in (384000,768000):
        N=2**19;t=np.arange(N)/fs;rng=np.random.default_rng(521)
        # Off-bin ultrasonic components exercise leakage into every audible bin.
        high=sum(np.sin(2*np.pi*t*f+.3*j) for j,f in enumerate([42123.4567,68017.123,100109.83,152714.5]))*1e-7
        for level in (None,-300,-330,-360,-390):
            amp=0 if level is None else 10**(level/20)
            # DC plus a noncoherent tone, exactly amp RMS before addition.
            low=amp*(.5+np.sqrt(1.5)*np.sin(2*np.pi*t*7123.271))
            x=np.stack([high+low,high+low],axis=1);f,p=psd(x,0,fs)
            hf=signal.firwin(8193,20000,fs=fs,window=('kaiser',39))
            time=signal.upfirdn(hf,x[:,0],down=8)[1024:N//8]
            floors.append(dict(fs=fs,injected=level,window_db=bands(f,p)['audible'],fir_db=db(np.mean(time**2)),high_rms=db(np.mean(high**2))))
    for p in getchoices():
        fs=p['fs'];b=p['bits'];s=np.array(p['sos']);x=stimulus('multitone',2**19,fs,b)
        y,_=Quant(s,b).process(x);hi,lo=residual(x,y,b);f,P=psd(hi,lo,fs)
        row=dict(fs=fs,bits=b,window_db=bands(f,P)['audible'])
        for fc in (19750,20000,20250):
            h=signal.firwin(8193,fc,fs=fs,window=('kaiser',39))
            filt=(signal.upfirdn(h,hi[:,0],down=8)+signal.upfirdn(h,lo[:,0],down=8))[1024:len(x)//8]
            row['fir'+str(fc)]=db(np.mean(filt**2))
        m=2048;k=31;mp.mp.dps=75
        win=window(m);seg=hi[:m,0];tail=lo[:m,0]
        dot=sum(mp.mpf(float(win[j]))*(mp.mpf(float(seg[j]))+float(tail[j]))*mp.expjpi(mp.mpf(-2*k*j)/m) for j in range(m))
        v=fft.rfft(win*seg)[k]+fft.rfft(win*tail)[k]
        row['mp_bin_difference_dbfs']=db(float(abs(dot-v)/sum(win))**2)
        rows.append(row)
    save('meter-injection.csv',floors);save('independent-meter.csv',rows)

def source_stream(seed,n):
    mask=(1<<64)-1
    def uniform():
        nonlocal seed
        seed=(seed+0x9e3779b97f4a7c15)&mask
        z=((seed^(seed>>30))*0xbf58476d1ce4e5b9)&mask
        z=((z^(z>>27))*0x94d049bb133111eb)&mask
        return (z^(z>>31))>>32
    return [(uniform()-uniform()) for i in range(n)]
def attribution():
    mp.mp.dps=80;rows=[]
    for p in getchoices():
        if p['fs'] not in (384000,768000):continue
        fs=p['fs'];b=p['bits'];s=np.array(p['sos']);n=1536
        x=stimulus('multitone',n,fs,b);dr=source_stream(41,n)
        for mode in (0,1,2):
            q=40;v=Quant(s,b,mode,q,41);y,t=v.process(x,True)
            def filt():return [[mp.mpf(0),mp.mpf(0)] for _ in s]
            history=filt();model=filt();zint=[[0,0] for _ in s];errs=[];mismatch=0;fixed_miss=0
            coeff=[[mp.mpf(float(a)) for a in row] for row in s]
            effective=[(mp.mpf(float(B-A)),mp.mpf(float(C-E)),A,E) for B,C,A,E in s]
            unit=1<<q
            itaps=[[round(float(a)*unit) for a in row] for row in effective]
            def prop(hist,e):
                for z,(B,C,A,E) in zip(hist,coeff):
                    w=e;e+=z[0];z[:]=[B*w-A*e+z[1],C*w-E*e]
            for i in range(n):
                scaled=mp.mpf(float(x[i,0]))*(1<<(b-1));act=mp.mpf(int(y[i,0]))-scaled
                innovation,fb,d=[mp.mpf(float(z)) for z in t[i,0]]
                ar=act-innovation-fb;state=fb-sum(z[0] for z in history)
                prop(history,innovation)
                arg=scaled+sum(z[0] for z in model)
                assert d==mp.mpf(dr[i])/2**32
                ideal=int(mp.floor(arg+d+mp.mpf('.5')));prop(model,ideal-arg)
                mismatch+=int(ideal!=y[i,0])
                if mode==2:
                    base=int(mp.nint(scaled));fr=scaled-base;fi=int(mp.sign(fr)*mp.floor(abs(fr)*unit+mp.mpf('.5')))
                    F=sum(z[0] for z in zint);di=dr[i]<<(q-32)
                    delta=(fi+F+di+unit//2)//unit;fixed_miss+=int(base+delta!=y[i,0])
                    w=delta*unit-fi-F
                    for z,(B,C,A,E) in zip(zint,itaps):
                        zw=z[0];z[:]=[(B*w-A*zw+z[1]*unit+unit//2)//unit,(C*w-E*zw+unit//2)//unit];w+=zw
                errs.append([float(ar),float(state),float(act),float(innovation)])
            e=np.array(errs)*2.**(1-b)
            rows.append(dict(fs=fs,bits=b,mode=mode,frames=n,mp_code_mismatch=mismatch,exact_fixed_mismatch=fixed_miss if mode==2 else '',
                merge_residual_dbfs=db(np.mean(e[:,0]**2)),feedback_filter_error_dbfs=db(np.mean(e[:,1]**2)),total_error_dbfs=db(np.mean(e[:,2]**2)),innovation_dbfs=db(np.mean(e[:,3]**2))))
            assert not fixed_miss
    save('attribution.csv',rows)

def robustness():
    rows=[];span=[];lin=[]
    for p in getchoices():
        fs=p['fs'];b=p['bits'];s=np.array(p['sos']);n=131072;rng=np.random.default_rng(5327)
        x=stimulus('noise',n,fs,b);x[111:1500]=1.25;x[4000:12288]=0;x[16384:20480]=-1.25
        x[32768:65536]*=.001;x[65536]=np.nan;x[65537]=np.inf
        for mode in (0,1,2,4):
            v=Quant(s,b,mode);a,_=v.process(x);w=Quant(s,b,mode);chunks=[];pos=0
            while pos<n:
                end=min(n,pos+int(rng.integers(1,598)));chunks.append(w.process(x[pos:end])[0]);pos=end
            errs=int(np.count_nonzero(np.concatenate(chunks)!=a));assert errs==0
            compare=Quant(s,b,0).process(x)[0] if mode==4 else a
            assert np.array_equal(a,compare)
            # Reset after repeated overload should equal fresh state with RNG advanced identically.
            q1=Quant(s,b,mode);q2=Quant(s,b,mode);q1.process(np.ones((2000,2))*1.25);q2.process(x[:2000]);q2.lib.reset(q2.p)
            assert np.array_equal(q1.process(x[2200:3200])[0],q2.process(x[2200:3200])[0])
            rows.append(dict(fs=fs,bits=b,mode=mode,frames=n,partition_differences=errs,simd_diff=int(np.count_nonzero(compare!=a)),clips=v.stats()[0],faults=v.stats()[1],
                             repeated_positive_rail=bool(np.all(a[111:1500]==2**(b-1)-1)),repeated_negative_rail=bool(np.all(a[16384:20480]==-2**(b-1))),nonfinite_silent=bool(np.all(a[65536:65538]==0))))
        if fs in (384000,768000):
            for q in (16,20,24,28,32,36,40,48,54):
                x=stimulus('multitone',262144,fs,b);v=Quant(s,b,2,q);y,_=v.process(x);r=measure(x,y,fs,b)
                span.append(dict(fs=fs,bits=b,q=q,**r,clips=v.stats()[0],faults=v.stats()[1]))
    save('robustness.csv',rows);save('state-width.csv',span)
    if '--standalone' in sys.argv:return
    for b in (24,32):
        scale=2.**(b-1)
        for val in [0.,.5/scale,-.5/scale,1/scale,-1/scale,1-1/scale,1-.25/scale,-1+.25/scale,-1.,1.,1.03,-1.03]:
            x=np.full((32768,2),val)
            for exact in (False,True):
                y=baseline(x,b,exact);err=y-x*scale
                lin.append(dict(bits=b,x=val,code_input=scale*val,exact=exact,min_code=y.min(),max_code=y.max(),error_mean_lsb=err.mean(),rms_lsb=np.sqrt(np.mean(err**2))))
    save('production-rails.csv',lin)

def lines():
    model=next(p for p in getchoices() if p['fs']==768000 and p['bits']==32)
    fs=model['fs'];s=np.array(model['sos']);b=32;n=131072;t=np.arange(n);w=window(n);results=[];idle=[]
    for shape in ('silent','sub-lsb-dc','low-tone','two-tone'):
        bins0=[157,1301];x={'silent':0*t,'sub-lsb-dc':.31*2**-31+0*t,'low-tone':2**-32*np.sin(2*np.pi*157*t/n),'two-tone':.45*np.sin(2*np.pi*157*t/n)+.35*np.cos(2*np.pi*1301*t/n)}[shape]
        x=np.stack([x,x],axis=1)
        for amp in (1.,.5,0.):
            zs=[];av=[]
            for seed in range(20):
                v=Quant(s,b,seed=70000031+seed*15731,amp=amp)
                v.process(x[:4096]);y,_=v.process(x)
                er,lo=residual(x,y,b);z=(fft.rfft(w*er[:,0])+fft.rfft(w*lo[:,0]))/sum(w)
                zs.append(z);av.append(er.mean(axis=0))
            z=np.array(zs);ks=[157,314,471,628,785,1144,1458,989,2445,2602,2759,1301]
            if shape!='two-tone':ks=[157,314,471,628,785,942]
            # Inter-seed coherent complex means. Hotelling T² with 2 components.
            for k in ks:
                zz=np.stack([z[:,k].real,z[:,k].imag],axis=1);mean=zz.mean(axis=0);cov=np.cov(zz.T)
                prob=None
                if amp and np.linalg.det(cov)>0:
                    t2=len(z)*mean@np.linalg.solve(cov,mean);prob=fdist.sf(t2*(len(z)-2)/(2*(len(z)-1)),2,len(z)-2)
                results.append(dict(shape=shape,amplitude=amp,hz=k*fs/n,coherent_peak_dbfs=db(4*sum(mean**2)),p_value=prob))
            # Blind scan: strongest line in averaged spectrum relative to surrounding median.
            pw=np.mean(abs(z)**2,axis=0);freq=fft.rfftfreq(n,1/fs)
            smooth=signal.medfilt(pw,31);valid=(freq>100)&(freq<=20000)&(smooth>1e-100)
            if np.any(valid):
                ratio=np.divide(pw,smooth,out=np.zeros_like(pw),where=smooth>1e-100);k=np.argmax(np.where(valid,ratio,0))
                idle.append(dict(shape=shape,amplitude=amp,hz=freq[k],peak_local_ratio_db=db(ratio[k]),peak_amplitude_dbfs=db(4*pw[k]),mean_dc=np.mean(av),dc_seed_sd=np.std(np.array(av)[:,0],ddof=1)))
    save('line-tests.csv',results);save('idle-scan.csv',idle)
if __name__=='__main__':
    independent_meter();robustness();lines();attribution()
