"""Analyze exact incoming float words and the paired S32_LE output accepted by ALSA."""
from highmeter import *
from pathlib import Path
import hashlib
def main(src):
    init_large();rows=[]
    for f in sorted(src.glob('*.s32')):
        name,rate,bits=f.stem.rsplit('-',2);fs,b=int(rate),int(bits)
        bankfile=src.parent/(f.stem+'.txt')
        s=np.loadtxt(bankfile).reshape(-1,4);x=np.fromfile(f.with_suffix('.f64'),'<f8').reshape(-1,2);raw=np.fromfile(f,'<i4').reshape(-1,2)
        assert len(x)==len(raw)==262144
        if b==24:assert not np.any(raw%256)
        y=raw>>(32-b)
        yn,_=Quant(s,b,4,seed=73).process(x)
        h,l=residual(x,y,b);rgb=np.stack([h[32768:,0],l[32768:,0]],axis=1)
        # Exactly three complete 65,536 point sections after startup.
        val,mean,count=meter(65536,fs,0,rgb[:196608].tobytes())
        longval,_,longcount=meter(131072,fs,0,rgb[:131072].tobytes())
        rows.append(dict(policy=name,fs=fs,bits=b,frames=len(x),different_words=np.count_nonzero(yn!=y),
            postpeq_sha=hashlib.sha256(x.tobytes()).hexdigest(),pcm_sha=hashlib.sha256(raw.tobytes()).hexdigest(),
            stationary_dbfs=val,fine_stationary_dbfs=longval,fine_meter_blocks=longcount,wide_meter_blocks=count,first_included_frame=32768,last_included_frame=32768+196608-1,
            total_dbfs=10*np.log10(np.mean(h*h))))
    save('capture-accuracy.csv',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
