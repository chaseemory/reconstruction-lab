from filters import *
from music_reference import reference
from pcm import codes,draws,summarize,bins,hist_add
from scipy.io import wavfile
from collections import Counter
import argparse
def wav24(path,fs,ints):
    # WAV extensible is unnecessary for packed little-endian PCM stereo.
    import wave
    z=ints.astype('<i4').view('u1').reshape(-1,4)[:,:3].copy()
    with wave.open(str(path),'wb') as f:f.setparams((2,3,int(fs),0,'NONE',''));f.writeframes(z.tobytes())
def main():
    parser=argparse.ArgumentParser();parser.add_argument('manifest');parser.add_argument('private_folder');args=parser.parse_args()
    dest=Path(args.private_folder);dest.mkdir(exist_ok=True,parents=True)
    summaries=[];bands=[];times=[];digits=[];probes=[];logs=[];histograms=[];all_psd=[]
    tracks=json.loads(Path(args.manifest).read_text());n=262144;select=slice(n//8*16,7*n//8*16)
    for i,t in enumerate(tracks):
        path=t['path'];fs=int(t['sample_rate'])
        raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t['start']),'-i',path,'-frames:a',str(n),'-t','8','-map','0:a:0','-f','f64le','-'])
        x=np.frombuffer(raw,'<f8').reshape(-1,2)[:n];assert len(x)==n
        probes.append(dict(id=i,rate=fs,codec=t['codec_name'],start_s=t['start'],frames=n,decoded_sha256=hashlib.sha256(x.tobytes()).hexdigest()))
        listen=i==len(tracks)-1;renders={}
        for mode in ('original','15k','20k'):
            z=x*signal.windows.tukey(n,.125)[:,None]
            if mode!='original':
                spec=fft.rfft(z,axis=0);spec[fft.rfftfreq(n,1/fs)>int(mode[:-1])*1000]=0;z=fft.irfft(spec,n=n,axis=0)
            # A single common gain allows for source overshoot in every path including SoX.
            z*=.5
            for ch in range(2):
                xx=z[:,ch].copy();high,tail=reference(xx);ideal=high[select];lo=tail[select]
                std=render(banks()['Standard'],xx,fs)[select];seed=81823+10*i+ch
                for name,m in banks().items():
                    y=std if name=='Standard' else render(m,xx,fs)[select]
                    e=(y-ideal)-lo
                    fq,ps=signal.welch(e,fs=fs*16,nperseg=8192)
                    dd=fq[1]-fq[0];power=dd*ps
                    all_psd.append(ps)
                    summaries.append(dict(id=i,channel=ch,fs=fs,mode=mode,name=name,rms=rms(e),peak=max(abs(e)),relative_db=db(rms(e)/rms(ideal)),base_rms=np.sqrt(sum(power[fq<=fs/2])),image_rms=np.sqrt(sum(power[fq>fs/2])),source_peak=max(abs(xx[n//8:7*n//8])),out_peak=max(abs(y)),intersample_gain_db=db(max(abs(y))/max(abs(xx[n//8:7*n//8])))))
                    for j in range(-1,16):
                        a=0 if j==-1 else 16*2**j;b=16*2**(j+1)
                        if a>=fs*8:continue
                        bands.append(dict(id=i,channel=ch,mode=mode,name=name,low=a,high=min(fs*8,b),energy=sum(power[(fq>=a)&(fq<b)])))
                    wsize=fs*16//10
                    for a in range(0,len(e),wsize):
                        v=e[a:a+wsize];times.append(dict(id=i,channel=ch,mode=mode,name=name,start=a/(16*fs),rms=rms(v),peak=max(abs(v))))
                    # Same stratified music frames for every candidate, both references and depths.
                    idx=np.arange(ch,len(e),31);d=draws(seed,len(idx))
                    for bits in (24,32):
                        have=codes(y[idx],0,d,bits)
                        for key,gold,low in [('Standard',std,0),('ideal',ideal,lo[idx])]:
                            diff=have-codes(gold[idx],low,d,bits);cnt=Counter();hist_add(cnt,diff)
                            stats=summarize(cnt)
                            digits.append(dict(id=i,channel=ch,mode=mode,name=name,reference=key,bits=bits,rms_dbfs=db(np.ldexp(stats['all_rms'],1-bits)),peak_dbfs=db(np.ldexp(float(stats['max_abs']),1-bits)),**stats))
                            for k,v in bins(cnt).items():histograms.append(dict(id=i,channel=ch,mode=mode,name=name,reference=key,bits=bits,signed_bin=k,count=v))
                    if listen and mode=='original' and name in ('Standard','sharp-L','sharp-M','slow-L','SoX'):
                        renders.setdefault(name,[]).append(y.copy())
        np.savez_compressed(D/'music-psd.npz',psd=np.array(all_psd))
        if listen:
            keys=list(renders);np.random.default_rng(802147).shuffle(keys)
            dr=draws(872163,len(std)*2).reshape(-1,2)
            ints={}
            for j,key in enumerate(keys):
                stereo=np.stack(renders[key],axis=1);ints[key]=codes(stereo,0,dr,24)
                assert max(abs(stereo.flatten()))<.99
                wav24(dest/f'{chr(65+j)}.wav',16*fs,ints[key])
            for l,r in [('sharp-L','Standard'),('sharp-M','sharp-L'),('slow-L','Standard'),('SoX','Standard')]:
                # Exact difference between the two final delivered integers, unity gain.
                v=ints[l]-ints[r];assert abs(v).max()<2**23
                wav24(dest/f'residual-{l}-minus-{r}.wav',16*fs,v)
            (dest/'KEY.txt').write_text('\n'.join(f'{chr(65+j)} = {key}' for j,key in enumerate(keys))+f'\nSource: {path}\nCommon gain 0.5. Residual gain 1.\n')
        print(i,fs,flush=True)
        for file,rows in [('music.csv',summaries),('music-bands.csv',bands),('music-time.csv',times),('music-pcm.csv',digits),('music-pcm-bins.csv',histograms),('music-sources.csv',probes)]:save(file,rows)
if __name__=='__main__':main()
