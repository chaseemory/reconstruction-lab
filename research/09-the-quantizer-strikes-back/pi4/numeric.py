"""Native Pi output from the shared binary input files. This driver needs only the standard library."""
from worker import *
import ctypes as c,hashlib
def main():
    so=c.CDLL(str(P/'kernel.so'));ptr=c.c_void_p
    so.create.argtypes=[ptr,c.c_int,c.c_int,c.c_int,c.c_int,c.c_uint64,c.c_double];so.create.restype=ptr
    so.run.argtypes=[ptr,ptr,ptr,c.c_int,ptr];so.destroy.argtypes=[ptr];so.stats.argtypes=[ptr,ptr]
    codes=P/'returned';codes.mkdir(exist_ok=True)
    rows=[]
    for i,r in enumerate(json.loads(Path('inputs/plan.json').read_text())):
        raw=Path('inputs',r['name']+'.f64').read_bytes()
        assert hashlib.sha256(raw).hexdigest()==r['input_sha'] and len(raw)==r['n']*16
        x=c.create_string_buffer(raw);n=r['n'];y=(c.c_int32*(n*2))()
        taps=list(map(float,Path(f"{r['fs']}-{r['bits']}.txt").read_text().split()));h=(c.c_double*len(taps))(*taps)
        state=so.create(h,len(taps)//4,r['bits'],r['mode'],40,r['seed'],1);assert state
        # Deliberately use unequal chunks while the Mac used one call.
        pos=0
        while pos<n:
            size=min(n-pos,1+(pos*73+19)%3107)
            so.run(state,c.byref(x,pos*16),c.byref(y,pos*8),size,None);pos+=size
        stats=(c.c_double*4)();so.stats(state,stats);so.destroy(state)
        raw=bytes(y);sha=hashlib.sha256(raw).hexdigest()
        rows.append(dict(case=i,**r,pi_sha=sha,identical=int(sha==r['mac_sha']),clips=int(stats[0]),faults=int(stats[1])))
        if r['return_pcm']:(codes/f'{i}.s32').write_bytes(raw)
    write('numeric-hashes.csv',rows)
if __name__=='__main__':main()
