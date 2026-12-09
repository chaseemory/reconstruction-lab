"""Reuse the chapter's signed FMA replay; add band power for each error injection."""
from stability import *
from measure import psd,bands
import rounding
import inspect
def main():
    source=inspect.getsource(rounding.replay)
    find='a=arr[:,j];rows.append'
    assert source.count(find)==1
    source=source.replace(find,"a=arr[:,j];pair=np.stack([a,a],axis=1);f,v=psd(pair,np.zeros_like(pair),fs,n=4096);rows.append")
    source=source.replace('peak_dbfs=db(max(abs(a))**2)','peak_dbfs=db(max(abs(a))**2), audible_dbfs=bands(f,v)["audible"]')
    scope={**vars(rounding),'psd':psd,'bands':bands}
    exec(source,scope)
    rows=[]
    for name,fs,b,s in policies(True):
        if fs!=768000 or name not in ('lowgain','deep','bounded18n32'):continue
        rows.extend(dict(policy=name,**r) for r in scope['replay'](dict(fs=fs,bits=b,sos=s.tolist())))
        save('injection.csv',rows)
if __name__=='__main__':main()
