"""Join historical and new signed records by full experimental key. No root imputation."""
from gauntlet import *
from observe import TIME,WAVE,LABELS
import gzip
from scipy.stats import spearmanr
def materialize(fs,stage_tasks):
    coords=[(sh,band,o,se) for (sh,band),offs in jobs().items() for o in sorted(offs) for se in seedlist(sh,band,o)]
    index={v:i for i,v in enumerate(coords)}
    shape=(len(coords),2,len(VIEWS),len(ALL))
    wave=np.empty(shape+(2,len(WAVE)));time=np.empty(shape+(len(LABELS),len(TIME)));used=np.zeros(shape,'?')
    for (sh,band),offs in jobs().items():
        stem=f'{sh}-{band}-{fs}';paths=list(sources(stem))
        paths+= [('II',path_for(t)) for t in stage_tasks if (t['fs'],t['shape'],t['band'])==(fs,sh,band)]
        for lab,p in paths:
            if not p.exists() and p.suffix=='.npz':p=p.with_suffix('.zst')
            z=get(p,['keys','names','views','wave','timing','faults_clips']);keys=z['keys']
            assert not z['faults_clips'].any()
            for i,name in enumerate(z['names']):
                if not relevant(lab,name):continue
                pi=ALL.index(REVERSE[str(name)]);ii=np.flatnonzero(keys[:,2]==i);sel=keys[ii]
                if pi==0:
                    dest=[(index[sh,band,int(o),se],j) for j,(o,b,_,_,v) in enumerate(sel) for se in seedlist(sh,band,int(o))]
                    dest,rep=np.array(dest).T;ii=ii[rep];sel=keys[ii]
                else:dest=np.array([index[sh,band,int(o),int(se)] for o,b,_,se,v in sel])
                ix=(dest,sel[:,1]//8-3,np.array([VIEWS.index(view) for view in z['views']])[sel[:,4]],pi)
                assert not used[ix].any(),(lab,p)
                used[ix]=True;wave[ix]=z['wave'][ii];time[ix]=z['timing'][ii]
    assert used.all(),np.sum(~used)
    q=wave[:,:,:,:,0,0]**2;ip=wave[:,:,:,:1,1,0]**2
    closure=wave[:,:,:,:,1,0]**2-ip-q-wave[:,:,:,:,1,-1]
    assert np.all(abs(closure)<5e-13*(ip+q)+1e-78)
    return coords,wave,time,dict(fs=fs,matched_view_slots=int(used.sum()),max_energy_closure=float(np.max(abs(closure))),max_relative_closure=float(np.max(abs(closure)/np.maximum(ip+q,1e-100))))
def rms(a):return np.sqrt(np.mean(a*a))
def ratio(a,b):return float(a/b) if b else None
def dominance(q,i):
    # Independent amplitudes within a factor of two are comparable (±6.02 dB).
    return dict(quant_dominant=np.mean(q>2*i),interp_dominant=np.mean(i>2*q),comparable=np.mean((q<=2*i)&(i<=2*q)))
def main():
    timing=[];waveforms=[];topology=[];predict=[];percase=[];quality=[];tails=[];audit=[]
    floors={(int(r['bits']),int(r['derivative'])):float(r['reference_scale']) for r in table(X/'resolution.csv')}
    extra=table(HERE/'deep-projection-check.csv')
    for r in extra:
        k=(int(r['bits']),int(r['order']));floors[k]=max(floors[k],4*float(r['jet_difference']))
    pred={(int(r['fs']),int(r['bits']),r['profile'],r['band'],int(r['moment'])):float(r['physical']) for r in table(HERE/'spectral.csv')}
    tasks=json.loads((HERE/'schedule.json').read_text())
    from fixtures import stimulus
    occupied={}
    for sh,band in jobs():
        s=stimulus(sh,band);occupied[sh,band]=max(s.bins)/(16*s.L)
    for fs in RATES:
        coord,W,T,check=materialize(fs,tasks);audit.append(check)
        first=np.array([s in (11,97,541) for sh,b,o,s in coord])
        hist=np.array([is_history(sh,b,o) for sh,b,o,s in coord]);hold=np.array([sh.startswith('hold') for sh,b,o,s in coord])
        inside=np.array([occupied[sh,band]<=.9809/32+1e-15 for sh,band,o,se in coord])
        cohorts={'all':first,'historical':hist&first,'held-out':hold&first,'expanded':~(hist|hold)&first,'in-passband':inside&first,'edge-stress':~inside&first}
        for ib,bits in enumerate((24,32)):
            for iv,view in enumerate(VIEWS):
                for cohort,on in cohorts.items():
                    w=W[on,ib,iv];t=T[on,ib,iv];allok=(t[:,:,:,5]==0).all(axis=1)
                    wi=w[:,0,1,0];ts=t[:,0,:,0]
                    commonkey=dict(fs=fs,bits=bits,view=view,cohort=cohort)
                    for pi,name in enumerate(ALL):
                        key=dict(**commonkey,profile=name);v=w[:,pi];q=v[:,0,0];d=v[:,1,0]
                        row=dict(**key,observations=len(q),interp_rms=rms(wi),quant_rms=rms(q),total_rms=rms(d),quant_over_interp=ratio(rms(q),rms(wi)),total_over_interp=ratio(rms(d),rms(wi)),cross=np.mean(v[:,1,-1]),**dominance(q,wi))
                        for j in range(3):
                            for k,label in ((0,'quant'),(1,'total')):row[f'{label}_M{2*j}']=v[:,k,7+j].mean()
                            row[f'interp_M{2*j}']=w[:,0,1,7+j].mean()
                            for stage in ('interp','quant','total'):
                                norm=row[f'{stage}_M{2*j}']/pred[fs,bits,'TPDF',view,2*j]
                                row[f'{stage}_J{2*j}']=norm;row[f'{stage}_rms_ratio_{2*j}']=np.sqrt(norm)
                        for k,lab in [(0,'quant'),(1,'total')]:
                            for j,l in [(2,'peak'),(10,'pre_peak'),(11,'post_peak'),(12,'pre_energy'),(13,'post_energy')]:
                                row[f'{lab}_{l}']=v[:,k,j].max() if 'peak' in l else v[:,k,j].mean()
                        waveforms.append(row)
                        for j,feat in enumerate(LABELS):
                            a=t[:,pi,j];inter=ts[:,j];quant=a[:,0]-inter;local=a[:,1]-t[:,0,j,1]
                            topology.append(dict(**key,feature=feat,requested=len(a),**{n:int(np.sum(a[:,5]==i)) for i,n in enumerate(('matched','missing','multiple','no_reference','unresolved','wrong_orientation'))},excess_local_roots=int(np.nansum(np.maximum(a[:,6]-1,0)))))
                            for pop,ok in [('common',allok[:,j]),('individual',a[:,5]==0)]:
                                if not ok.any():continue
                                for stage,data in [('total',a[:,0]),('quant',quant)]:
                                    valid=ok&np.isfinite(data)
                                    if not valid.any():continue
                                    x=data[valid];ab=abs(x);sd=rms(x);count=len(x);maxid=np.flatnonzero(on)[np.flatnonzero(valid)[np.argmax(ab)]]
                                    timing.append(dict(**key,feature=feat,population=pop,stage=stage,n=count,rms_s=sd,rms_input_periods=sd*fs/16,signed_mean_s=np.mean(x),median_s=np.median(ab),p95_s=np.quantile(ab,.95),p99_s=np.quantile(ab,.99) if count>=100 else None,p999_s=np.quantile(ab,.999) if count>=1000 else None,worst_s=max(ab),worst_case=str(coord[maxid])))
                            ok=allok[:,j]&np.isfinite(quant)
                            if not ok.any():continue
                            intr=inter[ok];dq=quant[ok];dt=a[ok,0];den=a[ok,2];order=(1,1,0,0,2,1)[j]
                            conditioned=dq*den*fs/16
                            predsd=None if pi==0 else np.sqrt(pred[fs,bits,name,view,2*order])*16/fs*(16/fs)**order*rms(1/den)
                            resolution=np.abs(conditioned)<floors[bits,order]
                            predict.append(dict(**key,feature=feat,n=len(dq),quant_s=rms(dq),interp_s=rms(intr),total_s=rms(dt),quant_over_interp=ratio(rms(dq),rms(intr)),total_over_interp=ratio(rms(dt),rms(intr)),interaction_s2=2*np.mean(dq*intr),conditioning_normalized_rms=rms(conditioned),stationary_prediction_s=predsd,local_first_order_error_s=rms(dq-local[ok]),local_error_over_quant=ratio(rms(dq-local[ok]),rms(dq)),below_resolution_fraction=np.mean(resolution) if view.startswith(('protected','interior')) and pi else None,**dominance(abs(dq),abs(intr))))
                        if name=='Rontist':
                            for j in (0,2,3,4):
                                ok=allok[:,j];our=abs(t[:,pi,j,0][ok]);flat=abs(t[:,1,j,0][ok])
                                if len(our):quality.append(dict(**key,feature=LABELS[j],n=len(our),Rontist_smaller=np.mean(our<flat),rms_ratio=ratio(rms(our),rms(flat)),median_ratio=ratio(np.median(our),np.median(flat))))
                # Per-stimulus cohort; complete base seeds and individually inspectable signed raw result keys.
                for sh,band in jobs():
                    on=first&np.array([(c[0],c[1])==(sh,band) for c in coord]);t=T[on,ib,iv];w=W[on,ib,iv];ok=(t[:,:,:,5]==0).all(axis=1)
                    for i,name in enumerate(ALL):
                        for j in (0,2,3,4):
                            k=ok[:,j]
                            if not k.any():continue
                            y=t[k,i,j,0];ref=t[k,0,j,0];den=t[k,i,j,2];dq=y-ref
                            percase.append(dict(fs=fs,bits=bits,view=view,profile=name,shape=sh,band=band,feature=LABELS[j],valid=k.sum(),requested=len(k),total_s=rms(y),interp_s=rms(ref),quant_s=rms(dq),occupied_hz=occupied[sh,band]*fs,local_prediction_s=rms(t[k,i,j,1]-t[k,0,j,1]),stationary_prediction_s=(np.sqrt(pred[fs,bits,name,view,2*(1,1,0,0,2,1)[j]])*(16/fs)**(1+(1,1,0,0,2,1)[j])*rms(1/den) if i else None),median_s=np.median(abs(y)),p95_s=np.quantile(abs(y),.95),conditioning_inverse_rms=rms(1/den),local_error_s=rms(dq-(t[k,i,j,1]-t[k,0,j,1])),wave_rms=rms(w[:,i,1,0])))
        del W,T
    for name,rs in [('timing',timing),('waveform',waveforms),('correspondence',topology),('attribution',predict),('per-stimulus',percase),('rontist-vs-flat',quality),('closure',audit)]:save(name+'.csv',rs)
if __name__=='__main__':main()
