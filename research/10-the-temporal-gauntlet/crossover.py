"""Matched stage crossover and paired full-band versus protected-stream summaries."""
from fixtures import is_history
from paths import D
from banks import table
from collections import defaultdict
import numpy as np
def main():
    out=defaultdict(list)
    for directory in ('cases','protected'):
        for path in sorted((D/directory).glob('*.npz')):
            sh,b,fs=path.stem.rsplit('-',2);b=int(b);fs=int(fs)
            with np.load(path) as z:k=z['keys'];wv=z['wave'];times=z['timing'];views=z['views'];names=z['names']
            hist=np.array([is_history(sh,b,int(o)) for o in k[:,0]])
            for bits in (24,32):
                for v,view in enumerate(views):
                    sel=(k[:,1]==bits)&(k[:,4]==v)&np.isin(k[:,3],[0,11,97,541])
                    st=sel&(k[:,2]==0);base=np.zeros((256,4));base[k[st,0]]=np.column_stack((wv[st,1,0],times[st][:,[2,0,4],0]))
                    for j,name in enumerate(names[1:],1):
                        mask=sel&hist&(k[:,2]==j)
                        if not mask.any():continue
                        interp=base[k[mask,0]]
                        total=np.column_stack((wv[mask,1,0],times[mask][:,[2,0,4],0]))
                        inc=total-interp;inc[:,0]=wv[mask,0,0]
                        with np.errstate(divide='ignore',invalid='ignore'):
                            out[fs,bits,str(view),str(name)].append(abs(inc)/abs(interp))
    rows=[]
    for (fs,b,v,n),parts in out.items():
        a=np.vstack(parts)
        for i,metric in enumerate(('wave','rise0','peak','slope')):
            ratios=a[:,i];ratios=ratios[np.isfinite(ratios)]
            if len(ratios):rows.append(dict(fs=fs,bits=b,view=v,design=n,metric=metric,matched=len(ratios),median_increment_ratio=np.median(ratios),fraction_below_interpolation=np.mean(ratios<1),fraction_below_tenth=np.mean(ratios<.1)))
    table('stage-crossover.csv',rows)
if __name__=='__main__':main()
