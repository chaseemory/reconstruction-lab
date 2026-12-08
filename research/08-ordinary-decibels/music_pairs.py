"""Direct matched residual against Standard and source-band characterization."""
from filters import *
def main(manifest):
    rows=[];inputs=[]
    n=262144;sel=slice(n*2,n*14)
    for i,t in enumerate(json.loads(Path(manifest).read_text())):
        fs=int(t['sample_rate'])
        raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t['start']),'-i',t['path'],'-t','8','-map','0:a:0','-f','f64le','-'])
        x=np.frombuffer(raw,'<f8').reshape(-1,2)[:n];a=x*signal.windows.tukey(n,.125)[:,None]*.5
        for ch in (0,1):
            z=fft.rfft(a[:,ch]);freq=fft.rfftfreq(n,1/fs)
            inputs.append(dict(id=i,channel=ch,fs=fs,crest_db=db(max(abs(a[:,ch]))/rms(a[:,ch])),over18k_energy_fraction=sum(abs(z[freq>=18000])**2)/sum(abs(z)**2),over20k_energy_fraction=sum(abs(z[freq>=20000])**2)/sum(abs(z)**2),over_standard_band_fraction=sum(abs(z[freq>=fs*.9809/2])**2)/sum(abs(z)**2)))
            for mode,hz in [('original',fs/2),('15k',15000),('20k',20000)]:
                # Match music.py's binary rounding when preparing projected PCM.
                xx=a[:,ch].copy() if mode=='original' else fft.irfft(np.where(freq<=hz,fft.rfft(x[:,ch]*signal.windows.tukey(n,.125)),0))*.5
                std=render(banks()['Standard'],xx,fs)[sel]
                for name,m in banks().items():
                    y=std if name=='Standard' else render(m,xx,fs)[sel]
                    delta=y-std
                    rows.append(dict(id=i,channel=ch,fs=fs,mode=mode,name=name,rms=rms(delta),peak=max(abs(delta)),relative_db=db(rms(delta)/rms(std)),unpadded_above_fullscale=int(sum(abs(y)>.5))))
    save('music-vs-standard.csv',rows);save('source-band-energy.csv',inputs)
if __name__=='__main__':main(sys.argv[1])
