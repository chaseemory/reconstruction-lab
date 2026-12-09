"""Common grids, stored effective section response and archived reference banks."""
from pathlib import Path
import csv
import json
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
III = HERE.parent / 'part-iii'
sys.path.insert(0, str(III))
from stability import policies
from study import db, radius

RATES = (705600, 768000)
EDGES = (0, 20000, 30000, 40000, 50000, 60000, 80000, 160000)
TRAIN = ((40000, 2), (80000, 4))
HOLDOUT = ((55000, 3), (110000, 2), (120000, 4))

def save(name, records):
    records = list(records)
    with (HERE/name).open('w') as stream:
        writer = csv.DictWriter(stream, list(dict.fromkeys(k for r in records for k in r)), lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

def references(fs, bits):
    result = {name: s for name, rate, b, s in policies(False) if rate == fs and b == bits}
    for r in json.loads((III/'free-sos.json').read_text()):
        if r['fs'] == fs and r['policy'] in ('free18n32','free18n48') and (r['ceiling']==0 or r['policy']=='free18n48'):
            result[r['policy'] + (f"_guard{r['ceiling']}" if r['ceiling'] else '')] = np.array(r['sos'])
    return result

def grid(fs, counts):
    edges = (*EDGES, fs/2)
    widths = np.diff(edges)/np.asarray(counts)
    f = np.concatenate([a+(np.arange(n)+0.5)*d for a,n,d in zip(edges,counts,widths)])
    mass = np.repeat(widths,counts)/(fs/2)
    return f,mass

def effective(s,f,fs):
    # Evaluate actual rounded numerator deltas added to the stored denominator.
    # (1 + a*z + d*z²) + delta_b*z + delta_c*z², in long double.
    z=np.exp(np.clongdouble(-2j)*np.arccos(np.longdouble(-1))*f.astype(np.longdouble)/fs)
    h=np.ones_like(z)
    for b,c,a,d in s:
        numerator=1+z*(np.longdouble(a)+np.longdouble(b-a)+z*(np.longdouble(d)+np.longdouble(c-d)))
        h*=numerator/(1+z*(a+z*d))
    return np.asarray(abs(h)**2,dtype=float)

def lowpass(f,fc,n):
    return 1/(1+(f/fc)**(2*n))

def weights(name,f,fs):
    if name=='energy':return np.ones_like(f)
    if name=='distance':return 0.12+np.exp(-f/50000)
    # Normalize each downstream response by its equivalent noise bandwidth.
    dense=np.linspace(0,fs/2,1025)
    return 0.20+sum(lowpass(f,fc,n)/np.trapezoid(lowpass(dense,fc,n),dense/(fs/2)) for fc,n in TRAIN)/len(TRAIN)

def protection(f,name):
    if name=='soft':return np.exp(-(np.maximum(f-20000,0)/1600)**2)
    return (f<20000).astype(float)

def order(s):
    return sum(1+int(c!=0 or d!=0) for _,c,_,d in s)

def band_key(a,z,fs):
    return f'band_{a//1000}_nyquist' if z==fs/2 else f'band_{int(a/1000)}_{int(z/1000)}'

def summary(s,fs,b):
    f,mass=grid(fs,[2048]*8)
    power=effective(s,f,fs)
    base=-20*b*np.log10(2)
    parts={}
    for a,e in zip(EDGES,(*EDGES[1:],fs/2)):
        q=(f>=a)&(f<e)
        parts[band_key(a,e,fs)]=base+db(np.dot(mass[q],power[q]))
    edges=np.array([*EDGES,fs/2.])
    pe=np.maximum(np.max(power),np.max(effective(s,edges,fs)))
    for fc,n in (*TRAIN,*HOLDOUT):
        parts[f'lp{fc//1000}_{n}']=base+db(np.dot(mass,power*lowpass(f,fc,n)))
    return dict(order=order(s),audio=parts['band_0_20'],total=base+db(mass@power),peak=db(pe),
                radius=radius(s),gain40=db(effective(s,np.array([40000.]),fs)[0]),**parts)
