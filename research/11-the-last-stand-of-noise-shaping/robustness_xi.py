"""Ordering, native state excursions, rail symmetry and per-channel resets."""
from base import *
from runtime3 import init_large,Quant
from stability import certificate,ordering
from measure import residual,stimulus,psd
def main():
    init_large();out=[]
    for r in all_banks():
        fs=r['fs'];s=np.array(r['sos'])
        for sort in ('original','reverse','balanced'):
            a=ordering(s,sort,fs);c,_=certificate(a,direct=True)
            for bits in (24,32):
                x=stimulus('multitone',65536,fs,bits);q=Quant(a,bits,4,seed=97);base=q.process(x)[0]
                traced=Quant(a,bits,4,seed=97);scalar,trace=traced.process(x,True);cs=traced.stats()
                assert np.array_equal(scalar,base)
                assert cs[2]>0 and cs[3]>0 and cs[2]<=c['max_state_bound'] and cs[3]<=c['feedback_bound']
                h,l=residual(x[8192:],base[8192:],bits);f,p=psd(h,l,fs)
                q=Quant(a,bits,4,seed=97)
                chunks=np.array_split(x,[1,37,512,8193,32768,60001])
                split=np.concatenate([q.process(np.ascontiguousarray(y))[0] for y in chunks]);assert np.array_equal(base,split)
                y=x.copy();y[2000:2032,0]=-1.3;y[4400:4432,1]=1.4
                q=Quant(a,bits,4,seed=97);affected=q.process(y)[0]
                clean=y.copy();clean[2000:2031]=x[2000:2031];clean[4400:4431]=x[4400:4431]
                independent=Quant(a,bits,4,seed=97).process(clean)[0];assert np.array_equal(affected[2032:,0],independent[2032:,0]);assert np.array_equal(affected[4432:,1],independent[4432:,1])
                out.append(dict(name=r['name'],fs=fs,bits=bits,ordering=sort,certified=c['certified'],rail=c['positive_rail_reserve'],state_bound=c['max_state_bound'],observed_state=cs[2],observed_feedback=cs[3],nominal_clips=int(cs[0]),nominal_faults=int(cs[1]),overload_clips=int(q.stats()[0]),overload_faults=int(q.stats()[1]),scalar_trace_code_differences=0,partition_differences=0,post_reset_differences=0,source_dbfs=db(p[f<=fs/32].sum()*f[1])))
    write('ordering-and-states.csv',out)
if __name__=='__main__':main()
