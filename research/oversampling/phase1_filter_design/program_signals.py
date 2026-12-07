"""Ideal-interpolator residuals on deterministic, delay-aligned periodic program signals."""
import csv,subprocess,sys
from pathlib import Path
import numpy as np
from scipy import fft,signal
from temporal import grid
from sweep import ROOT
def main(ogg):
    fs=48000;l=4;size=65536;total=size*l;t=np.arange(size)/fs;f=fft.rfftfreq(size,1/fs)
    trumpet=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(ogg),'-ar',str(fs),'-ac','1','-f','f64le','-']),'<f8')[:size]
    rng=np.random.default_rng(100);window=signal.windows.tukey(size,.1)
    noise=rng.normal(size=size)
    signals=[('recorded-trumpet',trumpet*window),('white-noise',noise),
             ('sweep',window*signal.chirp(t,20,t[-1],23999,method='logarithmic')),
             ('multitone',sum(np.cos(2*np.pi*k*np.arange(size)/size) for k in (71,5101,17030,32250))),
             ('near-nyquist',np.cos(2*np.pi*(size//2-1)*np.arange(size)/size))]
    with (ROOT/'program_residual.csv').open('w')as out:
        w=csv.writer(out);w.writerow(['beta','signal','projection','input_samples','peak_input','peak_output','rms_desired_relative_db','rms_images_relative_db','rms_total_relative_db','peak_total_absolute'])
        for beta in (31,35,36):
            h=np.fromfile(ROOT/f'coefficients/L4-N16385-B{beta}.f64','<f8')
            err=np.empty(total//2+1);assert grid(h,len(h),total,l,err)
            for name,s in signals:
                for projection in ('full','pass'):
                    if name=='near-nyquist' and projection=='pass':continue
                    x=fft.fft(s)
                    x[size//2]=0
                    if projection=='pass':
                        cutoff=24000-(10.25 if beta==31 else 11.5)*192000/16384
                        x[np.abs(fft.fftfreq(size,1/fs))>cutoff]=0
                    x/=max(abs(fft.ifft(x).real))
                    bins=np.arange(len(err))
                    desired=bins<size//2
                    images=~desired
                    reference=l*x[bins%size]*desired
                    delta=l*x[bins%size]*err
                    ideal=fft.irfft(reference);den=np.linalg.norm(ideal)
                    rd=fft.irfft(delta*desired);ri=fft.irfft(delta*images)
                    residual=rd+ri
                    db=lambda z:20*np.log10(max(np.linalg.norm(z)/den,1e-300))
                    w.writerow([beta,name,projection,size,1,np.max(abs(ideal+residual)),db(rd),db(ri),db(residual),max(abs(residual))])
if __name__=='__main__':main(Path(sys.argv[1]))
