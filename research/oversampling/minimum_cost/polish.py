"""Additional local scans around the lowest-cost knee and the FP64 floor."""
from search import *
def run():
    data=read('screen');seen={(int(r['k']),float(r['beta']),float(r['shape'])) for r in data};jobs=set()
    for k in range(232,243,2):
        for a in (-.125,-.0625,-.03125,0,.03125,.0625,.125):
            for b in np.arange(34.125,35.501,.0625):jobs.add((k,b,a))
    for band in BANDS:
        for guard in [11.5,11.65,11.8]:
            k=2*math.ceil(guard/(1-band))
            for b in np.arange(35.5,37.001,.0625):jobs.add((k,b,0))
    with (D/'screen.csv').open('a',buffering=1) as stream:
        w=csv.DictWriter(stream,data[0].keys(),lineterminator='\n')
        for k,b,a in sorted(jobs-seen):
            w.writerows(screen(k,b,a))
if __name__=='__main__':run()
