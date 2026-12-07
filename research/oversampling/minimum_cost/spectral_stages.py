"""Bound finite-window, coefficient-rounding and packing contributions across both bands."""
from families import *
from reference import bound
def main():
    records=[]
    for label,band,k,b,a in profiles():
        ds=design(k,b,a)
        for f in FACTORS:
            h,tail,hi,lo,_=subsets(ds,f);m=1<<(64*f*k-1).bit_length();norm=(np.sum(abs(h))+np.sum(abs(tail)))/f
            math_err=response(h,tail,f,m);raw=response(h,np.zeros_like(h),f,m);eff=response(hi,lo,f,m)
            # Differences are taken after subtraction of ideal gain in double-double.
            allowance=1024*np.finfo(float).eps**2*(np.log2(m)+1)*norm+1e-32
            for stage,er,norm_bound in [('finite',math_err,norm),('coefficient',raw-math_err,np.sum(abs(tail))/f),('packing',eff-raw,(np.sum(abs(hi-h))+np.sum(abs(lo)))/f),('effective',eff,(np.sum(abs(hi))+np.sum(abs(lo)))/f)]:
                left=math.ceil(band*m/(2*f));right=math.floor((2-band)*m/(2*f))
                v=[bound(section,norm_bound,np.pi*f*k/m,allowance) for section in (er[:left+1],er[right:])]
                records.append(dict(profile=label,factor=f,stage=stage,M=m,pass_bound=v[0],stop_bound=v[1],pass_db=db(v[0]),stop_db=db(v[1])))
    table('spectral-stages',records)
if __name__=='__main__':main()
