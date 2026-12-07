"""Generate beta-36 x16 timing banks; certify the reference bank separately."""
import argparse,hashlib,sys
from pathlib import Path
import numpy as np
from scipy import special
D=Path(__file__).resolve().parent
P=D.parent/'phase1_filter_design'
def bank(folder,k,precise=False):
    n=16*k+1;m=n//2
    assert k%2==0 and k>0
    if precise:
        sys.path.insert(0,str(P))
        from generate import generate,mp
        mp.mp.dps=80
        exact=generate(n,16,36)
        h=np.asarray(exact,dtype='<f8')
    else:
        t=np.arange(m+1)
        half=np.sinc(t/16)*special.i0(36*np.sqrt(np.maximum(0,1-(t/m)**2)))/special.i0(36.)
        half[::16]=0.;half[0]=1.
        h=np.r_[half[:0:-1],half];exact=h
    pack=np.zeros((k//2,16),dtype='<f8')
    for p in range(1,8):
        if precise:
            a=exact[16-p:m:16];b=exact[p:m:16]
            pack[:,p-1]=[float((u+v)/2) for u,v in zip(a,b)]
            pack[:,8+p-1]=[float((u-v)/2) for u,v in zip(a,b)]
        else:
            a=h[16-p:m:16];b=h[p:m:16]
            pack[:,p-1]=(a+b)*.5;pack[:,8+p-1]=(a-b)*.5
    pack[:,7]=h[8:m:16]
    folder.mkdir(exist_ok=True,parents=True)
    prefix=folder/f'k{k}'
    pack.tofile(str(prefix)+'.bank')
    h.tofile(str(prefix)+'.f64')
    if precise:
        if k==4096:
            assert np.array_equal(h[::4],np.fromfile(P/'coefficients/L4-N16385-B36.f64','<f8'))
        print(k,hashlib.sha256(pack.tobytes()).hexdigest(),flush=True)
    return pack,h
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('folder',type=Path);a.add_argument('k',nargs='+',type=int);a.add_argument('--precise',action='store_true')
    opts=a.parse_args()
    for k in opts.k:bank(opts.folder,k,opts.precise)
