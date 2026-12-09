"""Select four cross-rate families and one matched historical-error control."""
from shared import *
from optimize import solve
from stability import certificate
from guard import certify
from scipy.special import roots_legendre
import mpmath as mp

def independently_integrated(s,fs,b,n=192):
    mp.mp.dps=65
    nodes,weights=roots_legendre(n)
    sos=[tuple(mp.mpf(float(x)) for x in (a,d,b-a,c-d)) for b,c,a,d in s]
    power=[]
    for x in nodes:
        z=mp.exp(-2j*mp.pi*(1+float(x))*10000/fs)
        h=mp.fprod((1+(a+u)*z+(d+v)*z*z)/(1+a*z+d*z*z) for a,d,u,v in sos)
        power.append(abs(h)**2)
    return float(10*mp.log10(mp.fdot(weights,power)*20000/fs))-20*b*np.log10(2)

FAMILIES=[('reach14','reach','cheb14',-360),('reach400','reach','deep',-400),
          ('ensemble420','ensemble','deep',-420),('ensemble31','ensemble','free18n32',-420)]

def main():
    raw=json.loads((HERE/'search-banks.json').read_text())
    rows=[];sections=[];banks=[]
    for fs in RATES:
        hist=references(fs,32)['deep']
        new={label:np.array(next(r['sos'] for r in raw if (r['fs'],r['objective'],r['start'],r['target'])==
                  (fs,family,start,t))) for label,family,start,t in FAMILIES}
        target=summary(hist,fs,32)['audio']
        new['matchedReach'],meta=solve(fs,target,'reach',hist)
        new['reach400R'],_=solve(fs,-400,'reach',hist,radius_limit=radius(hist))
        for label,s in new.items():
            key=dict(design=label,fs=fs)
            stats,detail=certificate(s,direct=True)
            m=summary(s,fs,32)
            peak_ok,upper,_,_=certify(s,fs,fs/2,m['peak']+.025)
            reference=independently_integrated(s,fs,32)
            banks.append(dict(**key,sos=s.tolist(),target=target if label=='matchedReach' else -400 if label=='reach400R' else next(t for k,_,_,t in FAMILIES if k==label)))
            rows.append(dict(**key,**stats,peak_certified=bool(peak_ok),peak_upper=upper,quadrature_dbfs32=reference,
                             grid_difference_db=m['audio']-reference))
            sections.extend(dict(**key,**r) for r in detail)
    (HERE/'finalists.json').write_text(json.dumps(banks,indent=1)+'\n')
    save('certificates.csv',rows);save('section-bounds.csv',sections)
    spectral=[]
    for fs in RATES:
        for bits in (24,32):
            for label,s in banks_for(fs,bits).items():
                r=summary(s,fs,bits);spectral.append(dict(design=label,fs=fs,bits=bits,**r))
    save('spectral.csv',spectral)

def banks_for(fs,bits):
    result=references(fs,bits)
    result.update({r['design']:np.array(r['sos']) for r in json.loads((HERE/'finalists.json').read_text()) if r['fs']==fs})
    return result

if __name__=='__main__':main()
