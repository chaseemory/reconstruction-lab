"""Compare native DD outputs using packed dyadic fixtures and identical decisions."""
from pathlib import Path
import ctypes as ct,hashlib,json,math,os,struct,sys
def run(so,stage,inputs,dest):
    lib=ct.CDLL(str(so.resolve()));p=ct.c_void_p
    lib.extended.argtypes=[p,ct.c_int,p,p,p,p,ct.c_int,ct.c_int,ct.c_uint64,ct.c_int]
    rows=[]
    for name in ('deep','bounded18n32','shelf18','shelf36'):
        for b in (24,32):
            taps=stage/f'{name}-768000-{b}.txt'
            if not taps.exists():continue
            v=list(map(float,taps.read_text().split()));s=(ct.c_double*len(v))(*v)
            for key in ['dyadic','768000-near-rail','music-6']:
                raw=(inputs/(key+'.f64')).read_bytes()[:65536*16]
                x=struct.unpack('<'+'d'*(len(raw)//8),raw)
                scaled=[math.ldexp(i,b-1) for i in x];base=[round(k) for k in scaled];N=len(x)
                a=(ct.c_double*N)(*base);f=(ct.c_double*N)(*(t-q for t,q in zip(scaled,base)));low=(ct.c_double*N)()
                for mode in [0,1,2]:
                    y=(ct.c_int32*N)();resets=lib.extended(s,len(v)//4,a,f,low,y,N//2,b,12391,mode)
                    rows.append(dict(policy=name,bits=b,signal=key,mode=mode,channel_codes=N,resets=resets,
                            input_sha=hashlib.sha256(raw).hexdigest(),sha=hashlib.sha256(bytes(y)).hexdigest()))
    dest.write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':run(*(Path(i) for i in sys.argv[1:]))
