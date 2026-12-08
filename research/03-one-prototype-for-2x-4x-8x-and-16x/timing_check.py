"""Check the lower-rate continuous-output estimators against the independent 80-digit FFT."""
from transients import *
from validate_timing import actual_coefficients
def run():
    rows=[]
    for f in F:
        beta=candidates()[f]['deploy']
        for shape,bw,off in [('asymmetric',23500,44),('background',5000,16)]:
            s=lab.Signal(shape,bw);anchors=s.features();h,l=s.grid(f*s.L,off)
            y=render(f,beta,'rounded',h[::f]);metrics=lab.temporal(s,anchors,off,lab.Residual((y-h)-l,s.L))
            copies=16//f
            a=actual_coefficients(np.tile(y,copies))[::copies]
            def value(t,n):
                w=2*mp.pi/s.L;phase=mp.expj(w*t);z=mp.mpc(0)
                for j in reversed(range(len(a))):z=z*phase+a[j]*(1j*w*j)**n
                return mp.re(z)
            assert abs(value(mp.mpf(5)/f,0)-y[5])<mp.mpf('1e-68')
            amp=0
            for key in ['peak','rise0','rise50','slope']:
                anchor,m,frac=anchors[key];t=anchor+mp.mpf(off)/256;target=mp.mpf(str(frac))*amp
                root=mp.findroot(lambda u:value(u,m)-target,t,df=lambda u:value(u,m+1),solver='newton',tol=mp.mpf('1e-60'))
                if key=='peak':amp=value(root,0)
                independent=(root-t)/48000
                rows.append(dict(factor=f,beta=beta,shape=shape,metric=key,primary_s=metrics[key+'_s'],independent_s=mp.nstr(independent,32),difference_s=float(independent-metrics[key+'_s'])))
    table('timing-check',rows)
if __name__=='__main__':run()
