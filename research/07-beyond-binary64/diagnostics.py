from soft import *
import time
def main():
    subprocess.run(['clang++','-O3','-ffp-contract=off','-dynamiclib','-I/opt/homebrew/include',D/'soft.cpp','-L/opt/homebrew/lib','-lmpfr','-o',T/'soft-fast.so'],check=True)
    l=ct.CDLL(str(T/'soft-fast.so'));l.prepare113.argtypes=[I,I,I,P,P];l.prepare113.restype=P;l.run113.argtypes=[P,I,I,I,P];l.free113.argtypes=[P]
    k,b=1236,36.90625;s=sig('background',5000);n=s.L;h=grid(s,160);x=rounded(h[::16],'float',113)
    st=triple(x[(np.arange(k+n)-k//2)%n]);c=triple(panels(k,b,16,'float',113)[1]);out=np.zeros((n*16,3))
    context=l.prepare113(k,16,n,ptr(st),ptr(c));rows=[]
    for rep in range(3):
        t=time.process_time();w=time.monotonic()
        for ch in range(2):l.run113(context,k,16,n,ptr(out))
        elapsed=time.process_time()-t
        rows.append(dict(rep=rep,stereo_frames=n,occupancy=elapsed*48000/n,wall_s=time.monotonic()-w,**measure(s,features('background',5000),160,residual(join3(out),S,h))))
    l.free113(context);save('binary128-native.csv',rows)
    tests=[]
    for sh,bw in [('background',5000),('hold4',19500)]:
        s=sig(sh,bw);h=grid(s,44)
        for level in (0,-24,-48,-80):
            z=np.array([rn(v,-level) for v in h],object)
            for source in ('analytical','float64'):
                x=z[::16] if source=='analytical' else rounded(z[::16],'float',53)
                for e in (0, int(max(abs(v) for v in x).bit_length()-S)):
                    xx=np.array([rn(v,e) for v in x],object);qx=rounded(xx,'fixed',80)
                    dot=conv(qx,k,b,16,'fixed',80);y=np.array([rn(quant_exact(v,2*S,'fixed',80),-e) for v in dot],object)
                    err=residual(y,S,z);tests.append(dict(shape=sh,source=source,level=level,block_exp=e,relative_rms=np.linalg.norm(err)/np.linalg.norm(np.ldexp(np.asarray(z,float),-S)),wave_rms=np.sqrt(np.mean(err**2))))
    save('block-scaling.csv',tests)
if __name__=='__main__':main()
