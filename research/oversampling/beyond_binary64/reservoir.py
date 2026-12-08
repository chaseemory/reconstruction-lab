"""Model a music player's finite render-ahead queue; benchmark the actual producer."""
from hardware7 import *
def main():
    assert ct.CDLL(None).pthread_set_qos_class_self_np(0x21,0)==0
    assert lib().singlethread()==0
    fn=lib();fn.encode.argtypes=[I]*4+[P,P]
    rows=[]
    for k,b,label,xb,cb in [(1490,44.5625,'mix66x88',66,88),(1236,36.90625,'outside',53,53),(1682,50.3125,'fastB80',80,80),(2256,67.5625,'fastB96',96,96),(1236,36.90625,'fastB128',128,128),(2566,76.8125,'fastB128',128,128),(1490,44.5625,'mix64x88',64,88)]:
        n=512;cap=32;low=16;count=2048;Tsec=n/48000;rr=np.random.default_rng(765)
        raw=rr.uniform(-.8,.8,(k+2048+n,2));sigval=np.array([rn(m,d.bit_length()-1-S) for m,d in (float(x).as_integer_ratio() for x in raw.flat)],object).reshape(raw.shape)
        if label=='outside':
            memory=raw[:k+n].copy();out=np.empty((n*16,2));c=vi.bank('Standard',16)[4]
            def work(i):
                ct.memmove(ptr(memory),ptr(memory)+n*16,k*16)
                ct.memmove(ptr(memory)+k*16,ptr(raw)+(n*i%2048)*16,n*16)
                vi.native()(0,16,k,memory,c,out,n)
        else:
            values=rounded(sigval,'fixed',xb);codes=values>>(S-xb+1)
            words=64 if xb<=64 else 128
            if words==128:
                src=np.empty((*codes.shape,2),'u8');src[...,0]=codes%(1<<64);src[...,1]=(codes>>64)%(1<<64)
            else:src=np.asarray(codes,'i8')
            obj=Native(k,b,16,'fastB',xb,cb,cb,values[:k+n]);memory=obj.x;row=memory.strides[0];out=np.empty((n*16,2,2),'u8')
            def work(i):
                ct.memmove(ptr(memory),ptr(memory)+n*row,k*row)
                fn.encode(words,n*2,memory.shape[-1],obj.radix,ptr(src)+(i*n%2048)*src.strides[0],ptr(memory)+k*row)
                obj.run(n,memory,out)
        for i in range(cap):work(i)
        cpu=time.process_time();start=time.monotonic();trace=[];missing=0;minimum=cap
        for i in range(count):
            now=time.monotonic()
            # cap+i blocks have already been produced; consumption starts at t=0.
            filled=cap+i-(now-start)/Tsec
            if filled>=cap-1e-5:fn.wait_nanos(ct.c_uint64(int((filled-low)*Tsec*1e9)))
            t=time.monotonic();work(cap+i);end=time.monotonic()
            deadline=start+(cap+i)*Tsec
            missing+=end>deadline;minimum=min(minimum,(deadline-end)/Tsec)
            trace.append((end-t,end-deadline))
        elapsed=time.monotonic()-start;used=time.process_time()-cpu;v=np.array(trace)
        with gzip.open(D/'hardware'/f'reservoir-{k}-{label}.f64.gz','wb') as g:g.write(v.astype('<f8').tobytes())
        q=np.quantile(v[:,0],[.99,.999,1],method='inverted_cdf')*1000
        rows.append(dict(k=k,beta=b,method=label,block=n,queued_initial=cap,refill_at=low,blocks=count,elapsed_sec=elapsed,cpu_per_audio=used/(count*Tsec),minimum_reserve_ms=minimum*Tsec*1000,late_blocks=missing,work_p99_ms=q[0],work_p999_ms=q[1],work_max_ms=q[2],checksum=str(out.view('u8').sum())))
        save('reservoir.csv',rows);print(label,k,missing,round(minimum*Tsec*1000,1),flush=True)
if __name__=='__main__':main()
