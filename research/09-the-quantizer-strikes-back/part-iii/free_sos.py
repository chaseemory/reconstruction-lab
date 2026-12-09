"""Directly optimize individual zero angles and stable pole radii/angles under prefix limits."""
from study import *
from scipy.special import logsumexp

class Model:
    def __init__(self,s,fs,cap,guard):
        self.initial=s.copy();self.fs=fs;self.cap=cap;self.guard=guard;self.margin=.12;self.prefix_ceiling=cap+4
        self.variables=[];self.params=[];self.bounds=[]
        for j,(b,c,a,d) in enumerate(s):
            if abs(c-1)<1e-12 and abs(b)<2:
                t=np.arccos(-.5*b)
                self.add(j,'zero',t,max(.0001,t-.035),min(np.pi,t+.035))
            if d>0 and abs(a)<2*np.sqrt(d):
                r=np.sqrt(d);t=np.arccos(-a/(2*r))
                self.add(j,'radius',r,max(.05,r-.07),min(.998,r+.07))
                self.add(j,'angle',t,max(.00001,t-.09),min(np.pi,t+.09))
        self.params=np.array(self.params)
        # Dense stopband-zero quadrature, a guard grid and equally spaced high-band groups.
        self.f=np.r_[np.linspace(0,20000,385),np.linspace(20000.1,40000,192),np.linspace(40000.1,fs/2,512)]
        self.z=np.exp(-2j*np.pi*self.f/fs);self.groups=np.r_[np.arange(385)%1, np.repeat(np.arange(1,5),48),
                    np.repeat(np.arange(5,21),32)]
        self.previous=None
    def add(self,j,k,x,lo,hi):
        self.variables.append((j,k));self.params.append(x);self.bounds.append((lo,hi))
    def response(self,x):
        if self.previous is not None and np.array_equal(x,self.previous):return
        self.previous=np.array(x).copy();s=self.initial.copy()
        angles={};radii={}
        for v,(j,k) in zip(x,self.variables):
            if k=='zero':s[j,0]=-2*np.cos(v)
            if k=='angle':angles[j]=v
            if k=='radius':radii[j]=v
        for j,t in angles.items():
            r=radii[j];s[j,2:]=[-2*r*np.cos(t),r*r]
        self.s=s
        z=self.z;num=1+z*(s[:,0,None]+z*s[:,1,None]);den=1+z*(s[:,2,None]+z*s[:,3,None])
        # Finite logarithmic proxy only at mathematical zeros, far below sampled constraints.
        with np.errstate(divide='ignore',invalid='ignore'):
            log=np.log(np.maximum(abs(num/den),1e-200))
            numerator_inv=np.divide(1,num,out=np.zeros_like(num),where=abs(num)>1e-14)
        grads=[]
        for v,(j,k) in zip(x,self.variables):
            if k=='zero':g=2*np.sin(v)*z*numerator_inv[j]
            if k=='angle':g=-2*radii[j]*np.sin(v)*z/den[j]
            if k=='radius':g=(2*np.cos(angles[j])*z-2*v*z*z)/den[j]
            grads.append(g.real)
        grad=np.array(grads)*20/np.log(10)
        cum=np.cumsum(log,axis=0)*20/np.log(10);mag=cum[-1];lp=2*np.sum(log,axis=0)[:385]
        lp[[0,-1]]-=np.log(2);total=logsumexp(lp)
        self.object=(total-np.log(384))*10/np.log(10)
        self.jac=grad[:,:385]@np.exp(lp-total)
        C=[];J=[]
        for group in range(21):
            ix=np.flatnonzero(self.groups==group);i=ix[np.argmax(mag[ix])]
            C.append((self.guard if group<=4 else self.cap)-self.margin-mag[i]);J.append(-grad[:,i])
        for j in range(3,len(s)-1,4):
            i=np.argmax(cum[j]);C.append(self.prefix_ceiling-cum[j,i])
            J.append(np.array([-grad[k,i] if jj<=j else 0 for k,(jj,_) in enumerate(self.variables)]))
        self.C=np.array(C);self.J=np.array(J)
    def value(self,x,attr):self.response(x);return getattr(self,attr)
def main():
    rows=[];best=[]
    for r in json.loads((P/'bounded.json').read_text()):
        if r['policy'] not in ('bounded18n32','bounded18n48','bounded12n32'):continue
        fs=r['fs'];s=np.asarray(r['sos']);label='free'+r['policy'][7:]
        for guard in [0,-6,-12]:
            model=Model(s,fs,r['cap'],guard)
            for obj in ['integrated']:
                v=lambda x:model.value(x,'object')
                result=minimize(v,model.params,jac=lambda x:model.value(x,'jac'),method='SLSQP',bounds=model.bounds,
                    constraints=[dict(type='ineq',fun=lambda x:model.value(x,'C'),jac=lambda x:model.value(x,'J'))],
                    options={'maxiter':160,'ftol':2e-6})
                model.response(result.x);candidate=model.s.copy();m=metrics(candidate,fs,32768)
                feasible=m['peak']<=r['cap'] and m['g40000']<=guard
                info=dict(fs=fs,cap=r['cap'],ceiling=guard,order=r['n']+r['m'],policy=label,
                    iterations=result.nit,success=bool(result.success),feasible=bool(feasible),radius=radius(candidate),
                    initial_gain=r['audio_gain'],**m)
                rows.append(info)
                if feasible:best.append(dict(**info,sos=candidate.tolist()))
                else:
                    # Keep failed runs, then tighten margins on the original mesh and retest densely.
                    model.margin=max(.7, m['g40000']-guard+.4,m['peak']-r['cap']+.4)
                    result2=minimize(v,result.x,jac=lambda x:model.value(x,'jac'),method='SLSQP',bounds=model.bounds,
                        constraints=[dict(type='ineq',fun=lambda x:model.value(x,'C'),jac=lambda x:model.value(x,'J'))],
                        options={'maxiter':120,'ftol':3e-6})
                    variants=[result2.x]+[model.params+f*(result.x-model.params) for f in [.98,.94,.85,.70,.5,.25,0]]
                    for ix,variant in enumerate(variants):
                        model.response(variant);z=model.s.copy();updated=metrics(z,fs,8192)
                        if updated['peak']>r['cap'] or updated['g40000']>guard:continue
                        updated=metrics(z,fs,32768)
                        if updated['peak']>r['cap'] or updated['g40000']>guard:continue
                        item={**info,**updated,'feasible':True,'refinement':ix,'radius':radius(z)}
                        rows.append(item);best.append(dict(**item,sos=z.tolist()))
                        break
                print(fs,label,guard,round(m['audio_gain'],2),round(m['peak'],2),round(m['g40000'],2),feasible,flush=True)
        save('free-sos.csv',rows);(P/'free-sos.json').write_text(json.dumps(best,indent=2)+'\n')
if __name__=='__main__':main()
