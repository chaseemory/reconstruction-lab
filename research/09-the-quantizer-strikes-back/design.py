"""Search monic FIR and rational NTFs. Frequencies in Hz, amplitudes relative to full-scale peak."""
from pathlib import Path
import csv, json, functools, warnings
import numpy as np
from scipy import signal,special
from scipy.signal._filter_design import _ellipdeg

D=Path(__file__).resolve().parent
rates=(176400,192000,352800,384000,705600,768000)
guards=(20000,30000,40000,60000,80000)
caps=(3,6,12,18,24,36,1000)
targets=(-200,-240,-280,-300,-320,-330,-340)

def save(file,rows):
    rows=list(rows)
    with (D/file).open('w') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def read(file):
    with (D/file).open() as f:return list(csv.DictReader(f))

def db(x):
    with np.errstate(divide='ignore'):return 10*np.log10(x)

def flat(fs,b):
    return -20*b*np.log10(2)+10*np.log10(40000/fs)

@functools.lru_cache(None)
def proto(n,rp,rs):
    z,p,_=signal.ellipap(n,rp,rs)
    m=_ellipdeg(n,np.expm1(rp*np.log(10)/10)/np.expm1(rs*np.log(10)/10))
    return z,p,np.sqrt(m)

def bank(fs,n,kind,rp=1,rs=120):
    if n==0:return np.empty((0,4))
    if kind in ('dc','cheb-fir','legendre-fir'):
        if kind=='dc':ang=np.zeros(n)
        elif kind=='cheb-fir':ang=np.cos((np.arange(n)+.5)*np.pi/n)
        else:ang=special.roots_legendre(n)[0]
        z=np.exp(2j*np.pi*20000/fs*ang)
        # Build each conjugate pair directly; odd orders have one DC zero.
        return np.array([[-2*np.cos(2*np.pi*20000/fs*a),1,0,0] for a in ang[:n//2]]+([[-1,0,0,0]] if n%2 else []))
    if kind=='cheb2':
        z,p,_=signal.cheby2(n,rs,20000,btype='highpass',fs=fs,output='zpk')
    else:
        z,p,k=proto(n,rp,rs)
        w=np.tan(np.pi*20000/fs)/k
        z=np.r_[(z+w)/(z-w),np.ones(n-len(z))]
        p=(p+w)/(p-w)
    s=signal.zpk2sos(z,p,1)
    return np.ascontiguousarray(s[:,[1,2,4,5]])

def transfer(s,f,fs):
    z=np.exp(-2j*np.pi*np.asarray(f)/fs);v=np.ones_like(z)
    for b,c,a,d in s:v*=((c*z+b)*z+1)/((d*z+a)*z+1)
    return v

def evaluate(s,fs,steps):
    edges=[0,*guards,fs/2]
    f=np.concatenate([np.linspace(l,r,steps+1)[:-1] for l,r in zip(edges,edges[1:])]+[[fs/2]])
    power=abs(transfer(s,f,fs))**2
    blocks=np.lib.stride_tricks.sliding_window_view(power,steps+1)[::steps]
    avg=np.trapezoid(blocks,dx=1/steps,axis=1)
    out=dict(suppression=db(avg[0]),total_gain=db(sum(avg*np.diff(edges))/(fs/2)),peak_gain=db(max(power)),
             peak_hz=f[np.argmax(power)],audible_peak=db(max(blocks[0])))
    for j,g in enumerate(guards):out['guard'+str(g)]=db(max(power[:(j+1)*steps+1]))
    return out

def search():
    rows=[]
    for fs in rates:
        rows.append(dict(fs=fs,n=0,kind='unshaped',rp=0,rs=0,**evaluate([],fs,96)))
        for n in range(1,27):
            variants=[(k,0,0) for k in ('dc','cheb-fir','legendre-fir')]
            for rs in range(40,261,10):
                variants.append(('cheb2',0,rs))
                if n>=2:variants.extend(('elliptic',rp,rs) for rp in (.1,1,6))
            for k,rp,rs in variants:
                s=bank(fs,n,k,rp,rs)
                rows.append(dict(fs=fs,n=n,kind=k,rp=rp,rs=rs,**evaluate(s,fs,96)))
    save('screen.csv',rows)
    return rows

def main():
    rows=search();grid=[];cost=[];choices=[]
    for fs in rates:
        pool=[r for r in rows if r['fs']==fs]
        for bits in (24,32):
            for guard in guards:
                eligible=[r for r in pool if r['n']==0 or r['guard'+str(guard)]<=-.01]
                for cap in caps:
                    ok=[r for r in eligible if r['peak_gain']<=cap]
                    if not ok:continue
                    win=min(ok,key=lambda r:r['suppression'])
                    grid.append(dict(bits=bits,guard=guard,cap=cap,predicted=flat(fs,bits)+win['suppression'],**win))
                for target in targets:
                    ok=[r for r in eligible if flat(fs,bits)+r['suppression']<=target]
                    if not ok:continue
                    for objective in ('order','peak'):
                        win=min(ok,key=lambda r:(r['n'],r['peak_gain']) if objective=='order' else (r['peak_gain'],r['n']))
                        cost.append(dict(bits=bits,guard=guard,target=target,objective=objective,predicted=flat(fs,bits)+win['suppression'],**win))
            # Sampled frontier with a 4 dB audible reserve. Select lowest order
            # within 4 dB of the best peak gain in the searched set.
            ok=[r for r in pool if r['guard40000']<=-.1 and flat(fs,bits)+r['suppression']<=-334]
            if ok:
                cap=min(r['peak_gain'] for r in ok)+4
                win=min((r for r in ok if r['peak_gain']<=cap),key=lambda r:(r['n'],r['peak_gain']))
                s=bank(fs,win['n'],win['kind'],win['rp'],win['rs'])
                choices.append({**win,**evaluate(s,fs,8192),"bits":bits,"sos":s.tolist()})
    save('frontier.csv',grid);save('order-cost.csv',cost)
    (D/'selected.json').write_text(json.dumps(choices,indent=2)+'\n')
    save('jensen.csv',(dict(fs=fs,bits=b,target=t,guard=g,min_peak_db=max(0,(flat(fs,b)-t)*20000/(fs/2-g))) for fs in rates for b in (24,32) for t in targets for g in guards))
if __name__=='__main__':main()
