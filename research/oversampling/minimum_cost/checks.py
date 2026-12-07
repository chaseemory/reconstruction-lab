"""Independent 80-decimal coefficient/packing audit, impulse test and Pareto bank digests."""
from transients import *
from verify import audit
import hashlib
def run():
    rows=[];spec=[]
    for label,band,k,b,a in profiles():
        ds=design(k,b,a);mid=8*k
        # Audit every unique coefficient independently, evaluating the even window
        # directly rather than reusing the MPFR generator's Bessel polynomial.
        norm=mp.besseli(0,b)
        exact=[mp.mpf(0)]*(2*mid+1);exact[mid]=mp.mpf(1)
        for j in range(1,mid):
            if j%16:
                t=mp.mpf(j)/mid
                v=mp.sincpi(mp.mpf(j)/16)*(1+a*t*t)*mp.besseli(0,b*mp.sqrt(1-t*t))/norm
                exact[mid-j]=exact[mid+j]=v
        assert np.array_equal(np.array([float(z) for z in exact]).view('u8'),ds[0].view('u8'))
        for pad in (32,64,128):
            bounded=audit(k,b,a,band,320,pad)
            if all(max(r['pass_bound'],r['stop_bound'])<=1e-16 for r in bounded):break
        assert all(max(r['pass_bound'],r['stop_bound'])<=1e-16 for r in bounded)
        spec.extend([dict(profile=label,**r) for r in bounded])
        for f in FACTORS:
            h,q,hi,lo,c=data(k,b,a,f);eh=exact[::16//f]
            for p in range(1,f//2):
                u=eh[f-p:k*f//2:f];v=eh[p:k*f//2:f]
                assert np.array_equal([float(x+y) for x,y in zip(u,v)],c[:,2*p-2])
                assert np.array_equal([float(x-y) for x,y in zip(u,v)],c[:,2*p-1])
            n=k+2;x=np.zeros((n+k,2));x[k]=[1.,-1.]
            y=np.empty((n*f,2));fn(f,k,x,lanes(c,f),y,n)
            assert np.array_equal(y[:len(hi),0],hi) and np.array_equal(y[:len(hi),1],-hi)
            assert not y[len(hi):].any()
            rows.append(dict(profile=label,factor=f,unique_master_weights=mid+1,binary64_mismatches=0,packed_words=c.size,impulse_samples=y.size,impulse_mismatches=0,copy_cases=6))
    table('independent',rows);table('profile-bounds',spec)
    records=[]
    for r in read('frontier'):
        if r['verified']=='0':continue
        k=int(r['k']);ds=design(k,float(r['beta']),float(r['shape']))
        for f in FACTORS:
            h,q,hi,lo,c=subsets(ds,f)
            records.append(dict(band=r['band'],target=r['target'],k=k,beta=r['beta'],shape=r['shape'],factor=f,raw_sha256=hashlib.sha256(h.tobytes()).hexdigest(),packed_sha256=hashlib.sha256(c.tobytes()).hexdigest()))
    table('frontier-hashes',records)
if __name__=='__main__':run()
