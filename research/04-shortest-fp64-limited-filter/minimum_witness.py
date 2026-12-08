"""Actual in-band violation witnesses at the adjacent supports for the 20 kHz target."""
from verify import *
def main():
    rows=[];band=BANDS[0]
    for r in read('screen'):
        if int(r['target'])!=320 or int(r['k']) not in (236,238,240):continue
        k,b,a=int(r['k']),float(r['beta']),float(r['shape'])
        ds=design(k,b,a); M=1<<(16*k*16-1).bit_length()
        _,_,hi,lo,_=subsets(ds,16);e=response(hi,lo,16,M);whole=np.r_[e,e[-2:0:-1]]
        peaks=[]
        for f in FACTORS:
            n=M*f//16;v=whole.reshape(-1,n).sum(axis=0)[:n//2+1]
            ny=M//32;peak=max(max(abs(v[:math.floor(band*ny)+1])),max(abs(v[math.ceil((2-band)*ny):])))
            if peak<=1.1e-16:
                _,_,h,l,_=subsets(ds,f)
                for x,t in [(band/(2*f),1),((2-band)/(2*f),0)]:
                    peak=max(peak,abs(oracle(h,len(h),f,x,t)+oracle(l,len(h),f,x,0)))
            peaks.append(peak)
        rows.append(dict(k=k,beta=b,shape=a,grid=M,maximum_witness=max(peaks),witness_db=db(max(peaks)),violates=int(max(peaks)>1e-16+1e-27)))
    table('minimum-witness',rows)
if __name__=='__main__':main()
