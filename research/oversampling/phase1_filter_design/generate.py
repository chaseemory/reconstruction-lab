"""Generate deterministic round-to-nearest FP64 coefficients with MP reference tails."""
from pathlib import Path
from struct import pack
from hashlib import sha256
import json,sys
import mpmath as mp
OUT=Path(__file__).resolve().parent/'coefficients'
def generate(n,l,beta):
    m=n//2
    assert m%l==0
    beta=mp.mpf(beta)
    norm=mp.besseli(0,beta)
    def coeff(j):
        if not j:return mp.mpf(1)
        if not j%l:return mp.mpf(0)
        t=mp.mpf(j)/m
        return mp.sinpi(mp.mpf(j)/l)/(mp.pi*j/l)*mp.besseli(0,beta*mp.sqrt(1-t*t))/norm
    half=[coeff(i) for i in range(m+1)]
    return half[:0:-1]+half
def save(n,l,beta):
    h=generate(n,l,beta)
    name=f'L{l}-N{n}-B{beta}'
    def write(suffix,data):
        buf=b''.join(pack('<d',float(v)) for v in data)
        (OUT/(name+suffix)).write_bytes(buf)
        return sha256(buf).hexdigest()
    digest=write('.f64',h)
    residual=[v-float(v) for v in h]
    write('.tail',residual)
    q=[mp.mpf(float(v)) for v in h]
    return dict(name=name,n=n,l=l,beta=beta,sha256=digest,math_dps=mp.mp.dps,
                max_coeff_round=float(max(map(abs,residual))),
                response_round_bound=float(sum(map(abs,residual))/l),
                dc_math=float(sum(h)/l-1),dc_rounded=float(sum(q)/l-1),
                phase_dc_error=[float(sum(q[p::l])-1) for p in range(l)],
                phase_l1=[float(sum(map(abs,q[p::l]))) for p in range(l)])
if __name__=='__main__':
    mp.mp.dps=80
    OUT.mkdir(exist_ok=True)
    rows=[save(n,l,31) for n,l in [(4097,4),(8193,4),(12289,4),(16385,4),(32769,4),(2049,2),(4097,2),(6145,2),(8193,2),(12289,2),(16385,2)]]
    rows += [save(n,l,35) for n,l in [(8193,4),(16385,4),(32769,4),(4097,2),(8193,2),(16385,2)]]
    (OUT/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
