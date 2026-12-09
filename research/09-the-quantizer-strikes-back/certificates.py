"""Independent conservative guard and peak bounds using monic SOS interval magnitudes."""
from measure import *
import mpmath as mp

def interval(s,f,fs):
    # |1+bz+cz²|² with u=sin²(omega/2); all variable quantities real.
    u=np.sin(np.pi*f/fs)**2
    l=np.maximum(0.,u[:-1]-2e-15);h=np.minimum(1.,u[1:]+2e-15)
    def poly(b,c):
        l0=(1+c+b)-2*(1+c)*h-3e-14;h0=(1+c+b)-2*(1+c)*l+3e-14
        lower=np.where(l0*h0<=0,0,np.minimum(l0*l0,h0*h0))
        upper=np.maximum(l0*l0,h0*h0)
        return lower+4*max(0.,abs(1-c)-2e-15)**2*l*(1-h),upper+4*(abs(1-c)+2e-15)**2*h*(1-l)
    bound=np.ones_like(l)
    for b,c,a,d in s:
        v=poly(b,c)[1];w=poly(a,d)[0]
        bound*=np.divide(v,w,out=np.full_like(v,np.inf),where=w>0)
    return db(max(bound))+1e-8 if len(s) else 0.0
def norms(s):
    # Rigorous l1 upper bound from simple-pole expansion at the stored coefficients.
    mp.mp.dps=85
    def one(ss):
        b=[mp.mpf(1)];poles=[];n=0
        for row in ss:
            u,v,a,d=map(mp.mpf,row);bb=[mp.mpf(0)]*(len(b)+2)
            for j,val in enumerate(b):
                bb[j]+=val;bb[j+1]+=val*u;bb[j+2]+=val*v
            b=bb;poles.extend([(-a+mp.sqrt(a*a-4*d))/2,(-a-mp.sqrt(a*a-4*d))/2]);n+=2
        # Work in the polynomial in z; any zero poles only produce finite delays.
        non=[p for p in poles if abs(p)>0]
        def coeff(p):
            return mp.polyval(b,p)/(p*mp.fprod(p-q for q in poles if q!=p))
        residues=[coeff(p) for p in non];K=4096
        tail=sum(abs(v)*abs(p)**K/(1-abs(p)) for p,v in zip(non,residues))
        # Exact representation after the polynomial part, beginning at n>=len(poles)+1.
        impulse=[mp.mpf(1)]+[mp.mpf(0)]*n
        for row in ss:
            u,v,a,d=map(mp.mpf,row);y=[]
            for j,w in enumerate(impulse):
                y.append(w+(u*impulse[j-1]-a*y[j-1] if j else 0)+(v*impulse[j-2]-d*y[j-2] if j>=2 else 0))
            impulse=y
        # Sum the prefix through n exactly to working precision; triangle bound for entire tail.
        start=n+1
        upper=sum(abs(i) for i in impulse)+sum(abs(v)*abs(p)**start/(1-abs(p)) for p,v in zip(non,residues))
        # Tighter via measured finite prefix plus an independent conservative tail.
        sos=np.array([[1,*r[:2],1,*r[2:]] for r in ss],dtype=float)
        seq=signal.sosfilt(sos,np.r_[1.,np.zeros(K-1)])
        return float(upper),float(sum(abs(seq))+tail),float(tail)
    norms=[one(s[:k]) for k in range(1,len(s)+1)]
    return norms
def main():
    rows=[];qrows=[]
    for p in finalists():
        fs=p['fs'];bits=p['bits'];s=np.array(p['sos']);f=np.unique(np.r_[np.linspace(0,fs/2,65537),20000,40000])
        mp.mp.dps=85
        effective=[[mp.mpf(float(B-A))+mp.mpf(float(A)),mp.mpf(float(C-E))+mp.mpf(float(E)),mp.mpf(float(A)),mp.mpf(float(E))] for B,C,A,E in s]
        ns=norms(effective) or [(1.,1.,0.)];op=ns[-1][0];pad=1.5*(op-1)+1.5+1
        # 1 LSB allowed for positive-rail asymmetry; total peak relative to unshaped Q unit.
        def mpval(hz):
            z=mp.exp(-2j*mp.pi*hz/fs)
            return mp.fprod((1+mp.mpf(b)*z+mp.mpf(c)*z*z)/(1+mp.mpf(a)*z+mp.mpf(d)*z*z) for b,c,a,d in effective)
        mp.mp.dps=65
        target=mp.quad(lambda x:abs(mpval(x))**2,[0,2500,5000,7500,10000,12500,15000,17500,20000])/20000
        hi=float(10*mp.log10(target))+flat(fs,bits)
        rows.append(dict(fs=fs,bits=bits,policy=p['policy'],guard_bound_db=interval(s,f[f<=40000],fs),peak_bound_db=interval(s,f,fs),quad_dbfs=hi,peak_gain=p['peak_gain'],total_gain=p['total_gain'],
                         pole_radius=max((abs(z) for r in s for z in np.roots([1,*r[2:]])),default=0),l1_upper=op,l1_numerical=ns[-1][1],tail_bound=ns[-1][2],
                         max_prefix_l1_upper=max(t[0] for t in ns),rail_pad_lsb=pad,pad_db=-20*np.log10(1-pad*2**(1-bits)) if pad*2**(1-bits)<1 else None))
        for q in (16,20,24,28,32,40,48,54):
            eff=s.copy()
            for i,(b,c,a,d) in enumerate(s):
                u,v,A,B=np.rint(np.ldexp([b-a,c-d,a,d],q))*2.**-q
                eff[i]=u+A,v+B,A,B
            e=evaluate(eff,fs,2048);qrows.append(dict(fs=fs,bits=bits,policy=p['policy'],q=q,predicted=flat(fs,bits)+e['suppression'],guard=e['guard40000'],peak=e['peak_gain']))
    save('verification.csv',rows);save('coefficient-width.csv',qrows)
if __name__=='__main__':main()
