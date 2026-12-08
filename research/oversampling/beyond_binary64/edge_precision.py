from common7 import *
from concurrent.futures import ProcessPoolExecutor
TARGETS=(330,360,400,500,600)
def minimums():
    d={}
    for p in T.glob('precision-*.csv.gz'):
        if 'hold3' in p.name:continue
        for r in csv.DictReader(gzip.open(p,'rt')):
            fmt=r['format'];n=int(r['bits'])
            for key in ('wave_rms','peak_s','zero_s','slope_s'):
                v=max(abs(float(r.get(k) or 0)) for k in (('rise0_s','fall0_s') if key=='zero_s' else (key,)))
                if not math.isfinite(v):continue
                ix=(fmt,n,key);d[ix]=max(d.get(ix,0),v*(48000 if key.endswith('_s') else 1))
    result=[]
    for fmt in ('fixed','float'):
        for k in ('wave_rms','peak_s','zero_s','slope_s'):
            for t in TARGETS:
                result.append(dict(fmt=fmt,metric=k,target=t,bits=next((n for n in range(48,130) if d.get((fmt,n,k),1)<10**(-t/20)),None)))
    return result
def run(off):
    s=sig('exact-edge',0);h=grid(s,off);feat=features('exact-edge',0);rows=[]
    for fmt,n in sorted({(r['fmt'],r['bits']) for r in minimums() if r['bits']}):
        e=residual(rounded(h,fmt,n),S,h);r=lab.Residual(e,s.L)
        # Only the four required feature types; evaluate using the same certified gates.
        z=lab.temporal(s,{k:v for k,v in feat.items() if k in ('peak','rise0','fall0','slope')},off,r)
        rows.append(dict(fmt=fmt,bits=n,off=off,wave_rms=np.sqrt(np.mean(e*e)),**z))
    save(f'edge-precision-{off}.csv',rows)
if __name__=='__main__':
    save('precision-thresholds.csv',minimums())
    with ProcessPoolExecutor(max_workers=2) as pool:list(pool.map(run,[0,7,12,15]))
