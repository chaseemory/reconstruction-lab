from transients import *
from time import perf_counter_ns
def run():
    beta=candidates()[4]['deploy']
    subprocess.run(['clang++','-O3','-std=c++20','-mcpu=apple-m1',D/'init.cpp','-o',T/'init'],check=True)
    with (D/'initialization.csv').open('w') as out:
        out.write('factor,method,compact_bytes,median_us,p95_us\n');out.flush()
        for f in F:
            subprocess.run([T/'init',str(f),B/(name(16,beta)+'-derived.f64'),B/(name(f,beta)+'-rounded.packed')],stdout=out,check=True)
    rows=[]
    rng=np.random.default_rng(551);n=64
    stereo=rng.uniform(-.5,.5,(K+n,2));out=np.empty((n*16,2))
    for f in F:
        y=out[:n*f];cases=[(36,'direct'),(beta,'rounded'),(candidates()[f]['bespoke_deploy'],'rounded')]
        timings=defaultdict(list)
        for iteration in range(43):
            indices=rng.permutation(len(cases))
            for i in indices:
                b,m=cases[i];c=panel(f,b,m);start=perf_counter_ns()
                if f<=4:low(f,n,stereo,c,y)
                else:high(f,stereo,c,y,n)
                dt=(perf_counter_ns()-start)/1000
                if iteration>=3:timings[(b,m)].append(dt)
        for (b,m),t in timings.items():
            rows.append(dict(factor=f,beta=b,mode=m,source_frames=n,stereo=True,repetitions=len(t),median_us=np.median(t),p95_us=np.quantile(t,.95),folded_products_per_channel_input=2048*(f-1),compact_bytes=2048*(f-1)*8,native_panel_bytes=panel(f,b,m).nbytes,history_bytes=(K+n)*16))
    table('mac-cost',rows)
if __name__=='__main__':run()
