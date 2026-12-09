"""Exact finite-record DC and overload recovery; compare windowed stationary and rectangular definitions."""
from measure import *
from fractions import Fraction
def main():
    rows=[];rec=[];guards=[]
    for p in getchoices():
        fs=p['fs'];b=p['bits'];s=np.array(p['sos']);q=Fraction(1,2**(b-1))
        if fs not in [384000,768000]:continue
        size=16384;nexp=25 if fs==768000 else 21
        for seed in (19,431,1907):
            x=np.full((size,2),.37);v=Quant(s,b,4,seed=seed);total=0;N=0
            for block in range((1<<nexp)//size):
                y,_=v.process(x);total+=int(y[:,0].sum());N+=size
                if N & (N-1)==0:
                    ideal=Fraction(.37)*N/q;nearest=round(ideal);err=q*(total-ideal)/N
                    rows.append(dict(fs=fs,bits=b,seed=seed,N=N,time=N/fs,dc_signed=float(err),dc_dbfs=db(float(err)**2),best_for_this_input=float(q*abs(nearest-ideal)/N),
                                     worst_input_min_absolute=float(q/(2*N)),clips=v.stats()[0]))
        for pad in (0,1,4,16,64,512):
            x=stimulus('near-rail',262144,fs,b)*(1-pad*float(q));v=Quant(s,b);y,_=v.process(x)
            guards.append(dict(fs=fs,bits=b,pad_lsb=pad,clips=v.stats()[0],**measure(x,y,fs,b)))
        # Single-channel overload; reset policy compared with uninterrupted state and same dither.
        x=stimulus('multitone',262144,fs,b);base=Quant(s,b);base.process(x[:65536])
        alt=Quant(s,b);bad=x[:65536].copy();bad[-256:,0]=1.2;alt.process(bad)
        ya,_=alt.process(x[65536:]);yb,_=base.process(x[65536:]);assert np.array_equal(ya[:,1],yb[:,1])
        h,l=residual(x[65536:],ya,b)
        for offset in (0,256,1024,4096,16384):
            v=h[offset:offset+BLOCK];w=window(BLOCK);fr,P=psd(v,l[offset:offset+BLOCK],fs)
            rec.append(dict(fs=fs,bits=b,offset=offset,clip_count=alt.stats()[0],window_audible=bands(fr,P)['audible'],
                            first_256_peak=max(abs(v[:256,0])),right_code_changes=0))
    save('dc-duration.csv',rows);save('headroom-trials.csv',guards);save('overload-recovery.csv',rec)
if __name__=='__main__':main()
