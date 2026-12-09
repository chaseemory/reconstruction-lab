"""Identical native fixtures for production choices, with separate meters for stationary audio and ultrasound."""
from highmeter import *
from free_qual import selected
from study import flat
def main():
    init_large();rows=[];down=[]
    for name,fs,b,s in list(candidates())+list(selected()):
        if not len(s) or name not in ('compact','lowgain','deep','bounded18n32','bounded18n48','free18n32','free18n48','shelf18','shelf36'):continue
        for mode in ['split','DD'] if name=='shelf36' else ['split']:
            x=stimulus('multitone',32768+262144,fs,b)
            if mode=='split':
                q=Quant(s,b,4,seed=11);y=q.process(x)[0];clips,faults=q.stats()[:2]
            else:y,clips=extended(s,x,b,11,0);faults=0
            x=x[32768:];y=y[32768:];h,l=residual(x,y,b);f,p=psd(h,l,fs)
            ms=bands(f,p);ms['audio_short_fft']=ms.pop('audible')
            value,dc,num=meter(131072,fs,0,np.column_stack([h[:,0],l[:,0]]).tobytes())
            m=metrics(s,fs,16384);key=dict(policy=name,fs=fs,bits=b,arithmetic=mode)
            rows.append(dict(**key,frames=len(x),left_stationary_dbfs=value,left_record_mean=dc,
                predicted_dbfs=flat(fs,b)+m['audio_gain'],peak_gain=m['peak'],guard_gain=m['g40000'],
                zeros_poles_order=int(sum(1+int(r[1]!=0 or r[3]!=0) for r in s)),sections=len(s),
                peak_instantaneous_lsb=abs(h).max()*2.**(b-1),clips=clips,faults=faults,**ms))
            save('matched.csv',rows)
            if not name.startswith('free'):continue
            for tag,e in [('shaped',h+l),('unshaped',sum(residual(x,Quant([],b,seed=11).process(x)[0],b)))]:
                for k,z in [('signal_noise',(.002*x+.0003*x*x)*e),('noise_noise',(.001+.0003*x)*e**2+.0001*e**3)]:
                    ff,pp=psd(z,np.zeros_like(z),fs);down.append(dict(**key,input=tag,term=k,**bands(ff,pp)))
            save('downstream-free.csv',down)
if __name__=='__main__':main()
