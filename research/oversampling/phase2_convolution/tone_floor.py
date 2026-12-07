"""Measure realized coherent passband error and images using high-precision bin DFTs."""
import csv,subprocess,tempfile
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy import fft
from accuracy import R,P
def main():
    l=4;n=16385;period=4096
    file=P/f'L{l}-N{n}-B35.f64';mp.mp.dps=60
    roots=[mp.expjpi(-2*mp.mpf(i)/(period*l)) for i in range(period*l)]
    def dft(x,bin):
        stride=period*l//len(x)
        r=mp.mpc(0)
        for i,v in enumerate(x):r+=float(v)*roots[(i*stride*bin)%(period*l)]
        return r/len(x)
    with tempfile.TemporaryDirectory()as tmp,(R/'coherent-tones.csv').open('w')as out:
        folder=Path(tmp)
        wr=csv.writer(out);wr.writerow(['kernel','source_hz','input_bin','baseband_gain_minus_one','baseband_phase_rad','max_image_db','rms_combined_relative','amp','period_input_frames','dc_images_relative'])
        for k in (0,85,1601,2020,2036,2044,2047):
            one=.75*np.cos(2*np.pi*((k*np.arange(period))%period)/period)
            s=np.tile(one,3);np.stack([s,s],axis=1).tofile(folder/'input')
            ref=dft(one,k)
            for kind in ('t8','s4','kahan'):
                subprocess.run([R/'target/release/signal',file,str(l),folder/'input',kind,'32',folder/'y'],check=True)
                # Integral number of cycles after the filter has filled. Undo the causal delay.
                y=np.fromfile(folder/'y','<f8').reshape(-1,2)[period*l:2*period*l,0]
                components=[]
                for j in range(l):
                    b=k+j*period
                    z=dft(y,b)/ref*mp.expjpi(2*mp.mpf(b)*(n//2)/(period*l))
                    components.append(z)
                image=max(map(abs,components[1:]))
                err=mp.sqrt(abs(components[0]-1)**2+sum(abs(v)**2 for v in components[1:]))
                wr.writerow([kind,k*48000/period,k,float(abs(components[0])-1),float(mp.arg(components[0])),
                              float(20*mp.log10(image)) if image else '-inf',float(err),.75,period,
                              ' '.join(str(float(abs(z)))for z in components[1:]) if not k else ''])
if __name__=='__main__':main()
