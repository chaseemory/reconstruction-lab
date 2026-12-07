"""Verify FIR drain, overs and centered-time behavior with the actual stream binary."""
from pathlib import Path
import json,sys,tempfile,subprocess
import numpy as np
HERE=Path(__file__).resolve().parent
def main(binary,ogg):
    n=16385; l=4; k=(n-1)//l
    coef=HERE/'coefficients/L4-N16385-B36.f64'
    music=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',ogg,'-ar','48000','-ac','1','-f','f64le','-']),'<f8')[:65536]
    signals={'impulse':np.array([1.]),'repeated_12k':np.tile([.99,.99,-.99,-.99],4096),
             'trumpet_native':music,'trumpet_normalized':music/max(abs(music))}
    rows={}
    with tempfile.TemporaryDirectory()as tmp:
        tmp=Path(tmp)
        for name,x in signals.items():
            np.stack([x,x],axis=1).astype('<f8').tofile(tmp/'in')
            subprocess.run([binary,'stream',coef,str(l),'s4',tmp/'in','7,1,32,13,2,31,5',tmp/'out'],check=True)
            y=np.fromfile(tmp/'out','<f8').reshape(-1,2)[:,0]
            rows[name]=dict(input_peak=max(abs(x)),output_peak=max(abs(y)),over_output_frames=int(sum(abs(y)>1)),
                 output_peak_dbfs=20*np.log10(max(abs(y))),num_input=len(x))
            if name=='impulse':
                assert np.array_equal(y[:n],np.fromfile(coef,'<f8'))
                ix=np.flatnonzero(y)
                rows[name].update(first_nonzero=int(ix[0]),last_nonzero=int(ix[-1]),peak_index=int(np.argmax(abs(y))),
                    last_index_after_half_flush=l*(1+k//2)-1,nonzero_samples_lost_with_half_flush=int(sum(ix>=l*(1+k//2))))
            if name=='repeated_12k':
                steady=y[k*l:len(x)*l]
                rows[name].update(steady_peak=max(abs(steady)),steady_dbfs=20*np.log10(max(abs(steady))),
                                  steady_fraction_over=float(np.mean(abs(steady)>1)))
    (HERE/'boundaries.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main(*sys.argv[1:])
