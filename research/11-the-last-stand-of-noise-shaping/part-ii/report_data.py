"""Consolidate the released banks, measured distributions, predictions and warm costs."""
from four import *
from analysis import ALL,LABELS,materialize,rms
from collections import defaultdict
def select(rows,**kw):return [r for r in rows if all(r[k]==str(val) for k,val in kw.items())]
def main():
    summary=[];pr=table(HERE/'spectral-summary.csv');mom=table(HERE/'spectral.csv');t=table(HERE/'timing.csv');wave=table(HERE/'waveform.csv');bench=table(HERE/'native-cost.csv');rails=table(HERE/'implementation/rail-certificates.csv')
    for fs in RATES:
        for b in (24,32):
            raw=table(HERE/f'stream-results/{fs}-{b}/bands.csv')
            for name in ALL:
                k=dict(fs=fs,bits=b,profile=name);r=dict(**k)
                if name!='Standard':
                    src=select(pr,**k)[0];r.update({z:src[z] for z in ('audio','source','preserved','full','protected-audio','protected-source','peak_db','peak_hz','radius','drawdown_db')})
                    candidate=next(x for x in banks() if (x['output_hz'],x['bits'],x['profile'])==(fs,b,name));r.update(order=candidate['order'],sections=candidate['sections'],nominal_sha256=candidate['nominal_sha256'],packed_sha256=candidate['packed_sha256'])
                    for key in ('positive_codes','negative_codes','feedback_bound','max_state_bound'):r[key]=select(rails,**k)[0][key]
                    for j in (0,2,4):
                        r[f'J{j}_db']=select(mom,**k,band='full',moment=j)[0]['penalty_db']
                    for lab in ('full','audio','source','lp40','lp55','lp120'):
                        v=select(raw,profile=name,fixture='multitone',band=lab)
                        r[lab+'_measured_dbfs']=db(np.mean([float(a['M0']) for a in v]))
                    for key in ('cpu_pct','wall_ns_per_stereo_frame','mean_block_us','cost_over_flat'):r[key]=np.median([float(z[key]) for z in select(bench,**k,mode=4)])
                for coh in ('historical','all'):
                    for view in ('full','protected-source','protected-audio','lp40','lp55','lp120'):
                        z=select(wave,**k,view=view,cohort=coh)[0];r[f'{coh}_{view}_waveform_dbfs']=db(float(z['total_rms'])**2)
                        for feat in ('rise0','fall0','peak','slope'):
                            z=select(t,**k,view=view,cohort=coh,population='common',stage='total',feature=feat)[0]
                            r[f'{coh}_{view}_{feat}_s']=z['rms_s']
                summary.append(r)
    save('comparison.csv',summary)
def seeds():
    tasks=json.loads((HERE/'schedule.json').read_text());out=[]
    for fs in RATES:
        coord,W,T,_=materialize(fs,tasks)
        for b in (24,32):
            for i,v in enumerate(VIEWS):
                for seed in sorted({c[3] for c in coord}):
                    sel=[j for j,c in enumerate(coord) if c[3]==seed];waves=W[sel,b//8-3,i];time=T[sel,b//8-3,i];valid=(time[:,:,:,5]==0).all(axis=1)
                    for pi,name in enumerate(ALL):
                        for j,feat in enumerate(LABELS):
                            k=valid[:,j]
                            if not k.any():continue
                            x=time[k,pi,j,0];dx=x-time[k,0,j,0]
                            out.append(dict(fs=fs,bits=b,profile=name,view=v,seed=seed,feature=feat,matched=len(x),attempted=len(k),wave_rms=rms(waves[:,pi,1,0]),total_rms_s=rms(x),quant_rms_s=rms(dx),signed_mean_s=x.mean(),median_s=np.median(abs(x)),p95_s=np.quantile(abs(x),.95),worst_s=max(abs(x))))
        del W,T
    save('per-seed.csv',out)
if __name__=='__main__':
    if '--seeds' in sys.argv:seeds()
    else:main()
