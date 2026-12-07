"""Round the mirrored basis directly at 80 digits, then enclose its effective FIR."""
import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
import mpmath as mp
import numpy as np
from filter_check import HERE, generate, response, correction, enclosure

mp.mp.dps=80
rows=[]
for beta in (35,36):
    exact=generate(16385,4,beta)
    h=np.asarray(exact,dtype='<f8')
    packed=[]; delta=np.zeros_like(h)
    for j in range(2048):
        # sd.rs reverses each phase: its c1[j] equals h[3+4*j].
        a,b=4*j+3,4*j+1
        p=float(exact[a]+exact[b]);q=float(exact[a]-exact[b])
        packed.extend((p,q,h[4*j+2]))
        for index,v in ((a,(Fraction(p)+Fraction(q))/2),(b,(Fraction(p)-Fraction(q))/2)):
            d=v-Fraction(float(h[index]))
            assert Fraction(float(d))==d
            delta[index]=delta[-1-index]=float(d)
    raw=np.array(packed,dtype='<f8').tobytes()
    if beta==36:(HERE/'coefficients/L4-N16385-B36.pq2').write_bytes(raw)
    nfft=1<<20
    r=response(h,nfft,4)+correction(delta,nfft,4)
    norm=(sum(abs(h))+sum(abs(delta)))/4
    bnd=lambda v:enclosure(v,norm,math.pi/64)
    rows.append(dict(beta=beta,sha256=hashlib.sha256(raw).hexdigest(),
        pass_bound_db=-20*math.log1p(-bnd(r[:nfft//8-736+1]))/math.log(10),
        stop_lower_db=-20*math.log10(bnd(r[nfft//8+736:])),changed_taps=int(np.count_nonzero(delta))))
(HERE/'direct-packing.json').write_text(json.dumps(rows,indent=2)+'\n')
