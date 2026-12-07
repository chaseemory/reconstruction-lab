"""Generate an analytical stereo fixture and compare native direct convolution across hosts."""
from shared import *
import hashlib
import json
import numpy as np
from transients import lab,data,lanes,fn
from common import T

def digest(b):return hashlib.sha256(b).hexdigest()
def prepare(labels):
    out=T/'bandwidth-hardware'
    known={}
    for label in labels:
        r=load(HERE/'designs'/str(label)/'usable.csv')[0]
        k=int(r['k']); beta=float(r['beta']); factor=16
        sig=lab.Signal('edge-rich',23500)
        hi,lo=sig.grid(16*sig.L,44)
        x=hi[::16]; history=x[(np.arange(k+len(x))-k//2)%len(x)]
        st=np.stack([history,-history],axis=1)
        # Include signed zero and the smallest normal binary64 value in both channels.
        st[k//2:k//2+4]=[(0.,-0.),(-0.,0.),(2.**-1022,-2.**-1022),(-1.,1.)]
        coeff=lanes(data(k,beta,0.,factor)[4],factor)
        native=np.empty((len(x)*factor,2))
        fn(factor,k,st,coeff,native,len(x))
        assert np.array_equal(native[::16].view('u8'),st[k//2:k//2+len(x)].view('u8'))
        path=out/f'{label}.history'
        st.tofile(path)
        known[str(label)]=dict(k=k,frames=len(x),history_sha256=digest(st.tobytes()),lanes_sha256=digest(coeff.tobytes()),m1_sha256=digest(native.tobytes()))
    (out/'fingerprints.json').write_text(json.dumps(known,indent=2)+'\n')
if __name__=='__main__':prepare(map(int,sys.argv[1:]))
