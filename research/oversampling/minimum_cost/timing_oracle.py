"""Cross-check the reused feature estimator against direct roots of an 80-digit DFT."""
from transients import *
from validate_timing import actual_coefficients
def main():
    rows=[]
    for shape,bw in [('asymmetric',20000),('pair',5000),('edge-rich',21500)]:
        s=lab.Signal(shape,bw);anchors=s.features();off=44;h,l=s.grid(1536,off)
        label,_,k,b,a=profiles()[0]
        for f in (4,16):
            y=render(h[::16].copy(),k,b,a,f);e=(y-h[::16//f])-l[::16//f]
            v=lab.temporal(s,anchors,off,lab.Residual(e,96))
            copies=16//f;coeff=actual_coefficients(np.tile(y,copies))[::copies]
            def value(t,n):
                w=2*mp.pi/96;phase=mp.expj(w*t);z=mp.mpc(0)
                for j in reversed(range(len(coeff))):z=z*phase+coeff[j]*(1j*w*j)**n
                return mp.re(z)
            amp=0
            for key in ['peak','rise0','rise50','slope','peak2']:
                if key not in anchors:continue
                anchor,m,frac=anchors[key];t=anchor+mp.mpf(off)/256;target=mp.mpf(str(frac))*amp
                root=mp.findroot(lambda u:value(u,m)-target,t,df=lambda u:value(u,m+1),solver='newton',tol=mp.mpf('1e-65'))
                if key=='peak':amp=value(root,0)
                independent=(root-t)/48000
                rows.append(dict(shape=shape,factor=f,feature=key,shift=off,measured_s=v[key+'_s'],oracle_s=mp.nstr(independent,24),difference_s=float(independent-v[key+'_s'])))
    table('timing-oracle',rows)
if __name__=='__main__':main()
