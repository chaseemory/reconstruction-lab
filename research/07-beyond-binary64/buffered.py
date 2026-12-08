"""Measured scheduled releases with an explicit finite render-ahead budget."""
from hardware7 import *
def main():
    os.environ.update(VII_ENCODE='1',VII_MACH_TIMER='1')
    assert ct.CDLL(None).pthread_set_qos_class_self_np(0x21,0)==0
    configs=[(1236,36.90625,'outside'),(1236,36.90625,'tail4'),(1236,36.90625,'fastB80'),(1236,36.90625,'fastB128'),(1336,39.9375,'mix66x76'),(1490,44.5625,'mix64x88'),(1490,44.5625,'mix66x88'),(1682,50.3125,'fastB80'),(2256,67.5625,'fastB96'),(2566,76.8125,'fastB128'),(3026,90.625,'fastB128')]
    rows=[];rnd=random.Random(785)
    for rep in range(3):
        rnd.shuffle(configs)
        for k,b,m in configs:rows.append(bench(k,b,m,256,128,False,10+rep))
    save('final-cost.csv',rows)
    out=[]
    for k,b,m in configs:
        if m=='tail4' or (k,m)==(1236,'fastB80') or k==3026:continue
        n=512;count=1875;rep=15;r=bench(k,b,m,n,count,True,rep)
        with gzip.open(D/'hardware'/f'{k}-{m}-{n}-{rep}.f64.gz','rb') as io:t=np.frombuffer(io.read(),'<f8').reshape(-1,2)
        for depth in (1,2,4):
            r[f'misses_depth{depth}']=int(np.sum(t[:,1]>depth*n/48000))
        out.append(r);save('buffered-stream.csv',out);print(k,m,r['occupancy'],r['misses_depth1'],r['misses_depth4'],flush=True)
if __name__=='__main__':main()
