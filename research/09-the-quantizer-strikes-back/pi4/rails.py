"""Locate clamp events by matched replay; examine the time weighting on the returned Pi PCM."""
from analyze import *
from native import Quant,getchoices
from measure import window,BLOCK
def main(inputs,observed):
    rows=[];events=[]
    for r in table(P/'numeric-hashes.csv'):
        if not r['name'].endswith('near-rail'):continue
        b,fs=int(r['bits']),int(r['fs'])
        x=np.fromfile(inputs/(r['name']+'.f64'),'<f8').reshape(-1,2)
        y=np.fromfile(observed/'returned'/(r['case']+'.s32'),'<i4').reshape(-1,2)
        cfg=next(p for p in getchoices() if (p['fs'],p['bits'])==(fs,b))
        def fresh():return Quant(cfg['sos'],b,4,seed=int(r['seed']))
        qa,qb=fresh(),fresh()
        for i in range(0,len(x),128):
            before=qa.stats()[0];chunk=x[i:i+128];z,_=qa.process(chunk);assert np.array_equal(z,y[i:i+128])
            if qa.stats()[0]==before:qb.process(chunk);continue
            for j in range(len(chunk)):
                mark=qb.stats()[0];qb.process(chunk[j:j+1])
                if qb.stats()[0]!=mark:events.append(dict(fs=fs,bits=b,frame=i+j,cumulative_clips=qb.stats()[0],
                    tapered_relative_weight=window(BLOCK)[(i+j)%BLOCK]**2/np.mean(window(BLOCK)**2)))
        h,l=residual(x,y,b);fir=signal.firwin(8193,20000,fs=fs,window=('kaiser',39));power=[]
        for c in range(2):
            u=signal.upfirdn(fir,h[:,c],down=8)+signal.upfirdn(fir,l[:,c],down=8)
            power.append(np.mean(u[1024:len(x)//8]**2))
        f,p=psd(h,l,fs);rows.append(dict(fs=fs,bits=b,clips=int(qa.stats()[0]),tapered=bands(f,p)['audible'],fir_left=db(power[0]),fir_right=db(power[1]),fir_both=db(np.mean(power))))
    save(P/'clip-events.csv',events);save(P/'clip-meters.csv',rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
