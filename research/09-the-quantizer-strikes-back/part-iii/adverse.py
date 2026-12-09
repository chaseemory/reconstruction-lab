"""Construct actual FP64 input words that drive feedback or a state toward its rail bound."""
from runtime3 import *
from fixed3 import draw
from free_qual import selected
from scipy.signal import oaconvolve
import math
def main():
    init_large();rows=[];m=4096
    for name,fs,b,s in list(policies(True))+list(selected()):
        if fs<700000 or b!=32 or name not in ('deep','lowgain','bounded18n32','free18n32','free18n48'):continue
        a,B=matrix(s);xt=B;imp=[]
        for _ in range(m):imp.append(xt);xt=a@xt
        imp=np.stack(imp);idx=int(np.argmax(np.sum(abs(imp),axis=0)))
        for which,h in [('feedback',imp[:,::2].sum(axis=1)),(f'state-{idx}',imp[:,idx])]:
            win=None
            for seed in [11,97,571,2309,3779,7841,10007,30791]:
                d=np.asarray(draw(2**17,seed))*2.**-32
                corr=oaconvolve(d,h,mode='valid');j=np.argmax(abs(corr))
                if win is None or abs(corr[j])>win[0]:win=(abs(corr[j]),seed,int(j),np.sign(corr[j]),d[j:j+m].copy())
            _,seed,start,sgn,dr=win
            initial=(seed+2*start*0x9e3779b97f4a7c15)&(2**64-1)
            e=dr+sgn*(.5-2.**-24)*np.sign(h[::-1])
            z=np.zeros_like(B);x=np.zeros((m+1,2));peak=0
            for i,E in enumerate(e):
                fb=sum(z[::2],start=np.float64(0));x[i,0]=-(E+fb)*2.**(1-b)
                scale=x[i,0]*2.**(b-1);base=np.rint(scale);u=(scale-base)+fb;off=np.floor((u+dr[i])+.5)
                assert int(base+off)==0
                w=off-u
                for j,(bn,c,an,d) in enumerate(s):
                    s0,t0=z[2*j:2*j+2]
                    z[2*j]=math.fma(bn-an,w,math.fma(-an,s0,t0));z[2*j+1]=math.fma(c-d,w,-d*s0);w+=s0
            actual=sum(z[::2],start=np.float64(0)) if which=='feedback' else z[idx]
            q=Quant(s,b,seed=initial);y,t=q.process(x,True)
            assert not any(y[:-1,0]) and max(abs(t[:-1,0,0]-e))<1e-11 and q.stats()[0]==0
            if which=='feedback':assert abs(actual-t[-1,0,1])<1e-12
            ideal=1.5*sum(abs(h))
            rows.append(dict(policy=name,fs=fs,bits=b,target=which,seed=seed,draw_offset=start,input_peak_lsb=max(abs(x[:,0]))*2.**(b-1),
                search_positions_per_seed=2**17-m+1,seeds=8,forced_signed_lsb=actual,unconstrained_innovation_bound_lsb=ideal,
                fraction_of_unconstrained=abs(actual)/ideal,actual_native_state_peak=q.stats()[2],actual_native_fb_peak=q.stats()[3]))
        save('adversarial-input.csv',rows)
if __name__=='__main__':main()
