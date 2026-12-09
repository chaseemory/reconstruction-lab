"""Exact Python integer feedback and complete products, varying coefficient and state grids."""
from runtime3 import *
from fractions import Fraction
from math import ceil,log2
def roundratio(value,shift):
    if shift<=0:return value<<(-shift)
    return (value+(1<<(shift-1)))>>shift
def draw(n,seed):
    x=np.arange(1,n*2+1,dtype='u8')*np.uint64(0x9e3779b97f4a7c15)+np.uint64(seed)
    x=(x^(x>>30))*np.uint64(0xbf58476d1ce4e5b9);x=(x^(x>>27))*np.uint64(0x94d049bb133111eb)
    x=((x^(x>>31))>>32).astype('i8').reshape(-1,2)
    return (x[:,0]-x[:,1]).tolist()
def render(s,x,b,cs,qs,seed):
    co=[tuple(round(Fraction(float(k))*(1<<cs)) for k in (B-A,C-D,A,D)) for B,C,A,D in s]
    states=[(0,0)]*len(s);out=[];peak=0;pp=0;unit=1<<qs
    for sig,dr in zip(x,draw(len(x),seed)):
        v,den=float(sig).as_integer_ratio()
        t=roundratio(v,den.bit_length()-1-(b-1)-qs)
        u=t+sum(a for a,_ in states);y=roundratio(u+roundratio(dr,32-qs),qs)
        assert -(1<<(b-1))<=y<(1<<(b-1))
        w=(y<<qs)-u
        for j,(U,V,A,D) in enumerate(co):
            a,c=states[j];p=U*w-A*a+(c<<cs);r=V*w-D*a
            pp=max(pp,abs(p),abs(r));states[j]=roundratio(p,cs),roundratio(r,cs)
            peak=max(peak,*map(abs,states[j]));w+=a
        out.append(y)
    return np.array(out),peak,pp
def main():
    rows=[];n=32768
    from design import flat
    for label,fs,b,s in candidates():
        if fs!=768000 or label not in ('deep','bounded18n32','shelf36'):continue
        x=stimulus('multitone',n,fs,b)
        for cs,qs in [(24,40),(32,40),(40,40),(48,48),(56,56),(56,64),(56,80),(80,80),(96,96)]:
            y,st,p=render(s,x[:,0],b,cs,qs,421)
            h,l=residual(x[:,:1],y[:,None],b)
            val,dc,blocks=subprocess.check_output(['/tmp/ix3/meter','16384',str(fs),'0'],
                input=np.column_stack([h[:,0],l[:,0]]).tobytes()).decode().split()
            rows.append(dict(policy=label,fs=fs,bits=b,state_fraction=qs,coefficient_fraction=cs,mono_frames=n,
               stationary_dbfs=val,state_bits_observed=st.bit_length()+1,fma_bits_observed=p.bit_length()+1))
            save('fixed-frontier.csv',rows)
if __name__=='__main__':main()
