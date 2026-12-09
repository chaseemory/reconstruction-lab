"""Minimize full-spectrum weighted power with the audible-error budget held fixed."""
from shared import *
from free_sos import Model
from scipy.optimize import minimize, brentq
from scipy.signal import cheby2, zpk2sos

TARGETS=(-330,-360,-400,-420,-450)
COUNTS=[192,48,48,40,40,48,80,144]

def objective_weight(family,f,mass,fs):
    if family!='reach':return weights(family,f,fs)
    reference=effective(references(fs,32)['deep'],f,fs)
    curves=[np.ones_like(f),weights('ensemble',f,fs),np.exp(-.5*(np.maximum(f-20000,0)/3000)**2)]
    return sum(w/np.dot(mass*w,reference) for w in curves)/len(curves)

def retuned(fs,n,target,edge):
    def make(rs):
        z,p,_=cheby2(n,rs,edge,btype='highpass',fs=fs,output='zpk')
        return zpk2sos(z,p,1)[:,[1,2,4,5]]
    f,m=grid(fs,[256]+[8]*7)
    a=f<20000
    def err(rs):
        return -20*32*np.log10(2)+db(m[a]@effective(make(rs),f[a],fs))-target
    return make(brentq(err,30,500))

class Weighted(Model):
    def __init__(self,s,fs,family,target,radius_limit):
        super().__init__(s,fs,18,0)
        self.f,self.mass=grid(fs,COUNTS)
        # Gauss quadrature resolves the very steep last audio lobe at the budget edge.
        nodes,ws=np.polynomial.legendre.leggauss(COUNTS[0])
        self.f[:COUNTS[0]]=10000*(1+nodes)
        self.mass[:COUNTS[0]]=10000*ws/(fs/2)
        self.z=np.exp(-2j*np.pi*self.f/fs)
        self.w=self.mass*objective_weight(family,self.f,self.mass,fs)
        self.protected=self.mass*protection(self.f,family)
        self.limit=target+20*32*np.log10(2)-.25
        self.bounds=[(lo,min(hi,radius_limit)) if kind=='radius' else (lo,hi)
                     for (lo,hi),(_,kind) in zip(self.bounds,self.variables)]
        self.bounds=[(min(lo,hi-.001),hi) for lo,hi in self.bounds]
        self.parts=np.array_split(np.arange(len(self.f)),14)
    def response(self,x):
        if self.previous is not None and np.array_equal(x,self.previous):return
        self.previous=x.copy()
        s=self.initial.copy()
        poles={}
        for val,(j,what) in zip(x,self.variables):
            if what=='zero':s[j,0]=-2*np.cos(val)
            else:poles.setdefault(j,{})[what]=val
        for j,p in poles.items():
            r,t=p['radius'],p['angle'];s[j,2:]=[-2*r*np.cos(t),r*r]
        z=self.z
        num=1+z*(s[:,0,None]+z*s[:,1,None])
        den=1+z*(s[:,2,None]+z*s[:,3,None])
        gain=abs(np.prod(num/den,axis=0))**2
        g=[]
        for val,(j,what) in zip(x,self.variables):
            if what=='zero':term=2*np.sin(val)*z/num[j]
            elif what=='angle':term=-2*poles[j]['radius']*np.sin(val)*z/den[j]
            else:term=(2*np.cos(poles[j]['angle'])*z-2*val*z*z)/den[j]
            g.append(term.real*(20/np.log(10)))
        g=np.array(g)
        v=self.w*gain;a=self.protected*gain
        self.object=db(v.sum());self.jac=g@(v/v.sum())
        peaks=[group[np.argmax(gain[group])] for group in self.parts]
        self.C=np.r_[self.limit-db(a.sum()),17.9-db(gain[peaks])]
        self.J=np.vstack([-g@(a/a.sum()),-g[:,peaks].T])
        self.s=s

def solve(fs,target,family,start,radius_limit=.985):
    model=Weighted(start,fs,family,target,radius_limit)
    get=model.value
    res=minimize(lambda x:get(x,'object'),model.params,jac=lambda x:get(x,'jac'),bounds=model.bounds,
        method='SLSQP',constraints=[dict(type='ineq',fun=lambda x:get(x,'C'),jac=lambda x:get(x,'J'))],
        options={'maxiter':120,'ftol':3e-8})
    model.response(res.x)
    return model.s.copy(), dict(iterations=res.nit,solver_success=bool(res.success),message=str(res.message))

def main():
    rows=[];banks=[]
    for fs in RATES:
        controls=references(fs,32)
        hist=controls['deep']
        n=order(hist)
        for target in TARGETS:
            for edge in (20000,23000):
                s=retuned(fs,n,target-.25,edge)
                banks.append(dict(fs=fs,target=target,objective='retune',start=f'edge{edge}',sos=s.tolist()))
            # Five budgets with one starting order, then challenge the central two
            # with alternative weights and the two Part III high-order controls.
            jobs=[('ensemble','deep',hist)]
            if target in (-360,-420):
                jobs += [(w,'deep',hist) for w in ('energy','distance','soft')]
                jobs += [('ensemble',k,controls[k]) for k in ('free18n32','free18n48')]
                jobs += [('ensemble','lower',controls['lowgain'])]
                jobs += [('soft','free18n32',controls['free18n32'])]
            if target in (-360,-400,-420):
                jobs += [('reach','deep',hist)]
                alt_n=14 if target==-360 else 24
                jobs += [('reach',f'cheb{alt_n}',retuned(fs,alt_n,target-.25,20000))]
            if target==-450:
                jobs += [('reach','cheb28',retuned(fs,28,target-.25,20000))]
            for family,label,s in jobs:
                a,meta=solve(fs,target,family,s)
                banks.append(dict(fs=fs,target=target,objective=family,start=label,sos=a.tolist(),**meta))
            for r in banks[len(rows):]:
                s=np.array(r['sos']); m=summary(s,fs,32)
                f,q=grid(fs,[1024]*8); power=effective(s,f,fs)
                actual=db((q*protection(f,r['objective']))@power)-20*32*np.log10(2)
                rows.append(dict(id=len(rows),fs=fs,target=target,objective=r['objective'],start=r['start'],
                    eligible=bool(actual<=target and m['peak']<=18 and m['radius']<=.985001),
                    protected_dbfs=actual,weighted_gain=db((q*objective_weight(r['objective'],f,q,fs))@power),**m))
            save('search.csv',rows)
            (HERE/'search-banks.json').write_text(json.dumps(banks,indent=1)+'\n')
            print(fs,target,flush=True)
if __name__=='__main__':main()
