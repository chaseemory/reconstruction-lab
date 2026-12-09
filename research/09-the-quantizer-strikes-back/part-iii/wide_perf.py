from pathlib import Path
import csv,subprocess,sys
def main(bankdir,exe,dest):
    rows=[]
    for fs in (384000,768000):
        for bits in (24,32):
            for name in ('deep','bounded18n32','free18n32','shelf18','shelf36'):
                taps=bankdir/f'{name}-{fs}-{bits}.txt'
                if not taps.exists():continue
                for mode in range(3):
                    raw=subprocess.check_output([str(exe),str(fs),str(bits),str(mode),'300',str(taps)],text=True)
                    cpu,p99,p999,mx,sha=raw.strip().split(',')
                    rows.append(dict(fs=fs,bits=bits,policy=name,mode=mode,stereo_frames=300*2048,cpu_pct=cpu,
                                    p99_us=p99,p999_sample_us=p999,max_us=mx,checksum=sha))
                with dest.open('w') as f:
                    w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':main(*(Path(p).resolve() for p in sys.argv[1:]))
