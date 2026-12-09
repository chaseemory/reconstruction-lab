"""Matched absolute audio/source budgets for integer depths with a focused −330 dBFS extension."""
from base import *
from shelf_search import sections
from scipy.optimize import brentq
def main():
    found=[]
    for fs in RATES:
        f,m=grid(fs,112);W=objective(f,fs);A=masks(f,fs)
        for b in (24,32):
            for band in ('audio','source'):
                alpha=m@A[band];flat=db(alpha)-20*b*np.log10(2);edge=20000 if band=='audio' else fs/32
                for goal in (-180,-200,-220,-240,-280,-300,-330):
                    req=max(0.,flat-goal);best=None
                    if req==0:
                        found.append(dict(fs=fs,bits=b,band=band,target_dbfs=goal,required_suppression_db=0.,order=0,worst_db=0.,achieved_dbfs=flat));continue
                    for n in (6,12,20,32):
                        for ratio in (.985,1.,1.04):
                            def get(d):
                                s=sections(fs,n,edge*ratio,1.,d,0);P=abs(response(s,f,fs))**2
                                return rawstats(P,m,W,A)
                            if get(240)[band]<req:continue
                            d=brentq(lambda z:get(z)[band]-req,0,240);r=get(d);cost=db(max(r[k] for k in ('J0','J2','J4')))
                            if best is None or cost<best[0]:best=cost,dict(fs=fs,bits=b,band=band,target_dbfs=goal,required_suppression_db=req,order=n,center_hz=edge*ratio,k=1.,depth=d,worst_db=cost,achieved_dbfs=flat-r[band],other_audio_dbfs=db(m@A['audio'])-20*b*np.log10(2)-r['audio'],other_source_dbfs=db(m@A['source'])-20*b*np.log10(2)-r['source'])
                    if best:found.append(best[1])
    write('absolute-targets.csv',found)
if __name__=='__main__':main()
