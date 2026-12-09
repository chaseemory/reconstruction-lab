"""Three bounded queues/workers on an ordinary M1 scheduler, with absolute release times."""
from external import *
import queue, threading, time

def run(fs,depth,block,count,vi,eq_lib):
    rate=fs//16
    bank=vi.bank('Standard',16); taps=bank[4]; convolution=vi.native()
    p=next(p for p in getchoices() if p['fs']==fs and p['bits']==32)
    quant=Quant(p['sos'],32,4)
    eq_state=eq_lib.eq_new(fs)
    period=block/rate;t0=time.perf_counter()+.1
    qa,qb=queue.Queue(depth),queue.Queue(depth)
    work=np.zeros((3,count));lat=np.zeros(count);checksum=0
    # A periodic stereo stream lets us check original samples and history at every block.
    source=stim()
    def fir():
        prior=np.zeros((1236,2));hist=np.empty((1236+block,2))
        for i in range(count):
            release=t0+i*period;delay=release-time.perf_counter()
            if delay>0:time.sleep(delay)
            tick=time.thread_time_ns();hist[:1236]=prior;idx=(np.arange(block)+block*i)%len(source)
            hist[1236:]=source[idx];z=np.empty((16*block,2))
            convolution(0,16,1236,hist,taps,z,block)
            assert np.array_equal(z[::16],hist[618:618+block])
            prior[:]=hist[block:];work[0,i]=time.thread_time_ns()-tick;qa.put(z)
    def peq():
        for i in range(count):
            z=qa.get();tick=time.thread_time_ns();eq_lib.eq_block(eq_state,ptr(z),len(z));work[1,i]=time.thread_time_ns()-tick;qb.put(z)
    def output():
        nonlocal checksum
        for i in range(count):
            z=qb.get();tick=time.thread_time_ns();y,_=quant.process(z);checksum+=int(y[(17*i)%len(y),0])
            work[2,i]=time.thread_time_ns()-tick;lat[i]=time.perf_counter()-(t0+i*period)
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(3) as ex:
        jobs=[ex.submit(f) for f in [fir,peq,output]]
        for j in jobs:j.result()
    eq_lib.eq_free(eq_state)
    assert not any(quant.stats()[:2])
    return dict(fs=fs,bits=32,source_block=block,depth=depth,blocks=count,seconds=count*period,
        fir_cpu_pct=work[0].mean()/1e7/period,peq_cpu_pct=work[1].mean()/1e7/period,quant_cpu_pct=work[2].mean()/1e7/period,
        period_ms=period*1000,finish_p99_ms=np.percentile(lat,99)*1000,finish_p999_ms=np.percentile(lat,99.9)*1000,
        finish_max_ms=max(lat)*1000,one_period_late=int(sum(lat>period)),buffered_late=int(sum(lat>depth*period)),checksum=checksum)
def stim():
    t=np.arange(65536)*2*np.pi/65536
    return np.stack([.26*np.sin(t*773)+.07*np.cos(t*9217),.21*np.sin(t*2137)+.04*np.cos(t*911)],axis=1)
if __name__=='__main__':
    sys.path.insert(0,sys.argv[1]);from filters import ref
    eq();l=ct.CDLL(str(W/'eq/target/release/libpeq_ix.dylib'))
    l.eq_new.argtypes=[I];l.eq_new.restype=P;l.eq_block.argtypes=[P,P,ct.c_size_t];l.eq_free.argtypes=[P]
    long='--long' in sys.argv[2:]
    rows=[]
    for fs in (705600,768000):
        for depth in ((32,) if long else (2,4)):
            rows.append(run(fs,depth,128,16384 if long else 4096,ref.vi,l))
            save('pipeline-long-m1.csv' if long else 'pipeline-m1.csv',rows)
