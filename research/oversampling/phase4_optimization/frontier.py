"""Joint centered 4x frontier at 48 kHz. Early timing rows are disambiguated by fixture."""
import csv,json,sys,statistics,math
from pathlib import Path
import numpy as np
from summarize import D,P,R,csvrows
sys.path.insert(0,str(D))
from sweep import spectrum,DB
def stable(n,l,beta):
    j=np.arange(n)-n//2
    sinc=np.zeros(n);use=(j%l)!=0
    sinc[use]=np.sin(np.pi*(np.abs(j[use])%(2*l))/l)/(np.pi*np.abs(j[use])/l)
    sinc[n//2]=1
    return sinc*np.kaiser(n,beta)
def main():
    early=csvrows(P/'screen.csv')
    env=[json.loads(v)for v in (P/'screen-environment.jsonl').read_text().splitlines()]
    time={}
    for v,e in zip(early,env):
        if 'strict' not in e[0] and v['kernel']=='t4' and v['block']=='32':
            time.setdefault((int(v['n']),v['split']),[]).append(float(v['p50_us']))
    rows=[]
    for n in (513,1025,2049,4097,8193,16385,32769,65537):
        sz=32*(n-1);ny=sz//8
        for target in (160,180,200,220,240,260,280):
            # Fine Kaiser screen near the candidate minimum width.
            init={160:17,180:19.125,200:21.375,220:23.5,240:25.875,260:28.125,280:30.375}[target]
            candidates=[]
            for beta in np.arange(init-.5,init+.51,.125):
                h=stable(n,4,beta);v=spectrum(h,4,sz)
                p=np.maximum.accumulate(abs(v[:ny+1]-1))
                s=np.maximum.accumulate(abs(v[ny:][::-1]))[::-1]
                tol=10**(-target/20)
                ix=np.searchsorted(p,tol,'right')-1
                iz=len(s)-np.searchsorted(s[::-1],tol,'right')
                g=max(ny-ix,iz)
                if g>ny:continue
                # Last bin is the limit from below. Count all three images.
                k=np.arange(ny+1);power=(v[:ny+1]-1)**2
                for j in (1,2,3):power+=v[abs((k+j*sz//4+sz//2)%sz-sz//2)]**2
                candidates.append(dict(n=n,target_db=target,beta=beta,guard_hz=g*192000/sz,
                    preserved_pct=100*(ny-g)/ny,pass_db=DB*p[ny-g],stop_atten_db=-20*np.log10(s[g]),
                    stop_mean_square=float(np.mean(v[ny+g:]**2)),
                    white_rms_residual=float(np.sqrt(np.trapezoid(power)/ny)),
                    direct_equivalent_gmac_s=.75*(n-1)*96000/1e9,delay_ms=500*(n-1)/192000,
                    native_t4_single_us=statistics.median(time[n,'single']),
                    native_t4_two_us=statistics.median(time[n,'time']) if (n,'time')in time else None))
            rows.append(min(candidates,key=lambda v:(v['guard_hz'],-v['stop_atten_db'])))
    with (R/'joint-frontier.csv').open('w')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
