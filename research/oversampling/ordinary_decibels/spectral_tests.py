from filters import *
import common as mincost
from dataclasses import replace
def transfer(m,n):
    """Common evaluation-grid rFFT of normalized, aligned response minus ideal base."""
    size=n*16;freq=fft.rfftfreq(size,1/16)
    if m.name=='Standard':
        _,_,hi,lo,_=ref.vi.bank('Standard',16)
        return mincost.response(hi,lo,16,size).astype(complex)
    z=np.zeros(size//2+1,complex);n0=n*m.f
    # Fold long impulses on short periodic validation records.
    causal=np.bincount(np.arange(len(m.h))%n0,weights=m.h,minlength=n0)
    if np.array_equal(m.h,m.h[::-1]) and float(m.delay).is_integer():
        native=fft.rfft(np.roll(causal,-int(m.delay))).real/m.f
    else:
        native=fft.rfft(causal)*np.exp(2j*np.pi*freq[:n0//2+1]*m.delay/m.f)/m.f
    z[:len(native)]=native
    if m.f<16:z[len(native)-1]*=.5
    z[:n//2+1]-=1
    return z
def echo(m,n=16384):
    full=16*n;idx=np.arange(full//2+1);fold=abs((idx+n//2)%n-n//2)
    e=transfer(m,n);width=round(.00027*48000*16)|1
    pulse=np.zeros(full);pulse[:width]=signal.windows.chebwin(width,140)
    shape=fft.rfft(np.roll(pulse,-(width//2))).real[:n//2+1]
    rows=[];trace={}
    for kind,s0 in [('cheb140',shape),('flat',np.ones_like(shape))]:
        for label,cut in [('common',14000/48000),('18k',.375),('20k',20/48),('own',m.pb),('full',.5)]:
            s=s0.copy();s[1+int(n*cut):]=0;s[-1]=0
            ideal=np.zeros(len(idx));ideal[:len(s)]=s;scale=max(abs(fft.irfft(ideal)))
            er=s[fold]*e/scale
            for reg,r in [('total',er),('desired',np.where(idx<=n//2,er,0)),('images',np.where(idx>n//2,er,0))]:
                y=fft.fftshift(fft.irfft(r));t=np.arange(full)-full//2
                pre=y[t < -width//2+1];post=y[t>width//2]
                en=y*y/(48000*16);radius=np.cumsum(np.bincount(abs(t),weights=en))
                rows.append(dict(name=m.name,stim=kind,band=label,region=reg,pre_db=db(max(abs(pre))),post_db=db(max(abs(post))),peak_db=db(max(abs(y))),pre_energy=np.dot(pre,pre)/(48000*16),post_energy=np.dot(post,post)/(48000*16),energy=sum(en),radius95_us=np.searchsorted(radius,.95*radius[-1])*1e6/(48000*16)))
                if kind=='cheb140' and reg=='total' and label in ('common','full'):trace[label]=y[abs(t)<=768]
    return rows,trace
def main():
    rows=[];overall=[];points=[];ech=[];covers=[];traces={};phase_dc=[]
    n=65536;ii=np.arange(n*8+1);freq=ii/n
    for name,m in banks().items():
        e=transfer(m,n);base=e[:n//2+1];H=1+base
        phase=np.unwrap(np.angle(H));gd=-np.gradient(phase,2*np.pi/n)+m.delay/m.f
        # At each source frequency enumerate all positive and negative native images.
        ix=np.arange(n//2+1);images=np.stack([abs(e[abs((ix+j*n+m.f*n//2)%(m.f*n)-m.f*n//2)]) for j in range(1,m.f)])
        images[:,-1]=np.nan # negative original-Nyquist bin is degenerate
        amp=base.real if name=='Standard' else abs(H)-1
        for fs in (44100,48000):
            for key,edge in [('10k',1e4/fs),('15k',1.5e4/fs),('18k',1.8e4/fs),('20k',2e4/fs),('own',m.pb),('common',14000/48000),('full',.5)]:
                sl=slice(0,int(edge*n)+1);r=amp[sl]
                gain=np.log1p(r)*20/np.log(10)
                rows.append(dict(name=name,fs=fs,band=key,edge_hz=edge*fs,pass_amp_error_db=db(max(abs(r))),min_gain_db=min(gain),max_gain_db=max(gain),ripple_pp_db=np.ptp(gain),complex_db=db(max(abs(base[sl]))),image_max_db=db(np.nanmax(images[:,sl])),image_rss_max_db=db(np.nanmax(np.linalg.norm(images[:,sl],axis=0))),phase_max_rad=max(abs(phase[sl])),gd_min_frames=min(gd[sl]),gd_max_frames=max(gd[sl])))
            for tol in (1e-4,.001,.01,.1,1,3):
                fail=np.flatnonzero(abs(np.log1p(amp)*20/np.log(10))>tol)
                covers.append(dict(name=name,fs=fs,gain_tolerance_db=tol,edge_hz=(fail[0]-1 if len(fail) else n//2)*fs/n))
        hs=e.copy();hs[:n//2+1]+=1
        native=m.h[m.h!=0];dc=np.array([sum(m.h[j::m.f]) for j in range(m.f)])
        if name=='Standard':
            # l1/dc computed from packed representation with accurately summed limbs
            from math import fsum
            hi,lo=ref.vi.bank('Standard',16)[2:4]
            dcerr=[fsum([*hi[j::16],*lo[j::16],-1.]) for j in range(16)]
        else:dcerr=dc-1
        phase_dc.extend(dict(name=name,phase=j,native_factor=m.f,gain_minus_one=v) for j,v in enumerate(dcerr))
        stop=hs[int(np.ceil(n*m.sb)):int(n*m.f/2)]
        overall.append(dict(name=name,source=m.source,factor=m.f,length=len(m.h),active=len(native),bulk_frames=m.delay/m.f,pb=m.pb,sb=m.sb,stop_db=db(max(abs(stop))),nyquist_db=db(H[-1]),gain=(1+np.mean(dcerr)),phase_dc_error=max(abs(np.array(dcerr))),stored_bytes=m.h.nbytes,passband_gd_pp_frames=np.ptp(gd[:int(n*m.pb)+1])))
        for j in range(0,n//2,32):
            points.append(dict(name=name,fin=freq[j],gain_db=np.log1p(amp[j])*20/np.log(10),amp_error_db=db(amp[j]),complex_db=db(base[j]),phase_rad=phase[j],gd_frames=gd[j],image_db=db(max(images[:,j])),image_energy=np.dot(images[:,j],images[:,j])))
        ee,t=echo(m);ech+=ee
        for key,arr in t.items():traces[name+key]=arr
    save('phase-dc.csv',phase_dc)
    save('frequency.csv',rows);save('filters.csv',overall);save('frequency-curves.csv',points);save('bandwidth.csv',covers);save('echo.csv',ech)
    np.savez_compressed(D/'echo-traces.npz',**traces)
if __name__=='__main__':main()
