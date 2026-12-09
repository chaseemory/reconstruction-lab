"""Compare the exact software words accepted by ALSA with their own incoming FP64 samples."""
from analyze import *
from external import baseline,Quant
def main(folder,banks):
    rows=[]
    for r in table(P/'capture-runs.csv'):
        fs,b=int(r['fs']),int(r['bits']);key=f"{r['bank']}-{fs}-{b}"
        taps=np.loadtxt(banks/(key+'.txt')).reshape(-1,4);x=np.fromfile(folder/(key+'.f64'),'<f8').reshape(-1,2)
        sent=np.fromfile(folder/(key+'.s32'),'<i4').reshape(-1,2)
        assert len(x)==262144 and sent.shape==x.shape and float(r['peak_fs'])<.0001
        if b==24:assert not np.any(sent & 255)
        y=sent>>(32-b);mac,_=Quant(taps,b,4,q=40,seed=73).process(x)
        base=baseline(x,b);m=metrics(x,y,fs,b);h,l=residual(x,base,b);f,p=psd(h,l,fs)
        rows.append(dict(bank=r['bank'],fs=fs,bits=b,frames=len(x),input_sha=hashlib.sha256(x.tobytes()).hexdigest(),
            written_sha=hashlib.sha256(sent.tobytes()).hexdigest(),m1_different=int(np.count_nonzero(mac!=y)),production_tpdf=bands(f,p)['audible'],
            input_peak=np.max(abs(x)),**m))
    save(P/'usb-noise.csv',rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
