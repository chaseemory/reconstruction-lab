"""One constrained example for ultrasonic energy and competing downstream models."""
from shared import *
from bounds import relaxed
from scipy.optimize import brentq
def main():
    fs=768000
    f,m=grid(fs,[512]*8);aud=protection(f,'ensemble');ultra=1-aud
    budget=10**((-400+20*32*np.log10(2))/10);cap=np.full_like(f,10**1.8)
    w=weights('ensemble',f,fs);hist=effective(references(fs,32)['deep'],f,fs)
    def fit(w):return relaxed(f,m,w,aud,budget,cap)
    def loss(w,p):return (m*w)@p
    plain=fit(w);quiet=fit(1+0*f)
    limit=np.sqrt(loss(ultra,plain)*loss(ultra,quiet))
    lam=brentq(lambda x:loss(ultra,fit(w+x*ultra))-limit,0,1e4)
    # Equal relative importance with each model normalized to historical output.
    d1=lowpass(f,40000,2);d2=lowpass(f,80000,4)
    d1/=loss(d1,hist);d2/=loss(d2,hist)
    def model(t):return fit(t*d1+(1-t)*d2)
    def slope(t):return loss(d1-d2,model(t))
    mix=0 if slope(0)<=0 else 1 if slope(1)>=0 else brentq(slope,0,1)
    out=[]
    for label,p in [('ensemble',plain),('least-total',quiet),('ultrasound-budget',fit(w+lam*ultra)),
                    ('equal-relative-models',model(.5)),('worst-relative-model',model(mix))]:
        out.append(dict(problem=label,weighted_db=db(loss(w,p)),audio_dbfs=db(loss(aud,p))-20*32*np.log10(2),
            ultra_dbfs=db(loss(ultra,p))-20*32*np.log10(2),model40_relative_db=db(loss(d1,p)),
            model80_relative_db=db(loss(d2,p)),maximum_relative_db=db(max(loss(d1,p),loss(d2,p))),
            first_model_weight=mix if label=='worst-relative-model' else .5 if label=='equal-relative-models' else '',
            ultrasonic_multiplier=lam if label=='ultrasound-budget' else ''))
    save('coupled-bounds.csv',out)
if __name__=='__main__':main()
