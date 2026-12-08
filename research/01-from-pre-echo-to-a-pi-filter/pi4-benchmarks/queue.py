"""Run native processing against a model of the existing ALSA period, with live PEQ edits."""
import csv,os,subprocess,sys,json
from pathlib import Path
from matrix import mpd_idle,observe,header
def main():
    series=sys.argv[1];cases=[]
    if series=='queue':
        for l,rate in [(4,48000),(4,44100),(2,44100),(2,48000),(2,88200),(2,96000)]:
            for n in ((8193,16385,32769,49153,65537) if (l,rate)==(4,48000) else (8193,16385,32769)):
                for kind in (('w4','t8') if n>=32769 and rate==48000 and l==4 else ('w4',)):
                    cases.append((l,rate,n,kind,'time',30,9000))
        for _ in range(6):cases.append((4,48000,16385,'w4','time',128,30000))
    else:
        for _ in range(3):
            for n,split in ((8193,'single'),(32769,'time'),(49153,'time')):
                cases.append((4,48000,n,'w4',split,128,30000))
    with open(series+'.csv','w',buffering=1) as f,open(series+'-environment.jsonl','w',buffering=1) as e:
        w=csv.writer(f);w.writerow(header+['period_frames','late_at_2period','late_at_20ms','min_2period_slack_us','max_required_queue_us'])
        for ix,(l,rate,n,kind,split,bands,count) in enumerate(cases):
            if not mpd_idle():raise SystemExit('MPD playback started')
            file=Path(f'research/01-from-pre-echo-to-a-pi-filter/filter-design/coefficients/L{l}-N{n}-B31.f64')
            if not file.exists():file=Path(f'fixtures/{l}-{n}.bin')
            env=os.environ.copy()
            if series=='queue' and ix==len(cases)-1:env['CONTOUR_LAB_TRACE']='representative-trace.csv'
            p=subprocess.Popen(['./interp-lab',str(file),*map(str,(l,rate,128//l,kind,split,count,bands,'device'))],
                               text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
            while True:
                try:
                    out,err=p.communicate(timeout=2);break
                except subprocess.TimeoutExpired:
                    e.write(json.dumps([str(file),*observe()])+'\n')
                    if not mpd_idle():p.terminate();p.wait();raise SystemExit('MPD playback started')
            if p.returncode:raise ValueError(err)
            vals=err.strip().split(',');assert vals[0]=='queue'
            w.writerow(out.strip().split(',')+vals[1:])
if __name__=='__main__':main()
