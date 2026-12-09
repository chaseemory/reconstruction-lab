"""Join matched observations with measured and modeled costs and quantify shoulders descriptively."""
from shared import *
from finalist import banks_for
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
from bounds import relaxed

def read(name):
    return list(csv.DictReader((HERE/name).open()))

def shape(fs):
    f=np.linspace(0,fs/2,65537);df=f[1]
    for label,s in banks_for(fs,32).items():
        power=effective(s,f,fs)
        envelope=db(np.maximum(gaussian_filter1d(power,2000/df),1e-300))
        slope=np.gradient(envelope,f/1000)
        sub=envelope[(f>=22000)&(f<=90000)]
        row=dict(design=label,fs=fs,largest_fall_db=float(np.max(np.maximum.accumulate(sub)-sub)))
        for cutoff in (.15,.3,.6):
            flat=(abs(slope)<=cutoff)&(f>=20000)&(f<=40000)
            edges=np.diff(np.r_[False,flat,False].astype(int));lengths=np.flatnonzero(edges==-1)-np.flatnonzero(edges==1)
            row[f'longest_flat_khz_{cutoff}']=max(lengths,default=0)*df/1000
        yield row

def main():
    # Independent finite-dimensional convex check of the weighted KKT formula.
    size=30
    f=(np.arange(size)+.5)/size
    u=np.ones(size)/size;w=1+6*np.exp(-4*f);a=(f<.17).astype(float)
    checks=[]
    for upper in (10.,1.8):
        cap=np.full(size,upper);budget=.02
        solution=relaxed(f,u,w,a,budget,cap)
        test=minimize(lambda x:np.dot(u*w,np.exp(x)),np.zeros(size),jac=lambda x:u*w*np.exp(x),
            method='SLSQP',bounds=[(-20,np.log(upper))]*size,
            constraints=[dict(type='eq',fun=lambda x:u@x,jac=lambda x:u),
            dict(type='ineq',fun=lambda x:budget-np.dot(u*a,np.exp(x)),jac=lambda x:-u*a*np.exp(x))],
            options={'ftol':1e-13,'maxiter':200})
        assert test.success and abs(np.dot(u*w,solution)-test.fun)<1e-9
        checks.append(dict(ceiling=upper,closed_form=np.dot(u*w,solution),independent_slsqp=test.fun,
            log_mean=u@np.log(solution),audible_power=(u*a)@solution,peak=solution.max()))
    save('kkt-check.csv',checks)
    save('shoulders.csv',(r for fs in RATES for r in shape(fs)))
    spec=read('spectral.csv');obs=read('runtime.csv');cost=read('m1-cost.csv');state=read('certificates.csv')
    pi=list(csv.DictReader((III/'worker.csv').open()));rows=[];down=[]
    for fs in RATES:
        for b in (24,32):
            subset=[r for r in spec if int(r['fs'])==fs and int(r['bits'])==b]
            ref=next(r for r in subset if r['design']=='deep')
            pp=[r for r in pi if int(r['fs'])==fs and int(r['bits'])==b and r['paced']=='1']
            xs=np.array([(int(r['order'])+1)//2 for r in pp]);ys=np.array([float(r['cpu_pct']) for r in pp])
            fit=np.polyfit(xs,ys,1)
            for r in subset:
                name=r['design']
                for fc,n in (*TRAIN,*HOLDOUT):
                    k=f'lp{fc//1000}_{n}'
                    gain=float(r[k])-float(ref[k]);total=float(r['total'])-float(ref['total'])
                    down.append(dict(design=name,fs=fs,bits=b,fc=fc,order=n,held_out=(fc,n) in HOLDOUT,
                        absolute_dbfs=r[k],delta_to_deep_db=gain,equal_total_delta_db=gain-total))
                match=[v for v in obs if (v['design'],int(v['fs']),int(v['bits']))==(name,fs,b) and v['signal']=='multitone']
                if not match:continue
                measured=np.array([float(v['stationary_dbfs']) for v in match])
                m1=[float(v['cpu_pct']) for v in cost if (v['design'],int(v['fs']),int(v['bits']))==(name,fs,b)]
                cert=next((v for v in state if v['design']==name and int(v['fs'])==fs),{})
                count=(int(r['order'])+1)//2
                pred=np.median(ys[xs==count]) if count in xs else np.polyval(fit,count)
                rows.append(dict(**r,measured_median=np.median(measured),measured_min=min(measured),measured_max=max(measured),
                    median_minus_prediction=np.median(measured)-float(r['audio']),m1_pct_median=np.median(m1) if m1 else '',
                    pi_estimate_pct=pred,pi_estimate_source='same section count' if count in xs else 'linear interpolation by section count',
                    pi_fit_max_residual_pct=max(abs(ys-np.polyval(fit,xs))),
                    state_bound=cert.get('max_state_bound',''),feedback_bound=cert.get('feedback_bound',''),
                    positive_rail=cert.get('positive_rail_reserve',''),negative_rail=cert.get('negative_rail_reserve','')))
    save('comparison.csv',rows);save('downstream.csv',down)
if __name__=='__main__':main()
