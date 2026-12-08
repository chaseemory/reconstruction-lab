from filters import *
from concurrent.futures import ProcessPoolExecutor
import gzip
from math import isfinite
def fourier_features(s,feat,off,y,values):
    # For failed local certificates, search an explicit neighbourhood, split
    # from a neighbouring peak. Multiple compatible roots remain ambiguous.
    zz=fft.rfft(y)/len(y);zz[1:-1]*=2
    w=2*np.pi*np.arange(len(zz))/s.L
    t0={k:float(v[0])+off/256 for k,v in feat.items()}
    statuses={};delta={}
    for key,(anchor,m,fraction) in feat.items():
        a=t0[key];historical=values.get(key+'_s',np.nan)
        if np.isfinite(historical):
            delta[key]=historical*48000;statuses[key]='certified';continue
        if fraction and not np.isfinite(delta.get('peak',np.nan)):
            statuses[key]='no-parent';delta[key]=np.nan;continue
        peak=t0['peak']+delta.get('peak',0)
        level=fraction*np.real(np.dot(zz,np.exp(1j*w*peak))) if fraction else 0
        sign=-1 if key in ('peak','peak2','slope') or key.startswith('fall') else 1
        radius=.45*48000/s.band
        if key.startswith('peak') and 'peak2' in feat:radius=min(radius,abs(t0['peak2']-t0['peak'])*.47)
        wm=zz*(1j*w)**m
        fun=lambda t:float(np.real(np.dot(wm,np.exp(1j*w*t)))-level)
        grid=np.linspace(a-radius,a+radius,max(33,int(80*radius)+1))
        # All integer grid samples of the local interval from a cached dense
        # periodic Fourier derivative, plus direct evaluations at its endpoints.
        if m not in overs:
            z=fft.rfft(y)*(1j*w)**m;z[-1]*=.5
            overs[m]=fft.irfft(z,n=len(y)*4)*4
        g=np.arange(np.ceil(grid[0]*64),np.floor(grid[-1]*64)+1,dtype=int)
        tt=np.r_[grid[0],g/64,grid[-1]];vv=np.r_[fun(tt[0]),overs[m][g%len(overs[m])]-level,fun(tt[-1])]
        hit=np.where((sign*vv[:-1]<0)&(sign*vv[1:]>=0))[0]
        if len(hit)!=1:statuses[key]='multiple' if len(hit)>1 else 'missing';delta[key]=np.nan;continue
        i=hit[0]
        if fun(tt[i])*fun(tt[i+1])>0:
            statuses[key]='unconfirmed';delta[key]=np.nan;continue
        t=optimize.brentq(fun,tt[i],tt[i+1],xtol=1e-13);delta[key]=t-a;statuses[key]='tracked'
        values[key+'_s']=delta[key]/48000
        if key=='peak':values['peak_amplitude_error']=float(np.dot(zz,np.exp(1j*w*t)).real-s.val(float(anchor)))
    for name,hi,lo in [('fwhm','fall50','rise50'),('rise_time','rise90','rise10'),('decay_time','fall10','fall90'),('pair_separation','peak2','peak')]:
        values[name+'_s']=(delta.get(hi,np.nan)-delta.get(lo,np.nan))/48000
    return statuses
def job(arg):
    sh,bw,offsets=arg;s=ref.sig(sh,bw);feat=s.features()
    rows=[]
    for off in offsets:
        h=ref.grid(s,off,16);hi=np.ldexp(np.asarray(h,float),-ref.S)
        for name,m in banks().items():
            y=render(m,hi[::16].copy())
            e=ref.residual(lattice(y),ref.S,h)
            sp,r=spectral(s,e);v=ref.lab.temporal(s,feat,off,r)
            global overs
            overs={}
            status=fourier_features(s,feat,off,y,v)
            v.update({key+'_status':q for key,q in status.items()})
            rows.append(dict(name=name,shape=sh,band=s.band,off=off,**{key:sp[key] for key in ['wave_rms','wave_peak','relative_rms','d1_relative','d2_relative','d3_relative','base_rms','image_rms']},**v))
            if (sh,bw) in ref.OLD and off in ref.OFF:
                path=W/f'codes-{sh}-{bw}-{off}-{name}.npy';np.save(path,y)
            if sh=='asymmetric' and bw==20000 and off==44:
                np.savez(W/f'trace-{name}.npz',input=hi[::16],ideal=hi,y=y,e=e)
    return rows
def main():
    jobs={(sh,b):list(ref.OFF) for sh in ref.lab.SHAPES for b in (5000,10000,14000,15000,18000,20000,22000,23500)}
    jobs.update({t:list(ref.OFF) for t in ref.OLD})
    for k in ('pulse','asymmetric','pair','edge-rich'):jobs[k,20000]=sorted(set(ref.OFF)|set(range(0,256,4)))
    for sh,b in [('hold1',20000),('hold2',23500),('hold3',1000),('hold4',19500),('edge-burst',23900),('edge-burst',23950)]:jobs[sh,b]=list(ref.OFF)
    allrows=[]
    with ProcessPoolExecutor(max_workers=3) as pool:
        for r in pool.map(job,[(s,b,off) for (s,b),off in jobs.items()]):allrows.extend(r)
    keys=list(dict.fromkeys(k for r in allrows for k in r))
    with gzip.open(D/'transients.csv.gz','wt') as f:
        wr=csv.DictWriter(f,keys,lineterminator='\n');wr.writeheader();wr.writerows(allrows)
if __name__=='__main__':main()
