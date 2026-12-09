"""Band-integrated effective spectra, nominal rounding controls and state certificates."""
from four import *
from stability import certificate
from shelf_search import envelope
from mpmath import mp
from scipy.special import roots_legendre
def regions(fs):
    ny=fs/2;edge=fs/32
    bands={'full':(0,ny),'audio':(0,20000.),'source':(0,edge),'preserved':(0,edge*.9809)}
    edges=[20000,30000,40000,50000,60000,80000,160000,ny]
    bands.update({f'{a/1000:g}-{b/1000:g}k':(a,b) for a,b in zip(edges,edges[1:])})
    for a,b in [(1,1.25),(1.25,1.5),(1.5,2),(2,4),(4,8),(8,16)]:bands[f'source_x{a:g}-{b:g}']=(edge*a,edge*b)
    return bands
def weight(label,f,fs):
    if label in regions(fs):
        a,b=regions(fs)[label];return ((f>=a)&((f<b) if b<fs/2 else (f<=b))).astype(float)
    return abs(transfer(label,f,fs))**2
def labels(fs):
    return [*regions(fs),'interior-audio','interior-source','protected-audio','protected-source','lp40','lp55','lp120']
def quadrature(fs,n):
    e={0.,fs/2}
    for a,b in regions(fs).values():e.update((a,b))
    for center in [20000.,fs/32]:
        for delta in (-4000,-1500,-900,-600,-300,-100,0,100,600,1800,4000):e.add(center+delta)
    z,w=roots_legendre(n);edges=sorted(e)
    return np.concatenate([a+(b-a)*(z+1)/2 for a,b in zip(edges,edges[1:])]),np.concatenate([w*(b-a)/fs for a,b in zip(edges,edges[1:])])
def mpresponse(s,f,fs):
    z=mp.expj(-2*mp.pi*float(f)/fs);h=1;nom=1
    for b,c,a,d in s:
        ba,cd=map(mp.mpf,(float(b-a),float(c-d)))
        b,c,a,d=map(mp.mpf,map(float,(b,c,a,d)))
        den=1+z*(a+z*d);h*=(1+z*(a+ba+z*(d+cd)))/den
        nom*=(1+z*(b+c*z))/den
    return abs(h)**2,abs(nom)**2,abs(h-nom)
def main():
    summaries=[];pred=[];checks=[];poles=[];certs=[];states=[];stored={};mp.dps=65
    for r in banks():
        fs,b,name=r['output_hz'],r['bits'],r['profile'];key=dict(fs=fs,bits=b,profile=name)
        s=bank(name,fs,b);f,m=quadrature(fs,96);p=abs(response(s,f,fs))**2
        uniform=np.linspace(0,fs/2,65537);u=abs(response(s,uniform,fs))**2;stored[str(fs)]=uniform;stored[f'{fs}_{b}_{name}']=u
        for domain in labels(fs):
            g=weight(domain,f,fs)
            for j in (0,1,2):
                w=m*g*(2*np.pi*f)**(2*j);ratio=(w@p)/w.sum()
                pred.append(dict(**key,band=domain,moment=2*j,physical=2.**(-2*b)*(w@p),power_dbfs=db(2.**(-2*b)*(w@p)),J=ratio,penalty_db=db(ratio),rms_ratio=np.sqrt(ratio)))
        for j,row in enumerate(s):
            for kind,co in [('pole',row[2:]),('zero',row[:2])]:
                roots=np.roots([1,*co]) if co[1]!=0 else [-co[0]]
                poles.extend(dict(**key,section=j,kind=kind,real=z.real,imag=z.imag,radius=abs(z),hz=np.angle(z)*fs/(2*np.pi)) for z in roots)
        rad=max((r0['radius'] for r0 in poles if r0['kind']=='pole' and all(r0[k]==v for k,v in key.items())),default=0.)
        rec=dict(**key,peak_db=db(max(u)),peak_hz=uniform[np.argmax(u)],radius=rad,drawdown_db=float(envelope(u[None,:],uniform,fs,5000)[0]),**{v:next(z['power_dbfs'] for z in reversed(pred) if z['band']==v and z['moment']==0) for v in ('audio','source','preserved','protected-audio','protected-source','full')})
        if name=='Deep':
            historic=next(z for z in table(XI/'absolute-targets.csv') if (int(z['fs']),int(z['bits']),z['band'],int(z['target_dbfs']))==(fs,b,'source',-330))
            rec['source_minus_historical_db']=rec['source']-float(historic['achieved_dbfs'])
        summaries.append(rec)
        # Independent 65-digit arithmetic on a smaller, edge-split quadrature.
        kf,km=quadrature(fs,24);mpP=np.array([mpresponse(s,h,fs) for h in kf],float)
        for label in ('full','audio','source','protected-source'):
            for j in range(3):
                wm=km*weight(label,kf,fs)*(2*np.pi*kf)**(2*j);a=wm@mpP[:,0];nom=wm@mpP[:,1]
                val=next(z['physical'] for z in reversed(pred) if z['band']==label and z['moment']==2*j)
                checks.append(dict(**key,band=label,moment=2*j,independent_db=db(a)-20*b*np.log10(2),difference_db=db(a*2.**(-2*b)/val),nominal_to_effective_db=db(a/nom),max_complex_coefficient_effect=max(mpP[:,2])))
        if name in ('Gentle','Rontist'):
            old=next(z for z in table(XI/'stability.csv') if int(z['fs'])==fs and z['name']==OLD_NAMES[name])
            cc={k:v for k,v in old.items() if k not in ('name','bits','fs','order','radius')}; provenance='XI exact bank'
            detail=[{k:v for k,v in z.items() if k in ('section','state1_lsb','state2_lsb','input_lsb')} for z in table(XI/'sections.csv') if int(z['fs'])==fs and z['name']==OLD_NAMES[name]]
        elif name=='Deep':cc,detail=certificate(s,direct=True);provenance='new stored-bank bound'
        else:cc=dict(certified=True,positive_rail_reserve=2.5,negative_rail_reserve=1.5,feedback_bound=0.,max_state_bound=0.,innovation_upper=1.5);provenance='analytic';detail=[]
        assert str(cc['certified'])=='True',(key,cc)
        certs.append(dict(**key,source=provenance,positive_codes=int(np.ceil(float(cc['positive_rail_reserve']))),negative_codes=int(np.ceil(float(cc['negative_rail_reserve']))),**cc))
        states.extend(dict(**key,**row) for row in detail)
    save('spectral.csv',pred);save('spectral-summary.csv',summaries);save('independent-response.csv',checks);save('roots.csv',poles);save('implementation/rail-certificates.csv',certs);save('section-bounds.csv',states);np.savez_compressed(HERE/'ntf.npz',**stored)
if __name__=='__main__':main()
