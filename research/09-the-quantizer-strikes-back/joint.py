"""Orders and gain across searched architectures, plus measured fixed precision on the compact banks."""
from measure import *
def main():
    allr=[];envelope=[];fixed=[];mins=[]
    for r in read('screen.csv'):
        for b in (24,32):
            fs=int(r['fs'])
            allr.append((fs,b,r['kind'],int(r['n']),float(r['guard40000']),float(r['peak_gain']),float(r['suppression'])+flat(fs,b)))
    for r in read('weighted-fir.csv'):
        for b in (24,32):
            fs=int(r['fs'])
            allr.append((fs,b,'weighted FIR',int(r['order']),float(r['guard']),float(r['peak_gain']),float(r['suppression'])+flat(fs,b)))
    for r in read('fir-frontier.csv'):
        if r['guard']=='40000':allr.append((int(r['fs']),int(r['bits']),'cepstral FIR',int(r['order']),float(r['guard_peak']),float(r['peak_gain']),float(r['predicted'])))
    for r in read('budget-fir.csv'):
        for b in (24,32):allr.append((int(r['fs']),b,'gain-budget FIR',int(r['order']),float(r['guard_bound']),float(r['peak_bound']),float(r['pred'+str(b)])))
    for fs in rates:
        for b in (24,32):
            elig=[r for r in allr if r[:2]==(fs,b) and r[4]<=0]
            for t in targets:
                ok=[r for r in elig if r[6]<=t]
                for objective in ['minimum order','minimum peak gain']:
                    r=min(ok,key=lambda r:(r[3],r[5]) if objective=='minimum order' else (r[5],r[3])) if ok else None
                    envelope.append(dict(fs=fs,bits=b,target=t,criterion=objective,kind=r[2] if r else '',order=r[3] if r else '',peak_db=r[5] if r else '',predicted_dbfs=r[6] if r else ''))
    save('joint-frontier.csv',envelope)
    for p in finalists():
        fs=p['fs'];b=p['bits'];x=stimulus('multitone',131072,fs,b)
        for q in (12,16,20,24,28,32,36,40,48,54):
            v=Quant(p['sos'],b,2,q,seed=73);y,_=v.process(x);h,l=residual(x,y,b);f,P=psd(h,l,fs);z=bands(f,P)
            fixed.append(dict(fs=fs,bits=b,policy=p['policy'],q=q,audible=z['audible'],clips=v.stats()[0],faults=v.stats()[1]))
    for fs in rates:
        for b in (24,32):
            for t in targets:
                ok=[r for r in fixed if r['fs']==fs and r['bits']==b and r['clips']==0 and r['faults']==0 and r['audible']<=t]
                r=min(ok,key=lambda r:r['q']) if ok else None
                mins.append(dict(fs=fs,bits=b,target=t,min_tested_fraction_bits=r['q'] if r else '',policy=r['policy'] if r else '',measured=r['audible'] if r else ''))
    save('fixed-grid.csv',fixed);save('fixed-targets.csv',mins)
if __name__=='__main__':main()
