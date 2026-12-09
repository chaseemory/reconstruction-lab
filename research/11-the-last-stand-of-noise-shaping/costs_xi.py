"""Order- and CPU-cost context and consolidated end-to-end operating points."""
from base import *
from frontier_xi import data
from recheck_xi import reconstruct
import statistics
def main():
    mr=rows('measured-response.csv');bt=rows('m1-cost.csv');bounds=rows('stability.csv')
    tt=rows('timing.csv');wave=rows('waveform.csv');native=rows('stationary.csv');result=[]
    get=lambda a,**kw:[r for r in a if all(str(r[k])==str(v) for k,v in kw.items())]
    for r in mr:
        fs,b,name=int(r['fs']),int(r['bits']),r['name']
        if name not in ['flat',*[v['name'] for v in all_banks()]]:continue
        sel=get(tt,fs=fs,bits=b,cohort='historical',name=name,population='common',stage='total')
        sr=get(bounds,fs=fs,name=name);t=get(bt,fs=fs,bits=b,name=name);h=get(native,fs=fs,bits=b,name=name,signal='multitone')
        row=dict(fs=fs,bits=b,name=name,order=r['order'],audio_dbfs=r['audio_dbfs'],source_dbfs=r['source_dbfs'],preserved_dbfs=r['preserved_dbfs'],
            measured_audio_dbfs=statistics.median(float(v['audio_dbfs']) for v in h),measured_source_dbfs=statistics.median(float(v['source_dbfs']) for v in h),**{k:r[k] for k in ('J0','J2','J4','J0_db','J2_db','J4_db','radius','peak_dense','draw5000')},
            cpu_pct=statistics.median(float(x['cpu_pct']) for x in t),cycles_per_frame=statistics.median(float(x['cycles_per_frame']) for x in t),positive_rail_lsb=sr[0]['positive_rail_reserve'] if sr else 2.5)
        for view in ('full','protected-audio','protected-source','lp40','lp55','lp120'):
            w=get(wave,fs=fs,bits=b,cohort='historical',name=name,stage='total',view=view)[0];row[view+'_wave_dbfs']=w['rms_dbfs']
            for feat in ('peak','rise0','slope'):
                ts=get(sel,view=view,feature=feat)[0];row[view+'_'+feat+'_s']=ts['rms_s'];row[view+'_'+feat+'_valid']=ts['valid']
        result.append(row)
    write('operating-points.csv',result)
    out=[]
    for fs in RATES:
        v,n,labels,idx=data(fs);pen=db(v[:,:3].max(1));draw=v[:,11]
        for pol in POLICIES:
            s={'audio':v[:,3],'source':v[:,4],'joint':np.minimum(v[:,3],v[:,4]+3),'smooth':v[:,6]}[pol]
            for shape,lim in [('strict',.001),('relaxed',1.),('free',np.inf)]:
                for cap in (.25,1,2,6,10):
                    mask=(pen<=cap+1e-6)&(draw<=lim)
                    for degree in (0,1,2,3,4,6,8,12,16,20,24,32):
                        allowed=np.flatnonzero(mask&(n<=degree))
                        if not len(allowed):continue
                        ix=allowed[np.argmax(s[allowed])];so=reconstruct(fs,labels[ix],int(idx[ix]))
                        # Median at exactly this SOS count; timing is measured only for listed banks.
                        estimates=[float(r['cpu_pct']) for r in result if r['fs']==fs and r['bits']==32 and ((r['name']=='flat' and len(so)==0) or any(z['fs']==fs and z['name']==r['name'] and len(z['sos'])==len(so) for z in BANKS))]
                        out.append(dict(fs=fs,policy=pol,envelope=shape,cap_db=cap,max_order=degree,selected_order=int(n[ix]),sections=len(so),achieved=s[ix],worst_db=pen[ix],
                            same_sections_m1_estimated_pct=statistics.median(estimates) if estimates else '',file=labels[ix],index=int(idx[ix])))
    write('order-cost.csv',out)
BANKS=all_banks()
if __name__=='__main__':main()
