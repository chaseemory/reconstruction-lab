"""Generate β36 files, enclose their responses, and test genuine nearby shapes."""
import csv
import hashlib
import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy import fft, signal

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent / 'phase1_filter_design'
sys.path.insert(0, str(DESIGN))
from enclose import enclosure
from generate import generate
from temporal import grid


def response(h, nfft, factor):
    values = np.empty(nfft // 2 + 1)
    assert grid(h, len(h), nfft, factor, values)
    return values


def correction(h, nfft, factor):
    z = np.zeros(nfft)
    z[:len(h)] = h
    return fft.rfft(np.roll(z, -(len(h)//2))).real / factor


def effective_delta(h):
    # Use exact dyadic fractions to reconstruct the two effective coefficients
    # from the rounded p, q used in sd.rs (including the final factor of 1/2).
    d = np.zeros_like(h)
    for j in range((len(h)-1)//8):
        a, b = 4*j+1, 4*j+3
        p = Fraction(float(h[a]+h[b]))
        q = Fraction(float(h[a]-h[b]))
        for index, eff in ((a,(p+q)/2),(b,(p-q)/2)):
            err = eff-Fraction(float(h[index]))
            assert Fraction(float(err)) == err
            d[index] = d[-1-index] = float(err)
    return d


def certify():
    folder = HERE/'coefficients'
    folder.mkdir(exist_ok=True)
    rows = []
    for factor, length in ((4,8193),(4,16385),(4,32769),(2,4097),(2,8193),(2,16385)):
        exact = generate(length, factor, 36)
        h = np.asarray(exact, dtype='<f8')
        name = f'L{factor}-N{length}-B36'
        tail = np.array([float(v-float(q)) for v,q in zip(exact,h)],dtype='<f8')
        file=folder/(name+'.f64')
        h.tofile(file)
        tail.tofile(folder/(name+'.tail'))
        if factor==2:
            master=folder/f'L4-N{2*length-1}-B36.f64'
            assert np.array_equal(np.fromfile(master,'<f8')[::2].view('u8'),h.view('u8'))
        if (factor,length)==(4,16385):
            assert file.read_bytes()==(DESIGN/'coefficients'/file.name).read_bytes()
        nfft=64*(length-1)
        ny=nfft//(2*factor)
        values=response(h,nfft,factor)
        delta=effective_delta(h) if factor==4 else None
        for code in (('s4','sd4') if factor==4 else ('s4',)):
            changed=delta if code=='sd4' else np.zeros_like(h)
            v=values+correction(changed,nfft,factor)
            norm=(sum(abs(h))+sum(abs(changed)))/factor
            bound=lambda r:enclosure(r,norm,math.pi/64)
            pb=bound(v[:ny-736+1]); sb=bound(v[ny+736:])
            rows.append(dict(name=name,kernel=code,n=length,l=factor,guard_bins=11.5,
                pass_bound_db=-20*math.log1p(-pb)/math.log(10),stop_lower_db=-20*math.log10(sb),
                changed_taps=int(np.count_nonzero(changed)),largest_coeff_delta=max(abs(changed)),
                data_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
                tail_sha256=hashlib.sha256(tail.tobytes()).hexdigest()))
    (HERE/'beta36-bounds.json').write_text(json.dumps(rows,indent=2)+'\n')


def ensemble(ogg):
    size=65536; nfft=4*size; n=16385
    music=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',ogg,'-ar','48000','-ac','1','-f','f64le','-']),'<f8')[:size]
    inputs={'trumpet':music*signal.windows.tukey(size,.1),'noise':np.random.default_rng(100).normal(size=size)}
    k=np.arange(size//2+1)
    use=k*48000/size <= 24000-11.5*192000/(n-1)
    weights={key:abs(fft.rfft(value)[use])**2 for key,value in inputs.items()}
    for power in weights.values(): power[0]*=.5
    indices=[abs((k[use]+j*size+nfft//2)%nfft-nfft//2) for j in range(4)]
    pulse=abs(fft.rfft(signal.windows.chebwin(53,140),nfft)[:len(k)][use])**2
    pulse[0]*=.5
    deltas=[0.,*np.random.default_rng(731).uniform(-1e-4,1e-4,20)]
    with (HERE/'paired-shapes.csv').open('w',buffering=1) as stream:
        w=csv.writer(stream)
        w.writerow(['beta','delta','pulse_base_energy_db','trumpet_all_images_db','noise_all_images_db','stop_grid_db'])
        for delta in deltas:
            for beta in (35,36):
                h=np.asarray(generate(n,4,beta+float(delta)),dtype='f8')
                er=response(h,nfft,4)
                power=sum(er[i]**2 for i in indices)
                db=lambda power,weight:10*np.log10(np.dot(power,weight)/sum(weight))
                w.writerow([beta,delta,db(er[indices[0]]**2,pulse),
                            db(power,weights['trumpet']),db(power,weights['noise']),
                            -20*np.log10(max(abs(er[nfft//8+184:])))])
if __name__=='__main__':
    mp.mp.dps=80
    certify()
    ensemble(sys.argv[1])
