"""Edge-weighted continuous Fourier bursts with an occupied line exactly at Fpass."""
from transients import *
from fractions import Fraction
def stimulus(cut):
    ratio=Fraction(str(cut))/2 if cut!=BANDS[0] else Fraction(200,441)
    n=ratio.denominator
    while n<96:n*=2
    top=int(ratio*n);step=max(1,n//96)
    s=lab.Signal('edge-burst',21500)
    s.L=n;s.band=float(ratio)*48000;s.bins=np.array([top-j*step for j in range(7)],np.int32)
    s.mp_c=[mp.mpf('.8')*v/35*(-1)**int(j) for v,j in zip((11,8,6,4,3,2,1),s.bins)]
    s.c=np.array([complex(v) for v in s.mp_c]);s.parts=np.array([lab.limbs(v)+[0.,0.] for v in s.mp_c])
    s.omega=2*np.pi*s.bins/n;s.omp=[2*mp.pi*int(j)/n for j in s.bins]
    assert Fraction(int(s.bins[0]),n)==ratio
    return s
def main():
    out=[];att=[]
    for selected,cut,*_ in profiles()[:3]:
        s=stimulus(cut);features=s.features()
        for off in (0,7,16,44,64,128,191,255):
            h,l=s.grid(16*s.L,off)
            for label,band,k,b,a in profiles():
                if label not in (selected,'reference') and not (selected=='minimum' and label=='guarded'):continue
                for f in FACTORS:
                    y=render(h[::16].copy(),k,b,a,f);e=(y-h[::16//f])-l[::16//f]
                    v=lab.temporal(s,features,off,lab.Residual(e,s.L))
                    row=dict(edge_profile=selected,profile=label,factor=f,source_fraction=cut,shift=off,peak=max(abs(e)),rms=np.sqrt(np.mean(e*e)),**v)
                    out.append(row)
                    if off==44:
                        for stage,val in attribution(y,h,l,k,b,a,f,s.L).items():
                            att.append(dict(edge_profile=selected,profile=label,factor=f,stage=stage,peak=max(abs(val)),rms=np.sqrt(np.mean(val*val))))
    table('edge-transients',out);table('edge-attribution',att)
if __name__=='__main__':main()
