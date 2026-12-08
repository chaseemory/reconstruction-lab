"""Independent rational, 256-bit dot and 80-decimal feature root checks."""
from trials import signal
from exact_vi import *
from validate_timing import actual_coefficients
def main():
    verify()
    rows=[]
    for sh,bw,off in [('background',5000,160),('hold3',1000,44)]:
        s=signal(sh,bw,'Standard');anchors=s.features();h,l=s.grid(16*s.L,off)
        for method in ('tail4','rounded-dot','ideal-output'):
            y=render(h[::16].copy(),'Standard',16,method) if method=='tail4' else h if method=='ideal-output' else evaluate('Standard',16,h[::16].copy(),None,'packed')[0]
            times=lab.temporal(s,anchors,off,lab.Residual((y-h)-l,s.L))
            coeff=actual_coefficients(y)
            def value(t,m):
                w=2*mp.pi/s.L;q=mp.expj(w*t);z=mp.mpc(0)
                for j in reversed(range(len(coeff))):z=z*q+coeff[j]*(1j*w*j)**m
                return mp.re(z)
            for key in ('peak','rise0','fall0','slope'):
                if key not in anchors:continue
                a,m,frac=anchors[key];a+=mp.mpf(off)/256
                root=mp.findroot(lambda t:value(t,m),a,df=lambda t:value(t,m+1),solver='newton',tol=mp.mpf('1e-60'))
                z=(root-a)/48000
                rows.append(dict(shape=sh,off=off,method=method,feature=key,measured_s=times[key+'_s'],independent_s=float(z),difference_s=float(z-times[key+'_s'])))
    save('independent-roots.csv',rows)
    ds=R/'05-bandwidth-on-one-pi4-core';sys.path.insert(0,str(ds));import validate as old
    s=stimulus(.9809);h,l=s.grid(16*s.L,44);x=h[::16].copy();y=render(x,'Standard',16,'outside')
    parts=old.edge_stages(y,h,l,1236,36.90625,16,s.L)
    exact=evaluate('Standard',16,x,None,'packed');ix=np.arange(192)*len(y)//192+np.arange(192)%16
    ix=np.unique(np.clip(np.r_[ix,len(y)//2+np.arange(-32,33)],0,len(y)-1))
    assert np.max(abs(parts['arithmetic']-((y-exact[0])-exact[1])[ix]))<1e-30
    ref=list(csv.DictReader((ds/'validation/9808/exact-attribution.csv').open()))
    save('baseline-exact.csv',[dict(stage=k,replay_rms=np.sqrt(np.mean(v*v)),archive_rms=next(r['rms'] for r in ref if r['recipe']=='candidate' and r['factor']=='16' and r['stage']==k)) for k,v in parts.items()])
if __name__=='__main__':main()
