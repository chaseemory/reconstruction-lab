"""Lossless signed residual representation. Store ideal limbs, Standard words and PCM code offsets."""
from four import *
from fixtures import standard,stimulus
from compression import zstd
from concurrent.futures import ProcessPoolExecutor
import argparse,io
ROOT=HERE/'signed-residuals'
def shard(sh,b,o):
    return ROOT/(f'{sh}-{b}')/f'{o}.zst'
def one(case):
    sh,b,offs=case;s=stimulus(sh,b);n=s.L*16
    if not getattr(one,'ready',False):init_large();one.ready=True
    for off in offs:
        p=shard(sh,b,off)
        if p.exists():continue
        h,l=s.grid(n,off);y=standard(h[::16].copy());data={'ideal_high':h,'ideal_low':l,'standard':y};index=[];dups={}
        guards=[24576] if protected_case(sh,b,off) else [3072,24576]
        for guard in guards:
            count=8192+guard;t=y[np.arange(-count,n)%n];st=np.column_stack([t,-t])
            for bits in (24,32):
                base=np.rint(np.ldexp(y,bits-1)).astype('i8')
                for seed in seedlist(sh,b,off):
                    for name in PROFILES:
                        bybank={}
                        for fs in RATES:
                            sos=bank(name,fs,bits);hsh=checksum(sos)
                            if hsh not in bybank:
                                q=Quant(sos,bits,4,seed=seed)
                                words=q.process(st)[0][count:,0].copy();assert not any(q.stats()[:2])
                                v=words.astype('i8')-base;assert np.max(abs(v))<128
                                delta=v.astype('i1');digest=hashlib.sha256(delta.tobytes()).digest()
                                if digest not in dups:
                                    key='d'+str(len(dups));data[key]=delta;dups[digest]=key
                                bybank[hsh]=(dups[digest],hashlib.sha256(words.astype('<i4').tobytes()).hexdigest())
                            index.append([fs,bits,seed,name,guard,*bybank[hsh]])
        data['index']=np.frombuffer(json.dumps(index,separators=(',',':')).encode(),'u1')
        buf=io.BytesIO();np.savez(buf,**data);p.parent.mkdir(parents=True,exist_ok=True)
        tmp=p.with_suffix('.pending');tmp.write_bytes(zstd.compress(buf.getvalue(),6));tmp.replace(p)
def read(sh,band,off):
    return np.load(io.BytesIO(zstd.decompress(shard(sh,band,off).read_bytes())))
def exact_sample(record,fs,bits,seed,name,guard,i):
    from fractions import Fraction
    f=Fraction.from_float;high=record['ideal_high'][i];low=record['ideal_low'][i];y=record['standard'][i]
    row,=[r for r in json.loads(record['index'].tobytes()) if r[:5]==[fs,bits,seed,name,guard]]
    pcm=Fraction(round(np.ldexp(y,bits-1))+int(record[row[5]][i]),2**(bits-1))
    ideal=f(float(high))+f(float(low));std=f(float(y));return std-ideal,pcm-std,pcm-ideal
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--workers',type=int,default=3);a=p.parse_args()
    tasks=[(sh,b,[o]) if sh=='exact-edge' else (sh,b,sorted(offs)) for (sh,b),offs in jobs().items() for o in (sorted(offs) if sh=='exact-edge' else [0])]
    with ProcessPoolExecutor(a.workers) as pool:list(pool.map(one,tasks,chunksize=1))
