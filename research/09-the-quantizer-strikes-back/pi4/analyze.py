"""Use the chapter's calibrated meter on the actual returned Pi PCM and exact incoming FP64 words."""
from pathlib import Path
import csv,hashlib,sys,shutil
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from measure import np,psd,bands,residual,signal,db
P=Path(__file__).resolve().parent
def table(path):
    with path.open() as f:return list(csv.DictReader(f))
def save(path,rows):
    with path.open('w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def metrics(x,y,fs,b):
    h,l=residual(x,y,b);freq,power=psd(h,l,fs)
    fir=signal.firwin(8193,20000,fs=fs,window=('kaiser',39))
    z=signal.upfirdn(fir,h[:,0],down=8)+signal.upfirdn(fir,l[:,0],down=8)
    return dict(**bands(freq,power),fir_dbfs=db(np.mean(z[1024:len(x)//8]**2)),mean_l=float(np.mean(h[:,0]+l[:,0])))
def numerical(inputs,observed):
    rows=[];checks=table(observed/'results/numeric-hashes.csv')
    for r in checks:
        if r['return_pcm']!='True':continue
        fname=inputs/(r['name']+'.f64');code=observed/'returned'/(r['case']+'.s32')
        assert hashlib.sha256(fname.read_bytes()).hexdigest()==r['input_sha']
        assert hashlib.sha256(code.read_bytes()).hexdigest()==r['pi_sha']
        x=np.fromfile(fname,'<f8').reshape(-1,2);y=np.fromfile(code,'<i4').reshape(-1,2)
        rows.append(dict(case=r['case'],name=r['name'],fs=r['fs'],bits=r['bits'],seed=r['seed'],clips=r['clips'],**metrics(x,y,int(r['fs']),int(r['bits']))))
    save(P/'native-noise.csv',rows);shutil.copy(observed/'results/numeric-hashes.csv',P/'numeric-hashes.csv')
if __name__=='__main__':numerical(Path(sys.argv[1]),Path(sys.argv[2]))
