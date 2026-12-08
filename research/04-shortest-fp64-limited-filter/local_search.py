"""Fine beta and length neighborhoods, including harder near-floor searches."""
from search import *
def local():
    data=read('screen');seen={(int(r['k']),float(r['beta']),float(r['shape'])) for r in data}
    jobs=set()
    for band in BANDS:
        # Search measured leading guard near the -320 dB window skirt.
        k0=2*round(11.13/(1-band))
        for k in range(k0-4,k0+7,2):
            for beta in (34.75,34.875,35.,35.125,35.25,35.375,35.5):
                jobs.add((k,beta,0.))
        # Denser two-parameter window exploration at the inexpensive lower edge.
        if band==BANDS[0]:
            for k in range(232,247,2):
                for beta in np.arange(34.,36.51,.25):
                    for a in (-.125,-.0625,.0625,.125):jobs.add((k,beta,a))
        for k in [2*round(11.9/(1-band)),2*round(12.6/(1-band))]:
            for beta in np.arange(36.,39.51,.125):jobs.add((k,beta,0.))
    with (D/'screen.csv').open('a',buffering=1) as stream:
        w=csv.DictWriter(stream,data[0].keys(),lineterminator='\n')
        for k,b,a in sorted(jobs-seen):
            w.writerows(screen(k,b,a))
if __name__=='__main__':local()
