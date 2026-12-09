"""Private, fixed-word post-PEQ programme signals. Publish statistics and hashes only."""
from highmeter import *
from free_qual import selected
from pathlib import Path
import hashlib
def main():
    init_large();rows=[]
    for report in csv.DictReader((P.parent/'music-sources.csv').open()):
        fs=int(report['fs']);path=Path('/tmp/quantizer-ix')/f"music-{report['id']}.npy"
        x=np.load(path);assert hashlib.sha256(x.tobytes()).hexdigest()==report['peq_sha256']
        N=131072;k=len(x)//N;v=x[:k*N].reshape(k,N,2)
        energy=np.mean(v*v,axis=(1,2))
        for label,j,gain in [('highest-RMS',int(np.argmax(energy)),1),('lowest-RMS',int(np.argmin(energy)),1),
                              ('low-level-control',int(np.argmin(energy)),2.**-15)]:
            a=np.ascontiguousarray(v[j]*gain)
            for policy,rate,b,s in list(policies(True))+list(selected()):
                if fs!=rate or policy not in ('deep','lowgain','bounded18n32','free18n32','free18n48'):continue
                q=Quant(s,b,4,seed=541);y=q.process(a)[0]
                h,l=residual(a,y,b);f,p=psd(h,l,fs)
                # The longer high-precision meter is applied to the deepest stage of each format.
                if policy=='free18n48':
                    val,mean,count=meter(N,fs,0,np.column_stack([h[:,0],l[:,0]]).tobytes())
                else:val=''
                rows.append(dict(id=report['id'],policy=policy,fs=fs,bits=b,programme=label,
                    gain=gain,start_frame=j*N,frames=N,signal_rms_dbfs=10*np.log10(np.mean(a*a)),short_window_dbfs=bands(f,p)['audible'],
                    high_precision_left_dbfs=val,total_dbfs=10*np.log10(np.mean(h*h)),clips=q.stats()[0],
                    code_sha=hashlib.sha256(y.tobytes()).hexdigest()))
        save('programme.csv',rows)
if __name__=='__main__':main()
