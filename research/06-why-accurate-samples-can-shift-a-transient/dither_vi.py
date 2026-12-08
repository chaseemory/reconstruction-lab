from common_vi import *
from exact_vi import evaluate
from trials import OLD,OFF
import subprocess
def main():
    subprocess.run(['clang++','-O3','-std=c++17','-dynamiclib',D/'codes.cpp','-o',TMP/'codes.so'],check=True)
    fn=ct.CDLL(str(TMP/'codes.so')).compare
    U=np.ctypeslib.ndpointer(np.uint64,flags='C_CONTIGUOUS')
    fn.argtypes=[ct.c_int,ct.c_int,ct.c_int,lab.F,ct.c_uint64,ct.c_char_p,U];fn.restype=None
    output=D/'dither-locations.csv';output.write_text('seed,bits,method_index,repetition,sample,dither_integer,baseline_code,candidate_code\n')
    names=['outside','wing1','tail1','tail4','tail12','full','rounded-dot','ideal-output']
    result=[];seed=786123
    for sh,bw in OLD:
        s=lab.Signal(sh,bw)
        for off in OFF:
            hi,lo=s.grid(16*s.L,off);x=hi[::16].copy()
            samples=np.stack([render(x,'Standard',16,n) for n in names[:-2]]+[evaluate('Standard',16,x,None,'packed')[0],hi])
            counts=np.zeros((2,len(names),2),'u8')
            reps=1024
            fn(len(hi),len(names),reps,samples,seed,str(output).encode(),counts)
            for i,bits in enumerate((24,32)):
                for j,m in enumerate(names[1:],1):
                    neg,pos=map(int,counts[i,j]);n=len(hi)*reps
                    result.append(dict(method=m,method_index=j,seed=seed,shape=sh,hz=bw,off=off,bits=bits,samples=n,negative=neg,positive=pos,zero=n-neg-pos,max_code=int(bool(neg+pos)),rms_difference_FS=np.sqrt((neg+pos)/n)*2**(1-bits),peak_difference_FS=int(bool(neg+pos))*2**(1-bits)))
            seed+=1
        print(sh,bw,flush=True)
    save('dither.csv',result)
if __name__=='__main__':main()
