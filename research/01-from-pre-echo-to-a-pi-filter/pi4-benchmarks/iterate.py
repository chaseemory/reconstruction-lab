"""Second physical-hardware round. Starts only when the first matrices finish."""
from matrix import mpd_idle,observe,header
import csv,itertools,json,random,subprocess,time,sys
from pathlib import Path
def run(series):
    cases=[]
    def add(n,l,rate,b,kind,mode,blocks,bands,pace):
        cases.append((n,l,rate,b,kind,mode,blocks,bands,pace))
    if series=='wings':
        for n,l in ((8193,2),(8193,4),(32769,4),(65537,4)):
            for kind in ('t2','t4','t8','w2','w4','w8'):
                for mode in ('single','time'):add(n,l,48000,128//l,kind,mode,500,0,0)
        cases=cases*3
        random.Random(63422).shuffle(cases)
    elif series=='paced':
        for n,l,rate,mode in ((8193,4,48000,'single'),(16385,4,48000,'single'),
                    (32769,4,48000,'time'),(49153,4,48000,'time'),(8193,2,96000,'single'),
                    (16385,2,96000,'time'),(16385,2,48000,'single')):
            add(n,l,rate,128//l,'w4',mode,12000,30,1)
        # Primary sustained run, multiple contiguous windows and telemetry.
        for _ in range(12):add(16385,4,48000,32,'w4','time',15000,128,1)
        for rate,l,n in ((44100,2,16385),(44100,4,16385),(48000,2,16385),(48000,4,16385),(88200,2,16385),(96000,2,16385)):
            add(n,l,rate,128//l,'w4','time',15000,30,1)
    else:raise ValueError(series)
    with open(series+'.csv','w',buffering=1) as f,open(series+'-environment.jsonl','w',buffering=1) as e:
        w=csv.writer(f);w.writerow(header)
        for n,l,rate,b,kind,mode,blocks,bands,pace in cases:
            file=Path(f'research/01-from-pre-echo-to-a-pi-filter/filter-design/coefficients/L{l}-N{n}-B31.f64')
            if not file.exists():file=Path(f'fixtures/{l}-{n}.bin')
            if not mpd_idle():raise SystemExit('MPD playback started')
            cmd=['./interp-lab',str(file),*map(str,(l,rate,b,kind,mode,blocks,bands,pace))]
            p=subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True)
            while True:
                try:
                    result=p.communicate(timeout=2)[0]
                    break
                except subprocess.TimeoutExpired:
                    e.write(json.dumps([str(file),*observe()])+'\n')
                    if not mpd_idle():p.terminate();p.wait();raise SystemExit('MPD playback started')
            if p.returncode:raise ValueError(cmd)
            w.writerow(result.strip().split(','));e.write(json.dumps([str(file),*observe()])+'\n')
if __name__=='__main__':run(sys.argv[1])
