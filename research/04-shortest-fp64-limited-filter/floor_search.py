"""Search directly for rarer favorable packed roundings at the -330 dB target."""
from search import *
def run():
    rows=read('screen');seen={(int(r['k']),float(r['beta']),float(r['shape'])) for r in rows}
    with (D/'screen.csv').open('a',buffering=1) as out:
        w=csv.DictWriter(out,rows[0].keys(),lineterminator='\n')
        for band in BANDS:
            stop=False
            for guard,b0 in [(11.70,36.),(12.08,36.75),(12.40,37.75),(12.75,38.),(13.5,39.)]:
                k=2*math.ceil(guard/(1-band))
                for i in range(48):
                    b=b0+i/32
                    if (k,b,0.) in seen:continue
                    ss=screen(k,b,0.);w.writerows(ss);seen.add((k,b,0.))
                    if float(ss[-1]['guard'])<k*(1-band)/2-.08:
                        from verify import audit
                        v=audit(k,b,0.,band,330)
                        if all(max(z['pass_bound'],z['stop_bound'])<=10**(-16.5) for z in v):
                            stop=True;break
                if stop:break
if __name__=='__main__':run()
