"""Long cross-architecture code hash with asymmetric overload, silence, thresholds and continuous states."""
import ctypes as ct
import hashlib,json,math,struct,sys
from pathlib import Path
def main(stage,kernel,extended,output,partition):
    lib=ct.CDLL(str(kernel.resolve()));ex=ct.CDLL(str(extended.resolve()))
    p=ct.c_void_p;I=ct.c_int
    lib.create.argtypes=[p,I,I,I,I,ct.c_uint64,ct.c_double];lib.create.restype=p
    lib.run.argtypes=[p,p,p,I,p];lib.destroy.argtypes=[p];lib.stats.argtypes=[p,p]
    ex.ext_new.argtypes=[p,I,I,ct.c_uint64,I];ex.ext_new.restype=p
    ex.ext_run.argtypes=[p,p,p,p,p,I];ex.ext_destroy.argtypes=[p]
    rows=[];N=16384
    for b in [24,32]:
        x=[]
        for i in range(N):
            left=((i*64763)%65537-32768)*2.**-16
            right=((i*19973)%65539-32769)*2.**-16
            if i<10:left=float('nan') if i==0 else (-1 if i%2 else 1)*1.125
            if 4096<=i<8192:left=.375 if i%11 else .5*2.**(1-b)
            if i>14336:right=0.
            x.extend((left,right))
        raw=(ct.c_double*len(x))(*x);ins=hashlib.sha256(bytes(raw)).hexdigest()
        base=[round(math.ldexp(v,b-1)) if math.isfinite(v) else 0 for v in x]
        frac=[math.ldexp(v,b-1)-a for v,a in zip(x,base)]
        ba=(ct.c_double*len(x))(*base);fr=(ct.c_double*len(x))(*frac);lo=(ct.c_double*len(x))()
        buf=(ct.c_int32*(2*N))()
        for name in ('deep','free18n32','free18n48'):
            v=list(map(float,(stage/f'{name}-768000-{b}.txt').read_text().split()));s=(ct.c_double*len(v))(*v)
            for arithmetic in ('split','DD'):
                reps=2813 if arithmetic=='split' else 47
                state=lib.create(s,len(v)//4,b,4,40,17393,1) if arithmetic=='split' else ex.ext_new(s,len(v)//4,b,17393,0)
                digest=hashlib.sha256();resets=0
                for j in range(reps):
                    i=0
                    while i<N:
                        count=N if partition=='whole' else min(N-i,1+(i*103+j*17+197)%8191)
                        if arithmetic=='split':lib.run(state,ct.byref(raw,i*16),buf,count,None)
                        else:resets+=ex.ext_run(state,ct.byref(ba,i*16),ct.byref(fr,i*16),ct.byref(lo,i*16),buf,count)
                        digest.update(ct.string_at(buf,count*8));i+=count
                if arithmetic=='split':
                    stats=(ct.c_double*4)();lib.stats(state,stats);resets=int(stats[0]+stats[1]);lib.destroy(state)
                else:ex.ext_destroy(state)
                rows.append(dict(policy=name,fs=768000,bits=b,arithmetic=arithmetic,frames=N*reps,
                    events=resets,input_period_sha256=ins,output_sha256=digest.hexdigest()))
                output.write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main(*(Path(a) for a in sys.argv[1:5]),sys.argv[5])
