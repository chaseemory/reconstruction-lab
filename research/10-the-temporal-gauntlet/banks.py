"""Resolve exact archived coefficients and predict spectrum-weighted derivative powers."""
from paths import *
import csv, json, hashlib
import numpy as np
from scipy.special import roots_legendre, erfc
from shared import order
def read(path):return json.loads(path.read_text())
def digest(a):return hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
def candidates(fs,b):
    empty=np.empty((0,4))
    for name in ('standard','nearest','flat'):yield name,empty,'control',name
    for r in read(IX/'finalists.json'):
        if (r['fs'],r['bits'])==(fs,b):
            yield ('compact' if r['policy']=='target' else 'deep'),np.array(r['sos']), 'IX/finalists.json',r['policy']
    filename=f'lowgain-{fs}-{b}.txt'
    yield 'lowgain',np.loadtxt(D/'banks'/filename).reshape(-1,4),'X/banks/'+filename,'IX Part III physical fixture'
    for r in read(III/'free-sos.json'):
        if r['fs']==fs and (r['ceiling']==0 or (r['ceiling']==-12 and r['policy']=='free18n48')):
            yield r['policy']+('guard12' if r['ceiling'] else ''),np.array(r['sos']),'IX/part-iii/free-sos.json',str((r['policy'],r['ceiling']))
    for r in read(IV/'finalists.json'):
        if r['fs']==fs:yield r['design'],np.array(r['sos']),'IX/part-iv/finalists.json',r['design']
    search=list(csv.DictReader((IV/'search.csv').open()))
    idx=next(int(r['id']) for r in search if (int(r['fs']),int(r['target']),r['start'],r['objective'])==(fs,-360,'edge20000','retune'))
    r=read(IV/'search-banks.json')[idx]
    assert (r['fs'],r['target'],r['objective'],r['start'])==(fs,-360,'retune','edge20000')
    yield 'retune360',np.array(r['sos']),'IX/part-iv/search-banks.json',f'row {idx} in search.csv'
def response(s,f,fs):
    z=np.exp(-2j*np.pi*f/fs);h=np.ones_like(z)
    for b,c,a,d in s:
        h*= (1+z*(a+(b-a)+z*(d+(c-d))))/(1+z*(a+z*d))
    return h
def table(name,rows):
    with (D/name).open('w') as out:
        w=csv.DictWriter(out,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def main():
    records=[];pred=[];fn=V/'banks/9808/L16.packed'
    for fs in (705600,768000):
        for bits in (24,32):
            for label,s,path,key in candidates(fs,bits):
                records.append(dict(fs=fs,bits=bits,name=label,source=path,selector=key,order=order(s),sha256=digest(s) if len(s) else '',standard_packed_sha256=hashlib.sha256(fn.read_bytes()).hexdigest(),mode='split-FP64 monic SOS, mode 4' if len(s) else label))
                if label in ('standard','nearest'):continue
                x,w=roots_legendre(384)
                for view,edge in [('audio',20000),('source',fs/32),('full',fs/2),('lp40',fs/2),('lp55',fs/2),('lp120',fs/2),('interior-audio',fs/2),('interior-source',fs/2),('protected-audio',fs/2),('protected-source',fs/2)]:
                    # Subdivide to resolve the narrow historical spectral structure.
                    edges=np.unique(np.minimum([0,20000,30000,40000,80000,160000,edge],edge))
                    f=np.concatenate([(y-z)*x/2+(y+z)/2 for z,y in zip(edges,edges[1:])])
                    weights=np.concatenate([(y-z)*w/fs for z,y in zip(edges,edges[1:])])
                    g=abs(response(s,f,fs))**2
                    peak=10*np.log10(max(g.max(),abs(response(s,np.array([edge]),fs)[0])**2))
                    if view.startswith('lp'):
                        fc,n={'lp40':(40000,2),'lp55':(55000,3),'lp120':(120000,4)}[view];g/=1+(f/fc)**(2*n)
                    if view.startswith('interior'):
                        center = 20000 if view.endswith('audio') else fs/32
                        g *= (.5*erfc((f-center)/(450*np.sqrt(2))))**2
                    if view.startswith('protected'):
                        center=(20000 if view.endswith('audio') else fs/32)
                        g *= np.where(f<center,.5*erfc((f-center+600)/(60*np.sqrt(2))),0.)**2
                    m=[np.sum(weights*g*(2*np.pi*f)**(2*j))*2.**(-2*bits) for j in range(3)]
                    pred.append(dict(fs=fs,bits=bits,name=label,view=view,dbfs=10*np.log10(m[0]),peak_db=peak,**{f'M{2*j}':v for j,v in enumerate(m)},**{f'normalized_M{2*j}':v/(fs/16)**(2*j) for j,v in enumerate(m)}))
                    if label=='retune360' and view=='full':
                        rr=list(csv.DictReader((IV/'search.csv').open()))[int(key.split()[1])]
                        assert abs(10*np.log10(m[0])-float(rr['total'])-(32-bits)*20*np.log10(2))<.001 and abs(peak-float(rr['peak']))<.001
    assert len(records)==68
    table('manifest.csv',records);table('predictions.csv',pred)
if __name__=='__main__': main()
