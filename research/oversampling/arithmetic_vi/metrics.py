from common_vi import *
def rms(x):return np.sqrt(np.mean(x*x))
def spectral(s,e):
    res=lab.Residual(e,s.L);z=res.z;w=res.w
    power=abs(z)**2*.5;power[0]*=2
    wanted=abs(s.c)**2*.5;wanted[s.bins==0]*=2
    out=dict(wave_rms=rms(e),wave_peak=np.max(abs(e)),relative_rms=rms(e)/np.sqrt(sum(wanted)))
    base=w<=np.pi
    for m in range(4):
        weighted=power*w**(2*m);ref=np.sqrt(np.sum(wanted*s.omega**(2*m)))
        energy=np.sum(weighted)
        out[f'd{m}_rms']=np.sqrt(energy)*48000**m
        out[f'd{m}_relative']=np.sqrt(energy)/ref
        # At output grid positions the odd derivative of the real Nyquist cosine vanishes.
        out[f'd{m}_grid_peak']=max(abs(np.fft.irfft(np.fft.rfft(e)*(1j*w*48000)**m,n=len(e))))
        out[f'd{m}_image_fraction']=np.sum(weighted[~base])/energy if energy else 0.
    out['base_rms']=np.sqrt(sum(power[base]));out['image_rms']=np.sqrt(sum(power[~base]))
    spur=int(np.argmax(power));out.update(spur_hz=w[spur]*48000/(2*np.pi),spur_fraction=power[spur]/max(sum(power),1e-300))
    f=len(e)//s.L
    den=np.dot(e,e)
    out['lag1']=np.dot(e,np.roll(e,1))/den if den else 0.
    cells=e.reshape(-1,f)
    for p in range(f):
        a=cells[:,p];b=cells[:,p+1] if p+1<f else np.roll(cells[:,0],-1)
        denom=np.linalg.norm(a)*np.linalg.norm(b)
        out[f'phase{p}_corr']=np.dot(a,b)/denom if denom else np.nan
    return out,res

def feature_data(s,feat,off,res,times):
    out=[]
    for key in ('peak','rise0','fall0','slope'):
        if key not in feat:continue
        t,m,_=feat[key];t=float(t);z=res.anchored(t+off/256)*(1j*res.w)**m
        deriv=s.val(t,m+1)
        signal_rms=np.sqrt(sum(.5*abs(s.c)**2*s.omega**(2*(m+1))))
        pred=-z.real.sum()/deriv/48000
        high=float(np.dot(abs(s.c),s.omega**(m+2)))
        radius=min(.18*48000/s.band,abs(deriv)/(2*max(high,1e-300)))
        lower=abs(deriv)-radius*high
        gate=lower>res.norm[m+1] and res.norm[m]<radius*lower
        out.append(dict(nonlinear_bound_s=res.norm[m]/lower/48000 if gate else np.nan,gate=bool(gate),radius_frames=radius,feature=key,order=m,local_derivative=deriv,condition=signal_rms/abs(deriv),residual_at_feature=z.real.sum(),base_shift_s=-z[res.w<=np.pi].real.sum()/deriv/48000,image_shift_s=-z[res.w>np.pi].real.sum()/deriv/48000,linear_s=pred,root_s=times[key+'_s'],bound_linear_s=res.norm[m]/abs(deriv)/48000))
    return out
