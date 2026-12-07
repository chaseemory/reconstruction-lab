"""Enclose off-grid response. Apply the prior Newton method in manageable chunks."""
from lab import *
import csv,subprocess
def bound(v,norm,step,allow):
    order=24
    def cells(a):
        local=0.
        for i in range(0,(len(a)-1)//2+1,16384):
            count=min(16384,(len(a)-1)//2+1-i)
            if not count:continue
            z=a[i:i+count+order-1]
            v=np.maximum(abs(z[:count]),abs(z[1:count+1]))
            diff=np.diff(z)
            for r in range(2,order):
                diff=np.diff(diff);v+=abs(diff[:count])/(4*r)
            local=max(local,float(max(v)))
        return local
    gain=1+sum(2**r/(4*r) for r in range(2,order))
    e=allow*gain+max(abs(v))*np.finfo(float).eps*2**order
    return max(cells(v),cells(v[::-1]))+norm*step**order/(4*order)+e
def main():
    # Independent 192-bit Clenshaw direct response, including points at both edges.
    oracle=ct.CDLL('/tmp/contour-os-response.so').error_at
    oracle.argtypes=[F,ct.c_size_t,ci,ct.c_double,ci];oracle.restype=ct.c_double
    with (D/'tight-bands.csv').open('w',buffering=1) as f:
      wr=csv.writer(f,lineterminator='\n');wr.writerow('k n k_phase support_ms delay_ms pass_hz stop_hz grid_size norm grid_allowance mpfr_check_max pass_abs_bound stop_abs_bound stop_at_least_db'.split())
      for k in KS:
        h=np.fromfile(CACHE/f'k{k}.f64','<f8');n=len(h)
        file=CACHE/f'grid{k}.bin'
        if not file.exists():subprocess.run([CACHE/'ddgrid',str(k),CACHE/f'k{k}.f64',file],check=True)
        a=np.memmap(file,dtype='<f8',mode='r');M=2*(len(a)-1);assert M>=16*(n-1)
        norm=math.fsum(abs(h))/16;step=np.pi*(n-1)/M;ny=M//32;guard=11.5*M/(n-1)
        left=math.ceil(ny-guard);right=math.floor(ny+guard)
        check=max(abs(a[j]-oracle(h,n,16,j/M,int(j<=ny))) for j in [0,left//2,left-2,left,left+1,right-1,right,right+7,M//4,M//2-3,M//2])
        # Error-free two-sum and explicit FMA product residual. Per-butterfly
        # absolute error < 256*eps^2 times the input magnitude bound; include
        # reference twiddle generation, final scalar rounding and underflow.
        allow=256*np.finfo(float).eps**2*(math.log2(M)+1)*norm+1e-32
        assert check<allow,(k,check,allow)
        pb=bound(a[:left+1],norm,step,allow);sb=bound(a[right:],norm,step,allow)
        wr.writerow([k,n,k,1000*k/SR,500*k/SR,24000-552000/k,24000+552000/k,M,norm,allow,check,pb,sb,-20*np.log10(sb)])
if __name__=='__main__':main()
