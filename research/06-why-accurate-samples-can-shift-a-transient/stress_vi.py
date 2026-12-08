from trials import *
from metrics import spectral
def main():
    rows=[];isolated=[];phase=[]
    selected=['outside','wing1','tail1','tail4','tail12','full','rounded-dot','ideal-output']
    # Recover the exact previously used adversarial phase recipe from archived signed response lines.
    rr=list(csv.DictReader((R/'02-what-a-million-taps-bought/occupied-response.csv').open()))
    def response(k):return np.array([float(r['canonical_signed_residual']) for r in rr if int(r['k'])==k])
    s=lab.Signal('edge-rich',23500);bins=s.bins;delta=response(65536)-response(4096)
    image=np.arange(16);gain=delta[abs((bins[:,None]+96*image+768)%1536-768)]
    a=np.array([(gain*np.exp(2j*np.pi*(bins[:,None]/96+image)*p/16)).sum(axis=1) for p in range(16)])
    pos=int(np.argmax(abs(a).sum(axis=1)));assert pos==8
    s.mp_c=[mp.mpf('.8')/len(bins)*mp.expj(-mp.mpf(float(np.angle(v)))) for v in a[pos]]
    s.c=np.array(list(map(complex,s.mp_c)));s.parts=np.array([lab.limbs(mp.re(v))+lab.limbs(mp.im(v)) for v in s.mp_c])
    def check(sig,kind,off):
        h,l=sig.grid(16*sig.L,off);x=h[::16].copy()
        for f in (2,4,8,16):
            ph,pl=evaluate('Standard',f,x,None,'packed')
            for m in selected:
                y=ph if m=='rounded-dot' else h[::16//f] if m=='ideal-output' else render(x,'Standard',f,m)
                e=(y-h[::16//f])-l[::16//f];runtime=(y-ph)-pl
                v,res=spectral(sig,e);rt,_=spectral(sig,runtime)
                rows.append(dict(kind=kind,f=f,hz=sig.band,amplitude=sum(abs(sig.c)),off=off,method=m,rms=v['wave_rms'],d1=v['d1_relative'],d2=v['d2_relative'],runtime=rt['wave_rms'],runtime_image_fraction=rt['d0_image_fraction'],runtime_lag1=rt['lag1'],target_phase_error=e[min(pos,f-1)]))
                if m in ('outside','tail4','full') and f==16 and off==44:
                    for j,z in enumerate(np.fft.rfft(runtime)/len(runtime)):
                        energy=abs(z)**2*(1 if j in (0,len(runtime)//2) else 2)
                        phase.append(dict(kind=kind,hz=sig.band,amp=sum(abs(sig.c)),method=m,line_hz=j*48000/sig.L,line_power=energy))
    for off in OFF:check(s,'aligned',off)
    for hz in (500,5000,20000,23500):
        for amp in (.8,.1,2**-18,.00008):
            s=lab.Signal('pulse',hz);s.bins=np.array([hz//500],np.int32)
            v=mp.mpf(amp)*mp.expj(mp.mpf('.319'));s.c=np.array([complex(v)]);s.parts=np.array([lab.limbs(mp.re(v))+lab.limbs(mp.im(v))]);s.omega=2*np.pi*s.bins/s.L
            for off in (0,44,128):check(s,'tone',off)
    fn=lab.bind('isolated',[ct.c_double,ct.c_double,lab.ci,lab.ci,lab.ci,lab.F,lab.F])
    for profile,(k,b,cut) in PROFILES.items():
        for w,carrier in [(5000,0),(20000,0),(1500,24000*cut-1500)]:
            for off in (0,44,128):
                n=65;x=np.empty(k+n);xl=np.empty_like(x);h=np.empty(n*16);l=np.empty_like(h)
                fn(w,carrier,-(k//2+n//2)*256-off,256,len(x),x,xl)
                fn(w,carrier,-(n//2)*256-off,16,len(h),h,l)
                for m in selected[:-2]:
                    st=np.stack([x,-x],axis=1);y=np.empty((16*n,2))
                    native()(METHODS.index(m),16,k,st,bank(profile,16)[4],y,n)
                    err=(y[:,0]-h)-l;isolated.append(dict(profile=profile,off=off,band=w+carrier,carrier=carrier,method=m,peak=max(abs(err)),rms=np.sqrt(np.mean(err**2))))
    save('tone-and-adversary.csv',rows);save('isolated.csv',isolated);save('arithmetic-lines.csv',phase)
if __name__=='__main__':main()
