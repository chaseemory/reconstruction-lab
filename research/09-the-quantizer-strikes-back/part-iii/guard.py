"""Adaptive enclosure. Retain unresolved designs separately from successful certificates."""
from runtime3 import *
from design import transfer
def upper(s,lo,hi,fs):
    with np.errstate(divide='ignore'):
        x=np.maximum(0,np.sin(np.pi*lo/fs)**2-3e-15);y=np.minimum(1,np.sin(np.pi*hi/fs)**2+3e-15)
        log=np.zeros(len(x))
        def poly(b,c):
            a=(1+c+b)-2*(1+c)*y-4e-14;d=(1+c+b)-2*(1+c)*x+4e-14
            l=np.where(a*d<=0,0,np.minimum(a*a,d*d))
            return l+4*max(0,abs(1-c)-3e-15)**2*x*(1-y), np.maximum(a*a,d*d)+4*(abs(1-c)+3e-15)**2*y*(1-x)
        for b,c,a,d in s:log+=np.log(poly(b,c)[1])-np.log(poly(a,d)[0])
        return 10/np.log(10)*log+1e-7
def certify(s,fs,end,threshold):
    f=np.linspace(0,end,8193);lo=f[:-1];hi=f[1:];best=-np.inf;checked=0
    for depth in range(22):
        val=upper(s,lo,hi,fs);checked+=len(lo);keep=val>threshold
        best=max(best,np.max(val[~keep],initial=-np.inf))
        if not np.any(keep):return True,best,checked,depth
        lo=lo[keep];hi=hi[keep]
        mid=(lo+hi)/2
        if max(20*np.log10(np.maximum(abs(transfer(s,mid,fs)),1e-300)))>threshold+1e-8:
            return False,max(best,max(val)),checked,depth
        lo,hi=np.r_[lo,mid],np.r_[mid,hi]
    return False,max(best,max(val)),checked,depth
def main():
    cache={};rows=[]
    for label,fs,b,s in candidates():
        if not len(s):continue
        k=(s.tobytes(),fs)
        if k not in cache:
            v=metrics(s,fs,16384)
            # Certify to within 0.01 dB of the measured maximum, or more tightly if a policy is near its limit.
            guard=min(0,v['g40000']+.01) if v['g40000']<0 else v['g40000']+.01
            cap=float(''.join(c for c in label.split('n')[0] if c.isdigit()) or 100)
            peak=min(cap,v['peak']+.01) if v['peak']<cap else v['peak']+.01
            cache[k]=[certify(s,fs,40000,guard),certify(s,fs,fs/2,peak)]
        g,p=cache[k]
        rows.append(dict(policy=label,fs=fs,bits=b,guard_certified=g[0],guard_upper_db=g[1],guard_cells=g[2],
            peak_certified=p[0],peak_upper_db=p[1],peak_cells=p[2]))
    save('adaptive-guard.csv',rows)
if __name__=='__main__':main()
