from trials import *
import subprocess,shutil
def main():
    dest=TMP/'orders';dest.mkdir(exist_ok=True)
    subprocess.run(['clang++','-O3','-mcpu=apple-m1','-ffp-contract=off','-Drun=archived','-c',TMP/'outside.cpp','-o',dest/'outside.o'],check=True)
    for args,out in [(['-dynamiclib'],'order.so'),([TMP/'bench.cpp'],'bench')]:
        subprocess.run(['clang++','-O3','-std=c++17','-mcpu=apple-m1','-ffp-contract=off',D/'order.cpp',dest/'outside.o',*args,'-o',dest/out],check=True)
    shutil.copy(TMP/'standard.lanes',dest)
    code=(D/'hardware.py').read_text();start=code.index('names=');end=code.index('\nhost,',start)
    (dest/'hardware.py').write_text(code[:start]+"names=['outside','chronological','antichronological','blocktree']"+code[end:])
    fn=ct.CDLL(str(dest/'order.so')).ordered;fn.argtypes=native().argtypes;fn.restype=None
    rows=[]
    for sh,b in OLD:
        s=lab.Signal(sh,b);feat=s.features()
        for off in OFF:
            h,l=s.grid(16*s.L,off);x=h[::16].copy();k=1236;hist=x[(np.arange(k+len(x))-k//2)%len(x)]
            st=np.stack([hist,-hist],axis=1);ph,pl=evaluate('Standard',16,x,None,'packed')
            for j,m in enumerate(['outside','chronological','antichronological','blocktree']):
                y=np.empty((16*len(x),2));fn(j,16,k,st,bank('Standard',16)[4],y,len(x))
                assert np.array_equal(y[::16,0].view('u8'),x.view('u8'))
                e=(y[:,0]-h)-l;v,res=spectral(s,e);t=lab.temporal(s,feat,off,res)
                rows.append(dict(method=m,shape=sh,hz=b,off=off,runtime_rms=np.sqrt(np.mean(((y[:,0]-ph)-pl)**2)),**v,**t))
    save('chronological.csv',rows)
if __name__=='__main__':main()
