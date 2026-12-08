from filters import *
from pcm import draws,hist_add,summarize,bins
from dither import thresholds
from collections import Counter,defaultdict
def main():
    seed=786123;hists=defaultdict(Counter);reps=8
    cases=[(sh,bw,ref.OFF,'historical') for sh,bw in ref.OLD]
    cases += [(sh,bw,[0,44,128,255],str(bw)+'Hz') for sh in ref.lab.SHAPES for bw in (14000,20000)]
    for sh,bw,offsets,cohort in cases:
        s=ref.sig(sh,bw)
        for off in offsets:
            h=ref.grid(s,off)
            if cohort=='historical':
                seq={m:lattice(np.load(W/f'codes-{sh}-{bw}-{off}-{m}.npy')) for m in banks()}
            else:
                x=np.ldexp(np.asarray(h[::16],float),-ref.S)
                seq={m:lattice(render(v,x)) for m,v in banks().items()}
            seq['ideal']=h;d=draws(seed,len(h)*reps).reshape(reps,-1)
            for bit in [24,32]:
                words={}
                for name,x in seq.items():
                    a,low,high=thresholds(x,ref.S,bit).T
                    words[name]=a-(d<low).astype('i8')+(d>=high).astype('i8')
                for gold in ['Standard','ideal']:
                    for name in banks():hist_add(hists[cohort,bit,gold,name],words[name]-words[gold])
            seed+=1
    rows=[];dist=[]
    for (cohort,b,g,m),h in hists.items():
        r=summarize(h);rows.append(dict(cohort=cohort,bits=b,reference=g,name=m,unique_positions=r['n']//reps,reps=reps,rms_dbfs=db(r['all_rms']*2.**(1-b)),peak_dbfs=db(r['max_abs']*2.**(1-b)),**r))
        dist.extend(dict(cohort=cohort,bits=b,reference=g,name=m,signed_bin=k,count=n) for k,n in bins(h).items())
    save('analytical-pcm.csv',rows);save('analytical-pcm-bins.csv',dist)
if __name__=='__main__':main()
