"""Paired native renders at all phases on identical stereo source histories."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
sys.path.insert(0,str(ROOT/'convolution'))
from accuracy import res
sys.path.insert(0,str(ROOT/'../what-actually-reaches-the-dac'))
from survey import catalog

def inputs(folder):
    k=98304
    frames=k+256
    t=np.arange(frames)-k//2
    rng=np.random.default_rng(290515)
    yield 'noise', rng.uniform(-1,1,(frames,2))
    yield 'near-nyquist', np.stack([.95*np.cos(2*np.pi*23950*t/48000),
                                    .71*np.sin(2*np.pi*23997*t/48000)],axis=1)
    yield 'dc', np.tile([.75,-.375],(frames,1))
    items=catalog(folder)
    for i in [11,12]:
        _,path,info=items[i-1]
        assert int(info['rate'])==48000
        # Exact source-index slice after decoding at its original sample rate.
        center=round(float(info['start_seconds'])*48000)
        filt=f'atrim=start_sample={center-k//2}:end_sample={center-k//2+frames}'
        raw=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',path,'-map','0:a:0',
                                     '-af',filt,'-f','f64le','-'])
        data=np.frombuffer(raw,'<f8').reshape(-1,2)
        assert len(data)==frames
        yield f'music-{i}',data

def run(args):
    header='signal k block kernel chunk workers checked_noncopy peak_abs rms_abs p99_abs peak_vs_neon copy_bit_errors shared_4x_bit_errors'.split()
    shas={}
    with (HERE/('wings-residuals.csv' if args.wings else 'residuals.csv')).open('w',buffering=1) as out,tempfile.TemporaryDirectory() as tmp:
        writer=csv.writer(out,lineterminator='\n');writer.writerow(header)
        src=Path(tmp)/'input'; sink=Path(tmp)/'output'
        for signal,recording in inputs(args.music):
            shas[signal]=hashlib.sha256(recording.tobytes()).hexdigest()
            for k in [4096,65536,98304]:
                for block in ([256,137] if signal=='noise' and k==65536 else [256]):
                    first=(98304-k)//2
                    x=np.ascontiguousarray(recording[first:first+k+block])
                    x.tofile(src)
                    h=np.fromfile(args.banks/f'k{k}.f64','<f8')
                    indices=np.unique(np.r_[np.linspace(0,block-1,17,dtype=int),31,32,33,63,64])
                    frames=(16*indices[:,None]+np.arange(1,16)).flatten()
                    def render(kernel,chunk,w):
                        subprocess.run([args.exe,args.banks/f'k{k}.bank',kernel,str(w),str(block),
                                        '1','render',src,sink,str(chunk)],check=True)
                        z=np.fromfile(sink,'<f8').reshape(block*16,2)
                        assert np.isfinite(z).all()
                        return z
                    neon=render('neon',128,1)
                    reference_error=np.array([[res(h,len(h),x,len(x),16,
                                    int(16*k+i),ch,neon[i,ch]) for ch in (0,1)] for i in frames])
                    if k==4096:
                        native=np.frombuffer(subprocess.check_output([args.production],input=x.tobytes()),'<f8').reshape(-1,2)[4*k:]
                        assert native.shape==(4*block,2)
                        assert np.array_equal(native.view('u8'),neon[::4].view('u8'))
                    variants=[('neon',128),('gemm',128),('panel-neon',128),
                                         ('stride',128),('nt',128),('partial',32),('partial',128),('partial',512)]
                    for kernel,chunk in ([('wings',128)] if args.wings else variants):
                        for w in ([1,2,4] if kernel in ('neon','stride','partial','wings') and chunk==128 else [1]):
                            y=render(kernel,chunk,w)
                            delta=y[frames]-neon[frames]
                            # Against the same oracle, y-ref = (y-neon)+(neon-ref).
                            # Subtraction between nearby native outputs is exact here.
                            errors=np.abs(delta+reference_error)
                            if signal=='noise' and w==1:
                                for j in [0,len(frames)//2,-1]:
                                    i=int(frames[j])
                                    direct=res(h,len(h),x,len(x),16,16*k+i,0,y[i,0])
                                    assert abs(abs(direct)-errors[j,0])<1e-28
                            copy=np.count_nonzero(y[::16].view('u8')!=x[k//2:k//2+block].view('u8'))
                            assert copy==0
                            shared=np.count_nonzero(y[::4].view('u8')!=native.view('u8')) if k==4096 else ''
                            writer.writerow([signal,k,block,kernel,chunk,w,errors.size,errors.max(),
                                np.sqrt(np.mean(errors**2)),np.quantile(errors,.99),np.max(abs(y-neon)),copy,shared])
    (HERE/'source-sha256.json').write_text(json.dumps(shas,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('banks',type=Path);p.add_argument('music',type=Path)
    p.add_argument('--wings',action='store_true')
    p.add_argument('--exe',default='/tmp/contour-m1-amx')
    p.add_argument('--production',default='/tmp/contour-m1-amx-prod')
    run(p.parse_args())
