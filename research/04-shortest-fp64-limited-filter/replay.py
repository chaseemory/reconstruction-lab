"""Independently replay the published frontier recipes and coefficient hashes."""
from verify import *
import hashlib

def replay():
    all_cells='--all' in sys.argv
    hashes=read('frontier-hashes')
    n=0
    for r in read('frontier'):
        if r['verified']=='0' or not all_cells and (int(r['target'])!=320 or float(r['band']) not in [BANDS[0],.95,.98]):continue
        k=int(r['k']);b=float(r['beta']);a=float(r['shape']);t=int(r['target']);band=float(r['band'])
        ds=design(k,b,a)
        for f in FACTORS:
            h,_,_,_,c=subsets(ds,f)
            digest=next(z for z in hashes if z['target']==r['target'] and z['band']==r['band'] and int(z['factor'])==f)
            assert hashlib.sha256(h.tobytes()).hexdigest()==digest['raw_sha256']
            assert hashlib.sha256(c.tobytes()).hexdigest()==digest['packed_sha256']
        for pad in (32,64,128):
            v=audit(k,b,a,band,t,pad)
            if all(max(z['pass_bound'],z['stop_bound'])<=10**(-t/20) for z in v):break
        else:raise ValueError((k,b,a,band,t))
        n+=1
    print(f'Reproduced all four packed and raw hashes and continuous bounds for {n} frontier cells.')
if __name__=='__main__':replay()
