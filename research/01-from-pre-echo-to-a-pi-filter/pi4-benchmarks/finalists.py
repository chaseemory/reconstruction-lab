"""Final reuse, sliding-window, thermal and two-core operating-envelope trials."""
from matrix import mpd_idle,observe,header
from pathlib import Path
import csv,subprocess,itertools,random,json,sys
def main():
    phase=sys.argv[1];cases=[]
    if phase=='sliding':
        for l in (2,4):
            for n in (8193,16385,32769):
                for kind in ('w4','s2','s4','s8','t8'):
                    for mode in ('single','time'):
                        cases.append((l,n,kind,mode,96000 if l==2 else 48000,600,0,'0'))
        cases*=3;random.Random(40).shuffle(cases)
    else:
        rates=[(44100,2,16385),(48000,2,16385),(44100,4,16385),(48000,4,16385),(88200,2,8193),(96000,2,8193)]
        for rate,l,n in rates:
            cases.append((l,n,sys.argv[l//2+1],'single' if phase=='single-core' else 'time',rate,18000,128,'device'))
        for _ in range(0 if phase=='single-core' else 3):
            cases.append((4,16385,sys.argv[3],'time',48000,45000,128,'device'))
            cases.append((4,32769,sys.argv[3],'time',48000,45000,128,'device'))
    with open(phase+'.csv','w',buffering=1)as f,open(phase+'-environment.jsonl','w',buffering=1)as e:
        w=csv.writer(f);w.writerow(header+['period_frames','late_at_2period','late_at_20ms','min_2period_slack_us','max_required_queue_us'])
        for l,n,kind,mode,rate,count,bands,pace in cases:
            file=Path(f'research/01-from-pre-echo-to-a-pi-filter/filter-design/coefficients/L{l}-N{n}-B35.f64')
            if not file.exists():file=Path(f'fixtures/{l}-{n}.bin')
            if not mpd_idle():raise SystemExit('MPD playback started')
            p=subprocess.Popen(['./interp-lab',str(file),*map(str,(l,rate,128//l,kind,mode,count,bands,pace))],
                               stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            while True:
                try: out,err=p.communicate(timeout=2);break
                except subprocess.TimeoutExpired:
                    e.write(json.dumps([str(file),*observe()])+'\n')
                    if not mpd_idle():p.terminate();p.wait();raise SystemExit('MPD playback started')
            if p.returncode:raise ValueError(err)
            w.writerow(out.strip().split(',')+(err.strip().split(',')[1:] if pace=='device' else ['']*5))
            e.write(json.dumps([str(file),*observe()])+'\n')
if __name__=='__main__':main()
