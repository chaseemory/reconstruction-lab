"""Independent precision, boundary, and evaluation-density checks for the two band definitions."""
from validate_x import *
def main():
    init_large();output=[];fs=768000;n=6144;u=np.arange(n);base=np.random.default_rng(124).integers(-8,9,24)
    base=base-base.mean();fixture=np.tile(base,n//24)
    for bits in (24,32):
        carrier=fixture*2.**(-bits+1);known=17;f=fft.rfftfreq(n,1/fs)
        for target in (-330,-380,-395,-400,-405,-410,-415,-420,-435,-450,-455,-460,-465,-470,-480,-500):
            a=10.**(target/20)*np.sin(2*np.pi*known*u/n)
            for v in ('audio','protected-audio','source','protected-source'):
                gain=transfer(v,f,fs)
                for m in range(3):
                    mult=gain*(2j*np.pi*f/(fs/16))**m
                    h=fft.irfft(fft.rfft(carrier+a)*mult);gold=fft.irfft(fft.rfft(a)*mult)
                    out=np.sqrt(np.mean(h*h));want=np.sqrt(np.mean(gold*gold))
                    output.append(dict(bits=bits,view=v,derivative=m,target=target,expected=want,measured=out,relative_db=20*np.log10(out/want),discrepancy_rms=np.sqrt(np.mean((h-gold)**2))))
    table('meter-floor.csv',output)
    s=stimulus('background',5000);h,l=s.grid(1536,160);y=standard(h[::16].copy());pad=49152
    xx=y[np.arange(-8192-pad,len(y)+pad)%len(y)];rows=[]
    for name in ('retune360','deep','free18n48','free18n48guard12'):
        sos=next(a for k,a,*_ in candidates(fs,32) if k==name)
        qh,ql,_=encode(xx,name,sos,32,11);e=(qh+ql)[8192:]
        for guard in (6144,12288,24576,49152):
            v=e[pad-guard:pad+len(y)+guard];f=fft.rfftfreq(len(v),1/fs)
            for width,margin in ((60,600),(30,300)):
                g=np.where(f<20000,.5*special.erfc((f-20000+margin)/(width*np.sqrt(2))),0)
                a=fft.rfft(v)*g
                vals=[np.mean(fft.irfft(a*(2j*np.pi*f/48000)**d)[guard:guard+len(y)]**2) for d in range(3)]
                rows.append(dict(name=name,guard=guard,width=width,margin=margin,**{f'M{2*i}':v for i,v in enumerate(vals)}))
    table('protected-convergence.csv',rows)
    p,anc=geometry(s,'full',fs);w=2*np.pi*fft.rfftfreq(len(y),1/16)
    out=[];gold=None
    for d in (1,2,4):
        ei=(y-h)-l;z=series(ei[None,:]);res=np.zeros((1,len(y)*d//2+1),complex);res[:,:z.shape[1]]=z
        if d>1:res[:,-1]=0 # former Nyquist stays one cosine coefficient off grid
        e=real_series(res,len(y)*d);z=series(e);omega=2*np.pi*fft.rfftfreq(len(y)*d,1/(16*d))
        current=shifts(z,omega,None,p,anc,160,fs)[0]
        if gold is None:gold=current
        for k in (0,2,4):
            out.append(dict(oversampling=d,feature=LABELS[k],shift_s=current[k,0],difference_s=current[k,0]-gold[k,0]))
    table('density-convergence.csv',out)
if __name__=='__main__':main()
