"""Independent Q240 convolution control on protected-source features and isolated/coherent echo."""
from four import *
from fixtures import stimulus,standard,encode,vi
from observe import geometry,shifts,series,interpolation_weights
from scipy import fft
from importlib import util
import inspect,os
def module(name):
    spec=util.spec_from_file_location('labx_'+name,X/(name+'.py'))
    m=util.module_from_spec(spec);spec.loader.exec_module(m);return m
def high():
    old=module('high_projection');res=[];sh='background';band=5000;off=44;s=stimulus(sh,band);guard=24576;n=s.L*16
    hi,lo=s.grid(n,off);y=standard(hi[::16].copy());x=y[np.arange(-8192-guard,n+guard)%n];ip=(y-hi)-lo
    for fs in RATES:
        src=inspect.getsource(old.kernel);assert '19400/fs' in src
        space=dict(old.__dict__,edge=fs/32);exec(src.replace('19400/fs','(edge-600)/fs'),space)
        f=fft.rfftfreq(n+2*guard,1/fs);g=transfer('protected-source',f,fs);f0=fft.rfftfreq(n,1/fs)
        p,anchors=geometry(s,'protected-source',fs);wi=2*np.pi*f0/(fs/16)
        base=shifts(series(ip[None,:])*transfer('protected-source',f0,fs),wi,None,p,anchors,off,fs)[0]
        for j,t,m,_,den,_ in anchors:
            if j not in (0,2,4):continue
            loc=(t+off/256)*16;kw=space['kernel'](loc,fs,m,-guard,n+guard,76)
            kw2=space['kernel'](loc,fs,m,-guard,n+guard,58)
            coeffdiff=max(abs(v-w) for v,w in zip(kw,kw2))*2.**-240
            for b in (24,32):
                h,l,_=encode(x,'Deep',bank('Deep',fs,b),b,11);h=h[8192:];l=l[8192:]
                exact=sum((old.integer(a)+old.integer(c))*v for a,c,v in zip(h,l,kw))*2.**-480
                z=series((h+l)[None,:])*g;xx=fft.irfft(fft.rfft(h+l)*g);idx=int(loc)
                approx=xx[guard+idx+np.arange(-9,11)]@interpolation_weights(loc-idx,m)
                ipp=fft.irfft(fft.rfft(ip)*transfer('protected-source',f0,fs))[(np.arange(len(xx))-guard)%n]
                zt=z+series(ipp[None,:]);w=2*np.pi*f/(fs/16);ok=f<=fs/32
                solved=shifts(zt[:,ok],w[ok],(xx+ipp)[None,:],p,anchors,off,fs,True,guard)[0,j,0]-base[j,0]
                gold=-exact/den/(fs/16)
                res.append(dict(fs=fs,bits=b,shape=sh,band=band,off=off,seed=11,feature=('peak','minimum','rise0','fall0','slope','peak2')[j],order=m,Q240_jet=exact,measured_jet=approx,jet_difference=abs(approx-exact),mp_precision_delta=coeffdiff,direct_predicted_s=gold,solved_increment_s=solved,difference_s=abs(gold-solved),conditioning=den))
    save('deep-projection-check.csv',res)
def echo():
    import tempfile
    new=lambda fs,bits:[(n,bank(n,fs,bits),'II','') for n in ('Gentle','Deep','Rontist')]
    iso=module('programme')
    oldiso=[dict(r,source='Lab X') for r in table(X/'isolated.csv') if r['design'] in ('standard','flat')]
    for r in oldiso:r['design']={'standard':'Standard','flat':'TPDF'}[r['design']]
    iso.candidates=new
    with tempfile.TemporaryDirectory() as tmp:
        iso.D=Path(tmp);iso.table=lambda n,rr:save('isolated.csv',oldiso+[dict(r,source='Part II') for r in rr]);iso.isolated()
        coh=module('coherent');coh.candidates=new;coh.D=Path(tmp)
        orig=[r for r in table(X/'coherent-echo.csv') if r['name'] in ('standard','flat')]
        for r in orig:r['name']={'standard':'Standard','flat':'TPDF'}[r['name']]
        coh.table=lambda n,rr:save('coherent-echo.csv',orig+rr);coh.main()
        with np.load(Path(tmp)/'coherent-envelope.npz') as q,np.load(X/'coherent-envelope.npz') as z:
            data={k:q[k] for k in q};data.update({k.replace('standard','Standard').replace('flat','TPDF'):z[k] for k in z if k.startswith(('standard_','flat_'))})
        np.savez_compressed(HERE/'coherent-envelope.npz',**data)
if __name__=='__main__':
    init_large()
    if '--echo' in sys.argv:echo()
    else:high()
