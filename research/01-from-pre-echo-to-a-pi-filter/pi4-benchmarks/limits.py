"""Bracket the 30%-reserve engineering envelope and the median-throughput limit.
The repeated screen does not certify real-time stability. Confirm the shortlisted
ceiling under the existing period/queue model and production PEQ + output conversion.
"""
import csv,subprocess,random,statistics
from pathlib import Path
from matrix import header,mpd_idle
def main():
    cases=[]
    for rate,l in [(44100,2),(48000,2),(44100,4),(48000,4),(88200,2),(96000,2)]:
        for n in (8193,16385,24577,32769,40961,49153,57345,65537,81921,98305,131073):
            cases.append((rate,l,n))
    cases*=3;random.Random(813).shuffle(cases)
    def row(rate,l,n,blocks,pace):
        if not mpd_idle():raise SystemExit('MPD playback started')
        file=f'fixtures/{l}-{n}.bin'
        a=subprocess.run(['./interp-lab',file,str(l),str(rate),str(128//l),'s4','time',str(blocks),'128',pace],capture_output=True,text=True,check=True)
        return a.stdout.strip().split(',')+(a.stderr.strip().split(',')[1:] if pace=='device' else ['']*5)
    columns=header+['period_frames','late_at_2period','late_at_20ms','min_2period_slack_us','max_required_queue_us']
    rows=[]
    with open('limits.csv','w',buffering=1)as f:
        w=csv.writer(f);w.writerow(columns)
        for rate,l,n in cases:
            r=row(rate,l,n,400,'0');w.writerow(r);rows.append(dict(zip(columns,r)))
    with open('limits-confirm.csv','w',buffering=1)as f:
        w=csv.writer(f);w.writerow(columns)
        for rate,l in sorted(set((rate,l)for rate,l,n in cases)):
            lane=[r for r in rows if (int(r['l']),int(r['rate']))==(l,rate)]
            levels=sorted({int(r['n']) for r in lane})
            candidates=[n for n in levels if statistics.median(float(r['p99_us'])/float(r['budget_us']) for r in lane if int(r['n'])==n)<=.7]
            # Keep the neighbor below as well; moving coefficients and wakeups consume reserve.
            last=levels.index(max(candidates))
            for n in levels[max(0,last-1):last+1]:
                for _ in range(2):w.writerow(row(rate,l,n,6000,'device'))
if __name__=='__main__':main()
