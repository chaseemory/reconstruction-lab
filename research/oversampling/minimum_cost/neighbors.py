"""Test the two preceding legal lengths for every certified frontier cell."""
from verify import *
from search import screen
def refine():
    rows=read('frontier');assert len(rows)==len(BANDS)*len(TARGETS)
    surveyed=read('screen');seen={(int(r['k']),float(r['beta']),float(r['shape'])) for r in surveyed}
    cache={(int(r['k']),float(r['beta']),float(r['shape']),int(r['target'])):r for r in surveyed}
    notes=[];cert=read('certifications')
    with (D/'screen.csv').open('a',buffering=1) as stream:
        writer=csv.DictWriter(stream,surveyed[0].keys(),lineterminator='\n')
        for cell in rows:
            if cell['verified']=='0':continue
            t=int(cell['target']);band=float(cell['band'])
            k=int(cell['k']);b=float(cell['beta']);a=float(cell['shape'])
            while True:
                accepted=[]
                for new in (k-4,k-2):
                    for beta in (b-.25,b-.125,b,b+.125,b+.25):
                        key=(new,beta,a)
                        if key not in seen:
                            rr=screen(*key);writer.writerows(rr)
                            for r in rr:cache[(*key,r['target'])]=r
                            seen.add(key)
                        r=cache[(*key,t)]
                        guard=float(r['guard']);spacing=16*new/int(r['grid'])
                        verdict='grid violation';pb=sb=None
                        if guard<=new*(1-band)/2+spacing+1e-12:
                            for pad in (32,64,128):
                                v=audit(new,beta,a,band,t,pad)
                                pb=max(z['pass_bound'] for z in v);sb=max(z['stop_bound'] for z in v)
                                if max(pb,sb)<=10**(-t/20):
                                    verdict='certified';accepted.append((new,beta,pb,sb));cert.extend(v);break
                                if max(max(z['grid_witness'],abs(z['pass_edge']),abs(z['stop_edge'])) for z in v)>10**(-t/20):
                                    verdict='grid or MPFR violation';break
                                verdict='not enclosed'
                        notes.append(dict(band=band,target=t,incumbent=k,k=new,beta=beta,shape=a,verdict=verdict,pass_bound=pb,stop_bound=sb))
                if not accepted:break
                k,b,pb,sb=min(accepted,key=lambda z:(z[0],max(z[2:])))
                cell.update(k=k,beta=b,N16=16*k+1,pass_db=db(pb),stop_db=db(sb))
            table('neighbors',notes)
    table('frontier',rows);table('certifications',cert)
if __name__=='__main__':refine()
