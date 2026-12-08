from experiment import *
import gzip,json
def oracle(s,k,h,l,y,ix,force_raw=False):
    ix=np.ascontiguousarray(ix,np.int32);out=np.empty((len(ix),4))
    src=np.ascontiguousarray(h[::16]);sl=np.ascontiguousarray(l[::16])
    if s.L==96 and not force_raw:
        attribute(k,s.L,folding(k,s.L),src,sl,h,l,y,len(ix),ix,out)
    else:
        raw=bind('rawattr',[ci,ci,F,F,F,F,F,F,F,ci,I,F])
        raw(k,s.L,*bank(k)[:2],src,sl,h,l,y,len(ix),ix,out)
    return out
@lru_cache(None)
def packed_delta(k):
    h=bank(k)[0];delta=np.zeros_like(h);middle=8*k
    weights=np.fromfile(CACHE/f'k{k}.bank','<f8').reshape(-1,16)
    for p in range(1,16):
        q=min(p,16-p)
        if q==8:continue
        a=weights[:,q-1];b=weights[:,q+7]*(1 if p>8 else -1)
        total=a+b;z=total-a;low=(a-(total-z))+(b-z)
        delta[p:middle:16]=(total-h[p:middle:16])+low
    delta[middle+1:]=delta[:middle][::-1]
    return delta
@lru_cache(None)
def packfold(k):
    d=packed_delta(k);f=np.empty((16,96,4));folded(k,96,np.zeros_like(d),d,f);return f
def packing_error(s,k,h,l,ix):
    x=np.ascontiguousarray(h[::16]);z=np.zeros_like(x);tmp=np.empty((len(ix),4))
    if s.L==96:
        attribute(k,96,packfold(k),x,z,h,l,h,len(ix),ix,tmp)
    else:
        fn=bind('rawattr',[ci,ci,F,F,F,F,F,F,F,ci,I,F]);d=packed_delta(k)
        fn(k,s.L,np.zeros_like(d),d,x,z,h,l,h,len(ix),ix,tmp)
    return -tmp[:,1]
