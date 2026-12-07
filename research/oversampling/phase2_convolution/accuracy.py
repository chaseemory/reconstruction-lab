"""Create a reproducible signal corpus and independently check native output."""
import csv,hashlib,json,math,subprocess,sys
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent/'phase1_filter_design'))
from validate import lib,ctypes,P
from scipy import signal
arr=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
res=lib.sample_residual
res.argtypes=[arr,ctypes.c_size_t,arr,*[ctypes.c_size_t]*4,ctypes.c_double]
res.restype=ctypes.c_double
def corpus(folder,ogg):
    folder.mkdir(exist_ok=True,parents=True)
    trumpet=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(ogg),'-ar','48000','-ac','1','-f','f64le','-']),'<f8')
    # Use one channel of the public recording in each lane at a 41-frame offset.
    rng=np.random.default_rng(5561)
    h=np.fromfile(P/'L4-N16385-B31.f64','<f8')
    blocks=[]; labels=[]
    length=16384;t=np.arange(length)/48000
    for name,segment in [
        ('silence',np.zeros(length)),('impulse',np.eye(1,length,100)[0]),('dc',np.ones(length)*.75),
        ('tone',.83*np.sin(2*np.pi*997*t)),('multitone',sum(np.sin(2*np.pi*f*t)/5 for f in [63,995,4300,12000,23800])),
        ('sweep',signal.chirp(t,35,t[-1],23998,method='logarithmic')),('noise',rng.uniform(-1,1,length)),
        ('music',trumpet[10000:10000+length]),('nyquist',(-1.)**np.arange(length)),
        ('cancellation',np.resize((-1.)**np.arange(4096)*(1+np.arange(4096)*2e-16),length)),
        ('matched-sign',np.resize(np.sign(h[2::4][::-1]),length)),('subnormal',rng.uniform(-1,1,length)*1e-309)]:
        labels.append(name);blocks.append(np.stack([segment,np.roll(segment,41)],axis=1))
    x=np.concatenate(blocks);x.astype('<f8').tofile(folder/'signals.f64')
    desc=dict(frames_per_signal=length,labels=labels,source_sha256=hashlib.sha256(ogg.read_bytes()).hexdigest(),
              corpus_sha256=hashlib.sha256(x.tobytes()).hexdigest())
    (R/'signals.json').write_text(json.dumps(desc,indent=2)+'\n')
def check(folder,tag,n,l,kinds):
    beta={'beta35':35, 'mac35':35, 'mac36':36}.get(tag,31)
    h=np.fromfile(P/f'L{l}-N{n}-B{beta}.f64','<f8')
    x=np.fromfile(folder/'signals.f64','<f8').reshape(-1,2)
    desc=json.loads((R/'signals.json').read_text())
    length=desc['frames_per_signal'];k=(n-1)//l
    with (R/f'accuracy-{tag}-L{l}-N{n}.csv').open('w') as out:
        wr=csv.writer(out);wr.writerow(['kernel','signal','samples_checked','peak_abs','rms_abs','copy_bit_errors','max_output','checksum'])
        for kind in kinds:
            file=folder/f'{tag}-{l}-{n}-{kind}.raw'
            y=np.fromfile(file,'<f8').reshape(-1,2)
            assert len(y)==(len(x)+k)*l and np.all(np.isfinite(y))
            z=y[k*l//2:k*l//2+len(x)*l:l]
            copy_miss=np.count_nonzero(x.view('u8')!=z.view('u8'))
            assert copy_miss==0
            for j,label in enumerate(desc['labels']+['drain']):
                start=j*length*l
                b=min(len(y),start+length*l)
                # Every checked steady-state output has its entire contributing FIR
                # history within this named signal. Check drain separately.
                a=start if label=="drain" else start+k*l
                assert b>a
                ix=np.unique(np.r_[np.linspace(a,b-1,80,dtype=int),np.arange(a,a+2*l),np.arange(b-2*l,b),a+np.arange(l)+(b-a)//2])
                errors=[res(h,n,x,len(x),l,int(i),ch,y[i,ch]) for i in ix for ch in (0,1)]
                peak=max(map(abs,errors));rms=math.hypot(*errors)/math.sqrt(len(errors))
                wr.writerow([kind,label,len(errors),peak,rms,copy_miss,np.max(abs(y[a:b])),hashlib.sha256(y[a:b].tobytes()).hexdigest()])
if __name__=='__main__':
    if sys.argv[1]=='make':corpus(Path(sys.argv[2]),Path(sys.argv[3]))
    else:check(Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6:])
