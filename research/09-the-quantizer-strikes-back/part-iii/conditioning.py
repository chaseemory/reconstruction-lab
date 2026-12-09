"""Matched order and peak/guard constraints, varying allowable pole and internal-prefix gain."""
from free_sos import *
from stability import certificate
def main():
    rows=[]
    for r in json.loads((P/'bounded.json').read_text()):
        if r['policy']!='bounded18n32' or r['fs'] not in (384000,768000):continue
        fs=r['fs'];base=np.array(r['sos'])
        for rad in [.97,.98,.99,.995,.998]:
            for prefix in [15,22]:
                model=Model(base,fs,18,0);model.margin=1;model.prefix_ceiling=prefix
                bounds=[(min(lo,rad-.01),min(hi,rad)) if k=='radius' else (lo,hi) for (lo,hi),(j,k) in zip(model.bounds,model.variables)]
                x=np.clip(model.params,*np.asarray(bounds).T)
                res=minimize(lambda t:model.value(t,'object'),x,jac=lambda t:model.value(t,'jac'),method='SLSQP',bounds=bounds,
                    constraints=[dict(type='ineq',fun=lambda t:model.value(t,'C'),jac=lambda t:model.value(t,'J'))],options=dict(maxiter=160,ftol=1e-6))
                model.response(res.x);s=model.s.copy();m=metrics(s,fs,8192)
                hit=max(metrics(s[:k],fs,4096)['peak'] for k in range(4,len(s),4))
                feasible=m['g40000']<=0 and m['peak']<=18 and radius(s)<=rad+1e-12 and hit<=prefix+.01
                row=dict(fs=fs,order=r['n']+r['m'],max_radius=rad,prefix_ceiling=prefix,measured_radius=radius(s),
                    measured_prefix_peak=hit,feasible=bool(feasible),**m)
                if feasible:
                    c,_=certificate(s,direct=True);row.update(state_bound=c.get('max_state_bound'),positive_rail=c.get('positive_rail_reserve'))
                rows.append(row);save('conditioning.csv',rows)
if __name__=='__main__':main()
