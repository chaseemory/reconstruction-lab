"""DC-inclusive one-sided PSD, independent lowpass estimates and matched signal trials."""
from external import *
from scipy import fft
from scipy.stats import pearsonr
BLOCK=16384
@functools.lru_cache
def window(n):
    # Periodic sin^24 is a 25-bin convolution on the exact FFT lattice.
    return np.sin(np.pi*np.arange(n)/n)**24
def psd(hi,lo,fs,n=BLOCK):
    w=window(n);frames=len(hi)//n
    a=hi[:frames*n].reshape(frames,n,2)
    v=fft.rfft(a*w[None,:,None],axis=1)
    if np.any(lo):v+=fft.rfft(lo[:frames*n].reshape(frames,n,2)*w[None,:,None],axis=1)
    scale=1/(fs*np.dot(w,w))
    power=np.mean(v.real*v.real+v.imag*v.imag,axis=(0,2))*scale
    power[1:-1]*=2
    return fft.rfftfreq(n,1/fs),power
def bands(f,p):
    df=f[1];indices=np.minimum(np.searchsorted(f,[20000,40000,80000,160000],side='right'),len(f))
    a=np.split(p,indices)
    d={k:db(v.sum()*df) if len(v) else None for k,v in zip(('audible','guard','40_80','80_160','160_nyq'),a)}
    return dict(**d,total=db(sum(p)*df),max_audio_psd=db(max(a[0])),max_ultra_psd=db(max(p[indices[1]:])),ultra_peak_hz=f[indices[1]+np.argmax(p[indices[1]:])])
def measure(x,y,fs,b):
    h,l=residual(x,y,b);f,p=psd(h,l,fs)
    ac=h-h.mean(axis=0)
    inter=np.sum(ac[:,0]*ac[:,1])/max(np.sqrt(np.sum(ac[:,0]**2)*np.sum(ac[:,1]**2)),1e-300)
    inp=x[:,0]-x[:,0].mean()
    return dict(**bands(f,p),time_total=db(np.mean(h*h)),dc_l=h[:,0].mean(),dc_r=h[:,1].mean(),instantaneous_peak=max(abs(h).max(axis=0)),lr=inter,
                lag1=np.mean(ac[1:]*ac[:-1])/max(np.mean(ac*ac),1e-300),input_corr=np.dot(inp,ac[:,0])/max(np.linalg.norm(ac[:,0])*np.linalg.norm(inp),1e-300))
def stimulus(kind,n,fs,bit):
    t=np.arange(n)/fs;q=2.**(1-bit);r=np.random.default_rng(213)
    if kind=='silence':x=np.zeros(n)
    elif kind=='dc':x=np.full(n,.37)
    elif kind=='threshold':x=np.where(np.arange(n)%2,10.5*q+q*1e-12,10.5*q-q*1e-12)
    elif kind=='noise':x=r.uniform(-.9,.9,n)
    elif kind=='quiet':x=q*.031*np.sin(2*np.pi*997*t)
    elif kind=='fade':x=.8*np.exp(-35*t/(n/fs))*np.sin(2*np.pi*997*t)
    elif kind=='near-dc':x=.9*np.sin(2*np.pi*3*t)
    elif kind=='sparse':x=np.zeros(n);x[::2053]=.99
    elif kind=='edge':x=.94*np.sin(2*np.pi*19501*t)
    elif kind=='near-rail':x=np.sin(2*np.pi*997*t)*(1-1e-12)
    else:x=.45*np.sin(2*np.pi*997*t)+.18*np.sin(2*np.pi*8011*t)+.1*np.cos(2*np.pi*17897*t)
    return np.stack([x,np.roll(x,max(1,n//97))*.999],axis=1)
def finalists():
    picks=getchoices()
    for p in picks:p['policy']='target'
    sums=read('frontier.csv')
    for fs in rates:
        for bits in (24,32):
            # Guarded moderate-gain option, even where the target requires extreme gain.
            r=next((r for r in sums if int(r['fs'])==fs and int(r['bits'])==bits and int(r['guard'])==40000 and int(r['cap'])==18),None)
            if r:
                n=int(r['n']);s=bank(fs,n,r['kind'],float(r['rp']),float(r['rs']))
                picks.append(dict(fs=fs,bits=bits,n=n,kind=r['kind'],rp=float(r['rp']),rs=float(r['rs']),policy='cap18',sos=s.tolist(),**evaluate(s,fs,8192)))
    return picks
def main():
    rows=[];bas=[];music=[];grid=finalists();(D/'finalists.json').write_text(json.dumps(grid,indent=2)+'\n')
    for fs in (rates if '--standalone' not in sys.argv else ()):
        for b in (24,32):
            for shape in ('multitone','noise','quiet','silence','dc','threshold','near-rail'):
                x=stimulus(shape,262144,fs,b)
                for name,y in [('production',baseline(x,b)),('ideal-law-control',Quant([],b).process(x)[0])]:
                    bas.append(dict(fs=fs,bits=b,shape=shape,method=name,prediction=flat(fs,b),**measure(x,y,fs,b)))
    if bas:save('baseline.csv',bas)
    for p in grid:
        fs=p['fs'];b=p['bits'];s=np.array(p['sos']);key=dict(fs=fs,bits=b,policy=p['policy'],n=p['n'])
        for shape in (('multitone','silence','dc','quiet','threshold','fade','edge','noise','sparse','near-dc','near-rail') if p['policy']=='target' else ('multitone','noise')):
            for seed in ((11,23,47,97,541) if shape=='multitone' else (47,)):
                x=stimulus(shape,262144,fs,b)
                for method,mode,q,amp in ([('split',0,48,1),('full',1,48,1),('fixed40',2,40,1),('external-dither',3,48,1),('undithered',0,48,0),('half-TPDF',0,48,.5)] if shape=='multitone' and seed==47 and p['policy']=='target' else [('split',0,48,1)]):
                    v=Quant(s,b,mode,q,seed,amp);y,t=v.process(x,trace=True);clips,faults,state,feedback=v.stats()
                    rows.append(dict(**key,shape=shape,seed=seed,method=method,clips=clips,faults=faults,state_lsb=state,fb_lsb=feedback,innovation_rms=np.sqrt(np.mean(t[:,:,0]**2)),dither_rms=np.sqrt(np.mean(t[:,:,2]**2)),**measure(x,y,fs,b)))
        if p['policy']=='target' and fs in (705600,768000) and '--standalone' not in sys.argv and (D/'music-sources.csv').exists() and (W/'music-0.npy').exists():
            for src in read('music-sources.csv'):
                if int(src['fs'])!=fs:continue
                x=np.load(W/f"music-{src['id']}.npy")
                for method,mode in [('split',0),('full',1),('production',None)]:
                    y=baseline(x,b) if mode is None else Quant(s,b,mode).process(x)[0]
                    music.append(dict(**key,id=src['id'],method=method,**measure(x,y,fs,b)))
        save('runtime.csv',rows)
    if music:save('music.csv',music)
if __name__=='__main__':main()
