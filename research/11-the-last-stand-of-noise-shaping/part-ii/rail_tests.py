from lifecycle import *
def main():
    init_large();records=[];rows=table(HERE/'implementation/rail-certificates.csv')
    for row in rows:
        fs,b,p=int(row['fs']),int(row['bits']),row['profile'];scale=2**(b-1);N=8192
        for rail in ('positive','negative'):
            reserve=float(row[rail+'_rail_reserve'])
            for delta in (-1.,0.,1.,reserve-.25):
                margin=reserve-delta;dc=(1-margin/scale)*(1 if rail=='positive' else -1)
                x=np.zeros((N,2));x[:,0]=dc;x[:,1]=.2*np.cos(.008*np.arange(N))
                q=stream(p,fs,b,97);out=q.process(x)[0];clean=stream(p,fs,b,97).process(np.column_stack([np.zeros(N),x[:,1]]))[0]
                assert np.array_equal(out[:,1],clean[:,1])
                if delta<=0:assert q.stats()[0]==0 and q.stats()[1]==0
                records.append(dict(fs=fs,bits=b,profile=p,rail=rail,margin_lsb=margin,LSB_inside_analytic_boundary=-delta,frames=N,clips=int(q.stats()[0]),faults=int(q.stats()[1]),other_channel_differences=0))
        # Separate implementation checks a directly indexed RNG for a new rate and depth epoch.
        dest=sum(RATES)-fs;bb=56-b;seed=97;at=16387
        z=stimulus('multitone',256,dest,bb)
        q=stream(p,dest,bb,seed,at).process(z)[0];o=Quantizer(p,dest//16,dest,bb,seed,frame=at)
        assert np.array_equal(q,np.array([[o.sample(float(v),c) for c,v in enumerate(pair)] for pair in z]))
    try:Quantizer('Deep',96000,768000,32)
    except ValueError:pass
    else:raise AssertionError('8× accepted')
    save('rail-probes.csv',records)
if __name__=='__main__':main()
