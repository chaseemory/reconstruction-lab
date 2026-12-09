"""Independent arbitrary-precision inverse-Chebyshev roots and stored-SOS response difference."""
from runtime3 import *
import mpmath as mp
from scipy.special import roots_legendre
def roots(n,rs,edge,fs):
    mu=mp.asinh(mp.sqrt(10**(mp.mpf(float(rs))/10)-1))/n; w=mp.tan(mp.pi*float(edge)/fs)
    z=[];p=[]
    for j in range(1-n,n,2):
        theta=mp.pi*j/(2*n)
        # Analog lowpass to digital highpass = bilinear transform of w / lowpass root.
        zero=-1j*w*mp.sin(theta);pole=-w*mp.sinh(mu+1j*theta)
        z.append((1+zero)/(1-zero));p.append((1+pole)/(1-pole))
    return z,p
def main():
    mp.mp.dps=90;rows=[]
    shelf=json.loads((P/'bounded.json').read_text())+json.loads((P/'shelves.json').read_text())
    control=json.loads((P.parent/'finalists.json').read_text())
    for label,fs,b,s in candidates():
        if b!=32 or fs not in (384000,768000) or label not in ('deep','bounded18n32','shelf18','shelf36'):continue
        if label=='deep':
            t=next(r for r in control if r['fs']==fs and r['policy']=='cap18' and r['bits']==b)
            if t['kind']!='cheb2':continue
            z,p=roots(t['n'],t['rs'],20000,fs)
        else:
            t=next(r for r in shelf if r['fs']==fs and r['policy']==label)
            z,p=roots(t['n'],t['rs'],t['edge1'],fs);zz,pp=roots(t['m'],t['gs'],t['edge2'],fs);z+=zz;p+=pp
        samp,weights=roots_legendre(160);energy=[];err=[]
        for point in samp:
            q=mp.exp(-2j*mp.pi*(float(point)+1)*10000/fs)
            ideal=mp.fprod(1-v*q for v in z)/mp.fprod(1-v*q for v in p)
            actual=mp.fprod((1+(mp.mpf(float(B-A))+mp.mpf(float(A)))*q+(mp.mpf(float(C-D))+mp.mpf(float(D)))*q*q)/
                            (1+mp.mpf(float(A))*q+mp.mpf(float(D))*q*q) for B,C,A,D in s)
            energy.append(abs(ideal)**2);err.append(abs(ideal-actual)**2)
        for bits in [24,32]:
            from design import flat
            rows.append(dict(policy=label,fs=fs,bits=bits,ideal_dbfs=flat(fs,bits)+float(10*mp.log10(mp.fdot(weights,energy)/2)),
                coefficient_error_dbfs=flat(fs,bits)+float(10*mp.log10(mp.fdot(weights,err)/2))))
        save('coefficient-attribution.csv',rows)
if __name__=='__main__':main()
