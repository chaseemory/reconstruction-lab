from experiments import *
from copy import copy
def main():
    rows=[];lines=[];tonebins=[1,10,40,47]
    for sh,bw in [('background',5000),('hold4',19500),*[('tone',j*500) for j in tonebins]]:
        for level in (0,-8,-24,-48,-80):
            s=copy(sig('pulse' if sh=='tone' else sh,bw));gain=mp.mpf(2)**level
            if sh=='tone':
                s.bins=np.array([bw//500],np.int32);s.mp_c=[mp.mpf('.75')*mp.expj(mp.mpf('.31415'))]
                s.omega=2*np.pi*s.bins/s.L;s.omp=[2*mp.pi*int(v)/s.L for v in s.bins]
            s.mp_c=[v*gain for v in s.mp_c];s.c=np.array(list(map(complex,s.mp_c)))
            # Normalized shapes have the same anchors at every gain.
            feats=s.features()
            for f in (2,4,8,16):
                for off in (0,7,44,160):
                    h=grid(s,off,f)
                    for fmt,n in [('fixed',64),('fixed',80),('float',53),('float',64),('dd',53),('float',113)]:
                        y=rounded(h,fmt,n);e=residual(y,S,h);v=measure(s,feats,off,e)
                        rows.append(dict(shape=sh,hz=bw,level_power2=level,off=off,f=f,fmt=fmt,n=n,**v))
                        if f==16 and off==44 and level in (0,-24) and bw in (5000,23500):
                            z=lab.Residual(e,s.L)
                            for j,(w,a) in enumerate(zip(z.w,z.z)):
                                power=abs(a)**2*(1 if j==0 else .5)
                                lines.append(dict(shape=sh,hz=bw,level_power2=level,fmt=fmt,n=n,line_hz=w*48000/(2*np.pi),power=power))
    save('amplitude.csv',rows)
    with gzip.open(D/'residual-lines.csv.gz','wt') as g:
        wr=csv.DictWriter(g,lines[0],lineterminator='\n');wr.writeheader();wr.writerows(lines)
if __name__=='__main__':main()
