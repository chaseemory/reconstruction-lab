"""Transfer-domain echo, program, transition and ripple measurements."""
from finalists import *
from scipy import fft
from sweep import spectrum as zero_phase
def db(v):return 20*np.log10(max(float(v),1e-300))
def main():
    samples=65536
    trumpet=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/contour-os-trumpet.ogg')
    music=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(trumpet),'-ar','48000','-ac','1','-f','f64le','-']),'<f8')[:samples]*signal.windows.tukey(samples,.1)
    assert len(music)==samples
    rows=[];edges=[];profiles=[]
    for f,choices in candidates().items():
      size=f*samples;ny=samples//2;fs=48000*f
      m=round(.00027*fs)|1
      spectra={'cheb140':zero_phase(signal.windows.chebwin(m,140),1,size)[:ny+1],
               'flat':np.ones(ny+1),'trumpet':fft.rfft(music),
               'edge-burst':np.exp(-.5*((np.arange(ny+1)*48000/samples-23388)/300)**2)}
      bins=np.arange(size//2+1);fold=abs((bins+ny)%samples-ny)
      for b in sorted(set(choices.values())):
       key=name(f,b);h=taps(b,f)
       for mode in ['canonical','direct','rounded']:
        e=np.fromfile(T/(key+'-'+mode+'.temporal'),'<f8');assert 2*(len(e)-1)==size
        # Grid points in the detailed sweep include both band boundaries and Nyquist.
        for g in [22,20,16,12,11.5,10,8,6,4,2,1,.5,.25,.0625,0]:
            j=ny-round(g*samples/K);jj=abs((j+np.arange(f)*samples+size//2)%size-size//2)
            gains=e[jj].copy()
            if g==0:
                # The Nyquist rows report the one-sided limit for each alias.
                gains[jj==ny]+=1;gains[0]-=1
            edges.append(dict(key=key,mode=mode,source_hz=j*48000/samples,base_error=gains[0],worst_image=max(abs(gains[1:])),combined_rss=np.linalg.norm(gains)))
        for fraction in np.arange(0,1,.05):
            l=int(fraction*(ny-184));u=int((fraction+.05)*(ny-184))
            profiles.append(dict(key=key,mode=mode,left_hz=l*48000/samples,right_hz=u*48000/samples,min_error=min(e[l:u+1]),max_error=max(e[l:u+1])))
        for stim,s0 in spectra.items():
         for proj in ['pass','full']:
            s=s0.copy();s[ny]=0
            if proj=='pass':s[ny-184+1:]=0
            base=np.zeros_like(e,dtype=complex);base[:ny+1]=s
            scale=max(abs(fft.irfft(base)));base/=scale;s/=scale
            ideal=fft.irfft(base);orig_rms=np.sqrt(np.mean(ideal**2))
            weights=s[fold].copy()
            weights[(bins%samples)>ny]=np.conj(weights[(bins%samples)>ny])
            for region,er in [('base',base*e),('all',weights*e)]:
                t=fft.fftshift(fft.irfft(er));center=size//2
                peak=abs(t).max();energy=np.dot(t,t)/fs;ratio=np.sqrt(np.mean(t*t))/orig_rms
                # Pulse-relative time distributions apply to centered, even probes.
                pre,post=t[:center-m//2],t[center+m//2+1:]
                lag=np.abs(np.arange(size)-center);cs=np.cumsum(np.bincount(lag,weights=t*t))
                timing={} if stim=='trumpet' else dict(pre_db=db(max(abs(pre))),post_db=db(max(abs(post))),pre_energy=np.dot(pre,pre)/fs,post_energy=np.dot(post,post)/fs,energy50_us=np.searchsorted(cs,cs[-1]*.5)*1e6/fs,energy95_us=np.searchsorted(cs,cs[-1]*.95)*1e6/fs)
                rows.append(dict(key=key,beta=b,factor=f,mode=mode,stimulus=stim,projection=proj,region=region,peak=peak,rms_relative_db=db(ratio),energy_fs2_s=energy,**timing))
    table('temporal',rows);table('transition',edges);table('ripple-profile',profiles)
if __name__=='__main__':main()
