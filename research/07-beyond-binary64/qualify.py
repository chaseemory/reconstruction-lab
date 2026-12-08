"""Foreground-QoS local trials with real fixed-word ingress, after exploratory work."""
from hardware7 import *
def main():
    os.environ['VII_ENCODE']='1'
    syscall=ct.CDLL(None).pthread_set_qos_class_self_np
    if syscall(0x21,0):raise RuntimeError('QoS request failed')
    opts=[(1236,36.90625,m) for m in ('outside','tail4','full','fastB24','fastB56','fastB64','fastB72','fastB80','fastB96','fastB128','ddv')]+[(1490,44.5625,'fastB72'),(1682,50.3125,'fastB80'),(2256,67.5625,'fastB96')]
    rows=[];rng=random.Random(780)
    for rep in range(3):
        rng.shuffle(opts)
        for k,b,m in opts:
            r=bench(k,b,m,256,128,False,rep);rows.append(r)
        save('qualified-cost.csv',rows)
    paced=[v for v in opts if v[2] in ('outside','fastB64','fastB80','fastB96','fastB128') and (v[0]==1236 or v[2]=='fastB80')]
    for n,reps in ((256,1875),(1024,1000)):
        rng.shuffle(paced)
        for k,b,m in paced:
            r=bench(k,b,m,n,reps,True,4)
            rows.append(r);save('qualified-stream.csv',[a for a in rows if a['paced']]);print(n,k,m,r['misses'],flush=True)
if __name__=='__main__':main()
