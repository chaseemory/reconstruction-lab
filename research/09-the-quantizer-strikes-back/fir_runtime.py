from measure import *
import time
def main():
    out=W/'fir.so';subprocess.run(['c++','-O3','-mcpu=native','-ffp-contract=off','-std=c++17','-shared','-fPIC',D/'fir.cpp','-o',out],check=True)
    lib=ct.CDLL(str(out));lib.fir_create.argtypes=[P,I,I,ct.c_uint64];lib.fir_create.restype=P
    lib.fir_run.argtypes=[P,P,P,I];lib.fir_destroy.argtypes=[P]
    rows=[]
    for group in ['weighted','fir']:
        for key,p in json.loads((D/(group+'-selected.json')).read_text()).items():
            fs,b=map(int,key.split('-'));h=np.array(p['h']);n=len(h)-1
            x=stimulus('multitone',131072,fs,b);ys=[]
            for chunk in [2048,313]:
                state=lib.fir_create(ptr(h),n,b,1);y=np.empty(x.shape,'i4');start=time.thread_time()
                for i in range(0,len(x),chunk):
                    length=min(chunk,len(x)-i);lib.fir_run(state,ptr(x[i:]),ptr(y[i:]),length)
                cpu=(time.thread_time()-start)*fs/len(x)*100;lib.fir_destroy(state);ys.append(y)
                if chunk==2048:occ=cpu
            assert np.array_equal(*ys);k=np.arange(len(h))
            # A conservative continuous guard bound by linear chord and |H''|.
            freq=np.linspace(0,fs/2,131073);spec=abs(fft.rfft(h,262144));stop=np.searchsorted(freq,40000)
            pad=(2*np.pi/262144)**2*sum(k*k*abs(h))/8
            gu=20*np.log10(max(spec[:stop+1])+pad)
            rows.append(dict(family=group,fs=fs,bits=b,order=n,occupancy=occ,partition_diff=0,guard_bound_db=gu,
                measured_guard_grid=p['guard'] if group=='weighted' else p['guard_peak'],peak_gain=p['peak_gain'],predicted=p['predicted'],
                l1=sum(abs(h)),rail_pad_lsb=1.5*sum(abs(h))+1,working_bytes=40*n,**measure(x,ys[0],fs,b)))
    save('fir-runtime.csv',rows)
if __name__=='__main__':main()
