"""Compare matched preserved-band edges and single-stage cutoff conventions."""
import csv,json,math
import mpmath as mp
import numpy as np
from temporal import grid
from validate import ev
from sweep import ROOT,DB
def main():
    mp.mp.dps=75;l=4;fs=192000;ny=24000;half=fs*11.5/16384
    rows=[];profiles=[]
    for mode,n,fc,high in [('centered',16385,ny,ny+half),('strict',32769,ny-half/2,ny),('strict-equal-length-control',16385,ny-half/2,ny)]:
        if mode=='centered':
            h=np.fromfile(ROOT/'coefficients/L4-N16385-B35.f64','<f8')
        else:
            m=n//2;v=mp.mpf(fc)/fs
            def tap(j):
                y=mp.mpf(j)/m
                return l*2*v*(1 if not j else mp.sinpi(2*v*j)/(2*mp.pi*v*j))*mp.besseli(0,35*mp.sqrt(1-y*y))/mp.besseli(0,35)
            right=np.array([float(tap(j)) for j in range(m+1)])
            h=np.r_[right[:0:-1],right]
            if mode=='strict':h.astype('<f8').tofile(ROOT/'coefficients/strict-L4-N32769-B35.f64')
        size=1<<19; er=np.empty(size//2+1);assert grid(h,n,size,l,er)
        f=np.arange(size//(2*l)+1)*fs/size;k=np.arange(len(f))
        parts=np.stack([er[abs((k+j*size//l+size//2)%size-size//2)] for j in range(l)])
        # The last image bin folds onto Nyquist at the endpoint. Restore its actual gain.
        parts[-1,-1]=ev(h,n,l,.125,0)
        residual=np.sqrt(np.sum(parts*parts,axis=0))
        residual[-1]=math.hypot(ev(h,n,l,.125,1),*[ev(h,n,l,abs((.125+j/4+.5)%1-.5),0)for j in range(1,4)])
        pb=f<=ny-half
        sb=np.arange(len(er))*fs/size>=high
        stop=er.copy();stop[size//8]=ev(h,n,l,.125,0)
        rows.append(dict(mode=mode,n=n,cutoff_hz=fc,pass_hz=ny-half,stop_hz=high,
             peak_pass_db=DB*max(abs(parts[0,pb])),stop_db=20*np.log10(max(abs(stop[sb]))),
             pb_image_db=20*np.log10(np.max(abs(parts[1:,pb]))),
             full_image_db=20*np.log10(np.max(abs(parts[1:]))),full_residual_peak=max(residual),
             uniform_input_rms_residual=math.sqrt(np.trapezoid(residual**2,f)/ny),
             desired_nyquist=ev(h,n,l,.125,0),delay_ms=500*(n-1)/fs,
             nonzero=int(np.count_nonzero(h)),generation_dps=75 if mode!='centered' else 80))
        for i in np.unique(np.r_[np.flatnonzero(f>ny-half*1.2)[::2],len(f)-1]):
            profiles.append([mode,f[i],1+parts[0,i],max(abs(parts[1:,i])),residual[i]])
    (ROOT/'strict_comparison.json').write_text(json.dumps(rows,indent=2)+'\n')
    with (ROOT/'transition_profiles.csv').open('w') as out:
        w=csv.writer(out);w.writerow(['mode','input_hz','desired_gain','peak_image','combined_relative_rms']);w.writerows(profiles)
if __name__=='__main__':main()
