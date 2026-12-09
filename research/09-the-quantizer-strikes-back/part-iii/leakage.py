"""Candidate-specific edge and ultrasonic calibration, with amplitudes set by the stored NTF."""
from highmeter import *
from study import transfer,flat
from free_qual import selected
from pathlib import Path
import tempfile
def main():
    records=[]
    with tempfile.TemporaryDirectory() as d:
        spec=Path(d)/'spectrum.txt'
        for name,fs,b,s in list(candidates())+list(selected()):
            if name not in ('deep','shelf18','shelf24','shelf36','free18n32','free18n48','bounded18n32'):continue
            hz=20000+np.array([.71,2.39,5.83,11.37,25.41,58.3,113.7,239.61,501.4,1003.2,2013.7,4041.3,8183.1,16273.6,23791.7,43922.3,
                                 .4*(fs/2-20000),.73*(fs/2-20000),.96*(fs/2-20000)])
            hz=np.sort(hz);width=np.diff(np.r_[20000,.5*(hz[:-1]+hz[1:]),fs/2])
            amp=2.**-b*np.sqrt(2*width/(fs/2))*abs(transfer(s,hz,fs))
            expected=float(flat(fs,b)+metrics(s,fs,16384)['audio_gain'])
            for n in (16384,131072):
                for inject in [False,True]:
                    tones=np.column_stack([hz,amp,np.random.default_rng(194).uniform(0,6.28,len(hz))])
                    if inject:tones=np.vstack([tones,[3317.17,np.sqrt(2)*10**(expected/20),.183]])
                    np.savetxt(spec,tones,fmt='%.17g')
                    val=float(subprocess.check_output(['/tmp/ix3/meter',str(n),str(fs),'1',str(spec)]).decode().split()[0])
                    records.append(dict(policy=name,fs=fs,bits=b,n=n,audio_injected=inject,predicted_audio=expected,
                                measured=val,difference_from_target=val-expected,carrier_rms_dbfs=10*np.log10(sum(amp**2)/2)))
            save('candidate-meter.csv',records)
if __name__=='__main__':main()
