"""Reuse the Chebyshev pulse and spectral projection from 03-one-prototype-for-2x-4x-8x-and-16x/probes.py."""
from families import *
from scipy import signal
import sys
def run():
    N=16384
    audio=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',sys.argv[1],'-ar','48000','-ac','1','-f','f64le','-']),'<f8')[:N]*signal.windows.tukey(N,.1)
    rows=[];edges=[]
    for label,band,k,b,a in profiles():
        ds=design(k,b,a)
        for f in FACTORS:
            h,q,hi,lo,c=subsets(ds,f);m=N*f;ny=N//2;fs=48000*f
            er=response(hi,lo,f,m);idx=np.arange(m//2+1);fold=abs((idx+ny)%N-ny)
            width=round(.00027*fs)|1
            pulse=np.zeros(m);pulse[:width]=signal.windows.chebwin(width,140)
            spec=fft.rfft(np.roll(pulse,-(width//2))).real[:ny+1]
            for frac in [band,(1+band)/2,1-(1-band)/4,1-(1-band)/8,1-(1-band)/16,1.]:
                j=round(ny*frac);bins=abs((j+np.arange(f)*N+m//2)%m-m//2)
                gains=er[bins].copy()
                if j==ny:gains[bins==ny]+=1;gains[0]-=1
                edges.append(dict(profile=label,factor=f,source_fraction=j/ny,base_attenuation_db=db(1+gains[0]),base_error=gains[0],max_image_db=db(max(abs(gains[1:]))),rss=np.linalg.norm(gains)))
            for stim,s0 in [('cheb140',spec),('trumpet',fft.rfft(audio)),('flat',np.ones(ny+1))]:
                for name,cut in [('own',band),('common',BANDS[0]),('full',1.)]:
                    s=s0.copy();s[ny]=0;s[1+int(ny*cut):]=0
                    base=np.zeros(len(er),complex);base[:ny+1]=s
                    scale=max(abs(fft.irfft(base)));base/=scale
                    weights=s[fold]/scale;weights[(idx%N)>ny]=np.conj(weights[(idx%N)>ny])
                    for region,spectrum in [('base',base*er),('images',np.where(idx>ny,weights*er,0)),('all',weights*er)]:
                        y=fft.fftshift(fft.irfft(spectrum));mid=m//2
                        pre=y[:mid-width//2];post=y[mid+width//2+1:];lag=abs(idx[0]-np.arange(m)+mid)
                        en=np.cumsum(np.bincount(lag,weights=y*y))
                        rows.append(dict(profile=label,factor=f,projection=name,stimulus=stim,region=region,peak_db=db(max(abs(y))),pre_db=db(max(abs(pre))),post_db=db(max(abs(post))),rms_db=db(np.sqrt(np.mean(y*y))),energy=np.dot(y,y)/fs,pre_energy=np.dot(pre,pre)/fs,post_energy=np.dot(post,post)/fs,radius95_us=np.searchsorted(en,.95*en[-1])*1e6/fs))
    table('echo',rows);table('transition',edges)
if __name__=='__main__':run()
