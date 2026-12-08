from experiments import *
import time, random, platform, os
spec=[]
for k,b,labels in [(1236,36.90625,'outside tail4 full scalar24 scalar56 intphase24 intphase32 intphase64 intphase80 gemm64 tile24 tile56 tile64 tile72 tile80 tile96 tile128 dd ddv'),(1490,44.5625,'tile72 tile80'),(1682,50.3125,'tile80 tile96'),(2256,67.5625,'tile96 tile128 ddv')]:
    spec.extend((k,b,label) for label in labels.split())
def bench(k,b,label,n,count,pace,rep):
    import re
    fn=lib();assert fn.singlethread()==0
    f=16
    rng=np.random.default_rng(79)
    a=rng.uniform(-.85,.85,(k+n+1024,2))
    values=np.array([int(v.as_integer_ratio()[0])<<(S-(v.as_integer_ratio()[1].bit_length()-1)) for v in a.flat],object).reshape(a.shape)
    mode=re.sub('[0-9]','',label) if label!='tail4' else label
    if label.startswith('mix'):
        digits=re.fullmatch(r'mix(\d+)x(\d+)',label);mode='fastB';mixbits,mixcb=map(int,digits.groups())
    if mode in ('outside','tail4','full'):
        x=a.copy();c=vi.bank('Standard',16)[4];out=np.empty((n*16,2));which=vi.METHODS.index(label)
        def run(h):vi.native()(which,16,k,h,c,out,n)
        panel=c.nbytes;workspace=0
    else:
        bits=53 if mode in ('dd','ddv') else mixbits if label.startswith('mix') else int(label[len(mode):])
        cb=max(bits,64) if mode not in ('dd','ddv') else 53
        if label.startswith('mix'):cb=mixcb
        z=Native(k,b,f,mode,bits,cb,cb,rounded(values,'dd' if mode in ('dd','ddv') else 'fixed',bits))
        x=z.x;c=z.c;out=np.empty((16*n,2,2),float if mode in ('dd','ddv') else 'u8')
        def run(h):z.run(n,h,out)
        panel=c.nbytes;workspace=(min(n,16) if mode=='tile' else n)*2*x.shape[-1]*k*8+n*2*x.shape[-1]*15*c.shape[-1]*8 if mode in ('tile','gemm') else 0
    history=x[:k+n].copy();row=history.strides[0]
    encode=os.environ.get("VII_ENCODE")=="1" and mode.startswith("fast")
    if encode:
        v=rounded(values,'fixed',bits)>>(S-bits+1)
        words=32 if bits<=32 else 64 if bits<=64 else 128
        if words<128:source=np.asarray(v,'i4' if words==32 else 'i8')
        else:
            source=np.empty((*v.shape,2),'u8');source[...,0]=v%(1<<64);source[...,1]=(v>>64)%(1<<64)
        fn.encode.argtypes=[I]*4+[P,P]
    if mode.startswith('fast'):
        tile={'fastA':8,'fast':16,'fastB':32,'fastC':64}[mode]
        workspace=tile*2*x.shape[-1]*k*8+n*2*x.shape[-1]*15*c.shape[-1]*8
    def work(i):
        ct.memmove(ptr(history),ptr(history)+n*row,k*row)
        if encode:fn.encode(words,2*n,x.shape[-1],z.radix,ptr(source)+(i*n%1024)*source.strides[0],ptr(history)+k*row)
        else:ct.memmove(ptr(history)+k*row,ptr(x)+(i*n%1024)*row,n*row)
        run(history)
    for i in range(8):work(i)
    trace=[];delta=n/48000;cnt=np.empty(2,'u8');fn.counters(P(ptr(cnt)));before=cnt.copy()
    cpu=time.process_time();start=time.monotonic()
    for i in range(count):
        release=start+i*delta
        if pace and (wait:=release-time.monotonic())>0:
            if os.environ.get('VII_MACH_TIMER'):fn.wait_nanos(ct.c_uint64(int(wait*1e9)))
            else:time.sleep(wait)
        t=time.monotonic();work(i);end=time.monotonic()
        trace.append((end-t,end-release))
    used=time.process_time()-cpu;wall=time.monotonic()-start;fn.counters(P(ptr(cnt)))
    data=np.array(trace)
    if pace:
        with gzip.open(D/'hardware'/f'{k}-{label}-{n}-{rep}.f64.gz','wb') as stream:stream.write(data.astype('<f8').tobytes())
    q=np.quantile(data[:,1] if pace else data[:,0],[.5,.99,.999,1],method='inverted_cdf')
    return dict(k=k,beta=b,method=label,encoded=int(encode),block=n,rep=rep,paced=int(pace),blocks=count,occupancy=used/(count*delta),wall_audio=wall/(count*delta),instructions_frame=(cnt-before)[0]/(n*count),cycles_frame=(cnt-before)[1]/(n*count),work_median_us=np.median(data[:,0])*1e6,p50_us=q[0]*1e6,p99_us=q[1]*1e6,p999_us=q[2]*1e6,max_us=q[3]*1e6,misses=int(sum(data[:,1]>delta)) if pace else '',coef_bytes=panel,history_bytes=history.nbytes,out_bytes=out.nbytes,matrix_workspace_bytes=workspace,checksum=str(out.view('u8').sum()),os=platform.platform())
def main():
    (D/'hardware').mkdir(exist_ok=True)
    pace=sys.argv[1]=='paced';rnd=random.Random(770)
    configs=[v for v in spec if not pace or (v[0],v[2]) in {(1236,'outside'),(1236,'tail4'),(1236,'tile24'),(1236,'tile64'),(1236,'tile80'),(1236,'tile96'),(1236,'tile128'),(1490,'tile72'),(1682,'tile80'),(2256,'tile96')}]
    rows=[]
    for rep in range(2 if pace else 3):
        rnd.shuffle(configs)
        for k,b,label in configs:
            row=bench(k,b,label,256,1875 if pace else 80,pace,rep);rows.append(row)
            save(('paced' if pace else 'throughput')+'.csv',rows)
            print(k,label,round(row['occupancy'],3),row['misses'],flush=True)
if __name__=='__main__':main()
