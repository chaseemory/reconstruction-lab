from four import *
from measure import stimulus, residual, psd
import tempfile,struct,subprocess
def main():
    init_large();rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'arithmetic'
        subprocess.run(['c++','-O3','-std=c++17','-I/opt/homebrew/include',str(HERE/'arithmetic.cpp'),'-o',str(exe)],check=True)
        for r in banks():
            fs,b,name=r['output_hz'],r['bits'],r['profile'];n=65536
            x=stimulus('multitone',n,fs,b);s=bank(name,fs,b);q=Quant(s,b,4,seed=97)
            y,tr=q.process(x,True);assert np.array_equal(y,Quant(s,b,4,seed=97).process(x)[0])
            h,l=residual(x,y,b);data=[]
            for c in (0,1):
                z=np.column_stack((tr[:,c,0],np.ldexp(h[:,c],b-1),np.ldexp(l[:,c],b-1),tr[:,c,1]))
                buf=struct.pack('<ii',len(s),n)+np.array(r['packed'],'<f8').tobytes()+z.astype('<f8').tobytes()
                data.append(np.frombuffer(subprocess.check_output([str(exe)],input=buf),'<f8').reshape(n,3))
            a=np.ldexp(np.stack(data,axis=1),1-b)
            for j,label in enumerate(('total_arithmetic','merge_and_innovation','feedback_state_and_sum')):
                v=a[16384:,:,j];f,p=psd(v,np.zeros_like(v),fs)
                rows.append(dict(fs=fs,bits=b,profile=name,stage=label,peak=np.max(abs(v)),rms=np.sqrt(np.mean(v*v)),audible_power=p[f<=20000].sum()*f[1],source_power=p[f<=fs/32].sum()*f[1]))
    save('arithmetic.csv',rows)
if __name__=='__main__':main()
