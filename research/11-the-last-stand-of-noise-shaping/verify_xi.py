"""Stored-response integration, pole/innovation bounds and historic bank identities."""
from base import *
from stability import certificate
from mpmath import mp
from shared import order
from shelf_search import envelope
def imported(fs,b):
    for name,s,path,key in archived(fs,b):
        yield name,s,path,key
    for r in all_banks():
        if r['fs']==fs:
            yield r['name'],np.array(r['sos']),'XI/'+('one-section.json' if r['name'].startswith('one_') else 'challengers.json' if 'origin' in r else 'frozen-banks.json'),r['name']
def high_gain(s,f,fs):
    z=mp.exp(-2j*mp.pi*float(f)/fs);h=1
    for b,c,a,d in s:
        a0,d0=mp.mpf(float(a)),mp.mpf(float(d))
        h*= (1+z*(a0+float(b-a)+z*(d0+float(c-d))))/(1+z*(a0+z*d0))
    return float(abs(h)**2)
def main():
    manifest=[];metrics=[];validation=[];states=[];parts=[]
    for fs in RATES:
        for b in (24,32):
            for name,s,path,sel in imported(fs,b):
                manifest.append(dict(name=name,fs=fs,bits=b,source=path,selector=sel,sos_sha256=checksum(s) if len(s) else '',order=order(s),mode='native split FP64/TPDF' if name not in ('nearest','standard') else name))
                if name in ('nearest','standard'):continue
                f,m=grid(fs,256);W=objective(f,fs);A=masks(f,fs);P=abs(response(s,f,fs))**2
                r=rawstats(P,m,W,A);fq=np.linspace(0,fs/2,16385);pp=abs(response(s,fq,fs))**2
                ff=fq[np.argmax(pp)];primary=dict(fs=fs,bits=b,name=name,order=order(s),radius=max((max(abs(np.roots([1,*row[2:]]))) for row in s),default=0.))
                row=dict(**primary,**r,peak_dense=float(db(max(pp))),peak_frequency=float(ff),broadband_dbfs=float(db(m@P))-20*b*np.log10(2))
                for k,a in A.items():row[k+'_dbfs']=float(db((m*a)@P))-20*b*np.log10(2)
                for k in ('J0','J2','J4'):row[k+'_db']=float(db(r[k]))
                for t in ('lp40','lp55','lp120','protected-audio','protected-source'):
                    g=abs(transfer(t,f,fs))**2
                    for j in range(3):row[t+'_J'+str(2*j)]=float((m*W[j]*g)@P/((m*W[j])@g))
                for hz in (2500,5000,10000):row['draw'+str(hz)]=float(envelope(pp[None,:],fq,fs,hz)[0])
                metrics.append(row)
                if not path.startswith('XI') or b!=32:continue
                cert,detail=certificate(s,direct=True);assert cert['certified'];states.append(dict(**primary,**cert));parts.extend(dict(**primary,**a) for a in detail)
                mp.dps=65;f2,m2=grid(fs,48)
                power=np.array([high_gain(s,hz,fs) for hz in f2]);w2=objective(f2,fs)
                for metric,a2,a1 in [(k,masks(f2,fs)[k],A[k]) for k in A]+[(f'M{2*j}',w2[j],W[j]) for j in range(3)]:
                    validation.append(dict(**primary,metric=metric,mp65_db=float(db((m2*a2)@power)),dense_db=float(db((m*a1)@P)),difference_db=float(db((m2*a2)@power)-db((m*a1)@P))))
    write('manifest.csv',manifest);write('measured-response.csv',metrics);write('response-verification.csv',validation);write('stability.csv',states);write('sections.csv',parts)
if __name__=='__main__':main()