def mechanisms():
    keys=['shape','band_hz','k','shift_256','kernel','count','component','max_abs','rms','peak_timing_s','crossing_timing_s','derivative_max_grid_per_s','closure_max']
    tab=Table('attribution.csv',keys)
    rawtable=gzip.open(D/'attribution-points.csv.gz','wt')
    wr=csv.writer(rawtable,lineterminator='\n');wr.writerow(['shape','band','k','shift','kernel','output_index','finite','coefficient','input','packing','arithmetic','total'])
    for B,shape in [(5000,'pulse'),(20000,'asymmetric'),(23500,'edge-rich'),(23500,'pair'),(23990,'edge-burst'),(23999,'edge-burst')]:
      s=Signal(shape,B);features=s.features()
      for off in ([44,128] if B<=23500 else [44]):
       h,l=s.grid(16*s.L,off)
       for k in (KS if B<=23500 else [4096,65536,98304]):
        ix=np.arange(len(h),dtype=np.int32) if s.L==96 else np.arange(len(h)//2-32,len(h)//2+48,dtype=np.int32)
        y=render(k,h[::16],'wings');a=oracle(s,k,h,l,y,ix);pack=packing_error(s,k,h,l,ix)
        for kernel in ['wings','neon']:
            yn=y if kernel=='wings' else render(k,h[::16],kernel)
            aa=a.copy();aa[:,3]+=(yn[ix]-y[ix])
            applied=pack if kernel=='neon' else np.zeros_like(pack)
            aa=np.column_stack((aa[:,:3],applied,aa[:,3]-applied))
            total=(yn[ix]-h[ix])-l[ix];closure=np.max(abs(total-aa.sum(axis=1)))
            assert closure<max(2e-29,5e-15*np.max(abs(total))),closure
            for row,z,idx in zip(aa,total,ix):wr.writerow([shape,B,k,off,kernel,idx,*row,z])
            for name,v in zip(['finite','coefficient','input','packing','arithmetic','total'],[*aa.T,total]):
                info={}
                if s.L==96:
                    r=Residual(v,s.L);metrics=temporal(s,features,off,r)
                    info=dict(peak_timing_s=metrics.get('peak_s'),crossing_timing_s=metrics.get('rise0_s'),
                              derivative_max_grid_per_s=np.max(abs(np.fft.irfft(np.fft.rfft(v)*1j*r.w)))*SR)
                tab.row(dict(shape=shape,band_hz=B,k=k,shift_256=off,kernel=kernel,count=len(v),component=name,
                      max_abs=np.max(abs(v)),rms=np.sqrt(np.mean(v*v)),closure_max=closure,**info))
    rawtable.close()
def freq():
    tab=Table('occupied-response.csv',['k','frequency_hz','canonical_signed_residual'])
    bounds=Table('spectral-bounds.csv',['shape','band_hz','k','waveform_bound','derivative_bound_per_s','second_derivative_bound_per_s2'])
    G={}
    for k in KS:
        er=np.empty(769);lines(k,96,folding(k,96),er);G[k]=er
        for j,e in enumerate(er):tab.row(dict(k=k,frequency_hz=500*j,canonical_signed_residual=e))
        for b in BANDS:
            for shape in SHAPES:
                s=Signal(shape,b);a=np.zeros(3)
                for j,c in zip(s.bins,s.c):
                    bins=abs((int(j)+96*np.arange(16)+768)%1536-768)
                    # The minus-one correction in lines applies to baseband bins only.
                    gains=er[bins];omega=2*np.pi*500*bins
                    for m in range(3):a[m]+=abs(c)*np.sum(abs(gains)*omega**m)
                bounds.row(dict(shape=shape,band_hz=b,k=k,waveform_bound=a[0],derivative_bound_per_s=a[1],second_derivative_bound_per_s2=a[2]))
    # Choose phases to align the 65k-to-million canonical difference at a single
    # non-copy output. Synthesis and the subsequent oracle remain independent.
    s=Signal('edge-rich',23500);bins=s.bins;df=G[65536]-G[4096]
    image=np.arange(16)
    gains=df[abs((bins[:,None]+96*image+768)%1536-768)]
    A=np.array([(gains*np.exp(2j*np.pi*(bins[:,None]/96+image)*p/16)).sum(axis=1) for p in range(16)])
    p=int(np.argmax(abs(A).sum(axis=1)));a=A[p]
    s.mp_c=[mp.mpf('.8')/len(a)*mp.expj(-mp.mpf(float(np.angle(g)))) for g in a]
    s.c=np.array(list(map(complex,s.mp_c)));s.parts=np.array([limbs(mp.re(z))+limbs(mp.im(z)) for z in s.mp_c])
    h,l=s.grid(1536,0);res={}
    for k in [4096,65536]:
        y=render(k,h[::16],'wings');v=oracle(s,k,h,l,y,[p])[0];res[k]=dict(error=(y[p]-h[p])-l[p],finite=v[0],coefficient=v[1],input=v[2],arithmetic=v[3])
    (D/'aligned-adversary.json').write_text(json.dumps(dict(phase=p,canonical_difference_predicted=float(.8*np.mean(abs(a))),results=res),indent=2)+'\n')
def nonperiodic():
    fn=bind('isolated',[ct.c_double,ct.c_double,ci,ci,ci,F,F])
    tab=Table('isolated.csv',['shape','upper_hz','envelope_hz','carrier_hz','k','shift_256','guard_fraction','kernel','peak_abs','rms','first_tail_sample','last_tail_sample'])
    for k in KS:
      guard=552000/k
      choices=[(B,0,'sinc-squared','') for B in BANDS]+[(min(1500,(24000-g*guard)/2),24000-g*guard,'modulated-sinc-squared',g) for g in (1.1,1,.5,.125,.02)]
      for W,B,name,g in choices:
        carrier=B-W if B else 0.
        for off in (0,44,128):
          L=65;start=-(k//2+L//2)*256-off
          x=np.empty(k+L);xl=np.empty_like(x);fn(W,carrier,start,256,len(x),x,xl)
          h=np.empty(16*L);l=np.empty_like(h);fn(W,carrier,-(L//2)*256-off,16,len(h),h,l)
          assert np.array_equal(x[k//2:k//2+L],h[::16])
          for kernel in ['wings','neon']:
            y=run_history(k,x,L,kernel);e=(y-h)-l
            tab.row(dict(shape=name,upper_hz=W+carrier,envelope_hz=W,carrier_hz=carrier,k=k,shift_256=off,guard_fraction=g,kernel=kernel,peak_abs=max(abs(e)),rms=np.sqrt(np.mean(e*e)),first_tail_sample=x[0],last_tail_sample=x[-1]))
if __name__=='__main__':{'attribute':mechanisms,'frequency':freq,'isolated':nonperiodic}[sys.argv[1]]()
