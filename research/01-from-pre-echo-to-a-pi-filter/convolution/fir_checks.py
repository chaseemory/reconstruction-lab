"""Exact impulse/phase/tail checks and block-division invariance."""
import json,subprocess,tempfile
from pathlib import Path
import numpy as np
from accuracy import R,P
def run():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for l,n in ((4,32769),(4,16385),(2,16385),(2,8193)):
            file=P/f'L{l}-N{n}-B35.f64'
            h=np.fromfile(file,'<f8');k=(n-1)//l
            rng=np.random.default_rng(731)
            for name in ('impulse','random','signed-zero'):
                x=np.zeros((235,2))
                if name=='impulse':x[31,0]=1.;x[32,1]=-1.
                if name=='random':x=rng.uniform(-1,1,x.shape)
                if name=='signed-zero':x[::2]=-0.
                x.tofile(tmp/'x')
                baseline=None
                for block in ('32','1,5,7,31,67','128,3'):
                    subprocess.run([R/'target/release/signal',file,str(l),tmp/'x','s4',block,tmp/'y'],check=True)
                    y=np.fromfile(tmp/'y','<f8').reshape(-1,2)
                    assert y.shape==((len(x)+k)*l,2)
                    assert np.array_equal(y[n//2:n//2+l*len(x):l].view('u8'),x.view('u8'))
                    assert np.all(y[-(l-1):]==0)
                    if name=='impulse':
                        expect=np.zeros_like(y);expect[31*l:31*l+n,0]=h;expect[32*l:32*l+n,1]=-h
                        assert np.array_equal(expect,y)
                    if baseline is None:baseline=y
                    diff=float(np.max(abs(y-baseline)))
                    assert np.array_equal(y.view("u8"), baseline.view("u8"))
                    rows.append(dict(l=l,n=n,signal=name,blocks=block,max_vs_32=diff))
    (R/'continuity.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':run()
