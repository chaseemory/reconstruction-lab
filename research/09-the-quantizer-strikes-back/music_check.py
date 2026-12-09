"""Verify each private FP64 stream and recompute every published music-band result."""
from measure import *
def main():
    count=0;rows=read('music.csv');models=getchoices()
    for src in read('music-sources.csv'):
        x=np.load(W/f"music-{src['id']}.npy");fs=int(src['fs'])
        assert hashlib.sha256(x.tobytes()).hexdigest()==src['peq_sha256']
        for r in [r for r in rows if r['id']==src['id']]:
            b=int(r['bits']);p=next(p for p in models if p['fs']==fs and p['bits']==b)
            y=baseline(x,b) if r['method']=='production' else Quant(p['sos'],b,int(r['method']=='full')).process(x)[0]
            h,l=residual(x,y,b);f,v=psd(h,l,fs);now=bands(f,v)
            for k,val in now.items():
                if val is not None:assert abs(float(r[k])-val)<1e-9,(src['id'],r['method'],k)
            count+=1
    assert count==42
    print(f'{count} measurements matched retained post-PEQ streams.')
if __name__=='__main__':main()
