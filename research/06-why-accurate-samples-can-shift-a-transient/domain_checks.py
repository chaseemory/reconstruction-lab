from trials import *
from collections import Counter
def main():
    valid=[];mismatch=[]
    for profile in PROFILES:
        for cohort in ('hold','corpus','edge'):
            for path in sorted((D/'cases'/cohort/profile).glob('*.npz')):
                with np.load(path) as z:
                    sh=str(z['shape'][0]);bw=int(z['hz'][0]);s=signal(sh,bw,profile);feat=s.features()
                    for f in np.unique(z['f']):
                        group=(z['method']=='full')&(z['f']==f)
                        for key in ('peak','rise0','fall0','slope','peak2','rise10','rise90','fall10','fall90','rise50','fall50'):
                            vals=z[key+'_s'][group] if key+'_s' in z else np.full(sum(group),np.nan)
                            valid.append(dict(profile=profile,cohort=cohort,shape=sh,hz=bw,f=f,feature=key,cases=len(vals),defined=int(key in feat),valid=int(np.isfinite(vals).sum()),rejected=int((~np.isfinite(vals)).sum()) if key in feat else 0))
                    for ix in np.flatnonzero((z['method']=='full')&(z['code_diff_dot']>0)):
                        f=int(z['f'][ix]);off=int(z['off'][ix]);h,l=s.grid(16*s.L,off);x=h[::16].copy()
                        ph,pl=evaluate(profile,f,x,None,'packed');y=render(x,profile,f,'full')
                        bad=np.flatnonzero(y!=ph);assert len(bad)==z['code_diff_dot'][ix]
                        i=bad[np.argmax(abs(y[bad]-ph[bad]))]
                        mismatch.append(dict(profile=profile,cohort=cohort,shape=sh,hz=bw,f=f,off=off,count=len(bad),i=i,full=y[i],rounded=ph[i],exact_tail=pl[i],max_difference=abs(y[i]-ph[i]),min_abs_exact=float(np.min(abs(ph[bad])))))
    save('feature-validity.csv',valid);save('mismatched-roundings.csv',mismatch)
if __name__=='__main__':main()
