"""Clipping an actual Standard intersample peak and exercising transport state changes."""
from measure import *
def main(lab):
    sys.path.insert(0,lab)
    from filters import banks,native
    points=getchoices();rows=[];events=[]
    # Fs/4 with both source extrema .99, analytical intersample peak .99*sqrt(2).
    x=np.tile([.99,.99,-.99,-.99],4096);z=native(banks()['Standard'],x,48000)
    for bits in (24,32):
        p=next(r for r in points if r['fs']==768000 and r['bits']==bits)
        for pad in (0,2,3.1):
            y=np.stack([z,-z],axis=1)*10**(-pad/20);q=Quant(p['sos'],bits);v,_=q.process(y)
            rows.append(dict(bits=bits,pad_db=pad,source_peak=max(abs(x)),intersample_peak=max(abs(y[:,0])),clips=q.stats()[0],**measure(y,v,768000,bits)))
    for start,end in [(points[-1],points[-2]),(points[-2],points[3]),(points[3],points[-1])]:
        old=Quant(start['sos'],start['bits'],seed=53);prior=stimulus('multitone',16384,start['fs'],start['bits']);old.process(prior)
        old.lib.reset(old.p);new=Quant(end['sos'],end['bits'],seed=79);ref=Quant(end['sos'],end['bits'],seed=79)
        block=stimulus('fade',32768,end['fs'],end['bits']);y,_=new.process(block);a,_=ref.process(block)
        assert np.array_equal(y,a)
        events.append(dict(old_fs=start['fs'],old_bits=start['bits'],new_fs=end['fs'],new_bits=end['bits'],restart_diff=0,frames=len(a)))
    save('overshoot.csv',rows);save('reconfiguration.csv',events)
if __name__=='__main__':main(sys.argv[1])
