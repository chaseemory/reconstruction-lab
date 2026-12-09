"""Merge coefficient searches and invert moment budgets without interpolation between designs."""
from base import *
from shelf_search import TILTS,ORDERS
from rational_fit import ORD
METRICS=['J0','J2','J4','audio','source','preserved','smooth','protected_audio','protected_source','peak','draw2','draw5','draw10']
def data(fs):
    mats=[];labs=[];indices=[];orders=[]
    def add(v,order,source):
        mats.append(v);orders.extend(order);labs.extend([source]*len(v));indices.extend(range(len(v)))
    for prefix,nn in [('grid',ORDERS),('fit',ORD)]:
        for n in nn:
            p=f'checkpoints/{prefix}-{fs}-{n}.npz'
            with np.load(D/p) as z:a=z['values']
            degree=np.full(len(a),n)
            if prefix=='grid':degree+=np.array([t[0] for t in TILTS])[a[:,4].astype(int)]
            add(a[:,5:],degree,p)
    for i,r in enumerate(rows('elliptic-grid.csv')):
        if int(r['fs'])==fs:add(np.array([[float(r[k if not k.startswith('draw') else k+'000' if k!='draw2' else 'draw2500']) for k in METRICS]]),[int(r['n'])],'elliptic:'+str(i))
    from shelf_search import envelope
    f,m=grid(fs,160);A=masks(f,fs);W=objective(f,fs);fq=np.linspace(0,fs/2,8193)
    for path in sorted((D/'checkpoints').glob('pole-*.json')):
        for j,r in enumerate(json.loads(path.read_text())):
            if not r['accepted']:continue
            s=np.array(r['sos']);p=abs(response(s,f,fs))**2;u=abs(response(s,fq,fs))**2
            val=rawstats(p,m,W,A);val['peak']=db(max(u))
            for k,width in [('draw2',2500),('draw5',5000),('draw10',10000)]:val[k]=envelope(u[None,:],fq,fs,width)[0]
            add(np.array([[val[k] for k in METRICS]]),[r['n']],f'{path.name}:{j}')
    h=rows('measured-response.csv')
    for r in h:
        if int(r['fs'])!=fs or int(r['bits'])!=32:continue
        cols=[float(r[{'draw2':'draw2500','draw5':'draw5000','draw10':'draw10000','peak':'peak_dense'}.get(k,k)]) for k in METRICS]
        if r['name']=='flat':cols=[1,1,1]+[0]*10
        add(np.array([cols]),[int(r['order'])],'bank:'+r['name'])
    return np.vstack(mats),np.array(orders),np.array(labs,dtype=object),np.array(indices)
def main():
    fronts=[];inverse=[];gains=[];dom=[];sens=[]
    for fs in RATES:
        v,n,labels,idx=data(fs);js=v[:,:3];jd=db(js);peak=v[:,9];draw=v[:,11]
        metrics=dict(M0=jd[:,0],M2=jd[:,1],M4=jd[:,2],mean=db(js.mean(1)),minimax=jd.max(1))
        def meta(i):return dict(file=labels[i],index=int(idx[i]),order=int(n[i]),**dict(zip(METRICS,map(float,v[i]))))
        for pol in POLICIES:
            s={'audio':v[:,3],'source':v[:,4],'joint':np.minimum(v[:,3],v[:,4]+3),'smooth':v[:,6]}[pol]
            for shape in ('free','strict','relaxed','soft'):
                eligible=np.flatnonzero((draw<=(.001 if shape=='strict' else 1. if shape=='relaxed' else np.inf))&np.isfinite(s))
                ordered=eligible[np.argsort(-s[eligible],kind='stable')];ss=-s[ordered]
                for lab,j in metrics.items():
                    cost=j+(.5*draw if shape=='soft' else 0.)
                    costord=cost[ordered];mins=np.minimum.accumulate(costord);best=np.maximum.accumulate(np.where(costord<=mins,np.arange(len(mins)),-1))
                    last=None
                    for target in np.unique(np.r_[np.arange(0,41),np.arange(42,151,2)]):
                        cut=np.searchsorted(ss,-target+1e-8,side='right')
                        if not cut:continue
                        ii=ordered[best[cut-1]];price=float(j[ii]);achieved=float(s[ii])
                        fronts.append(dict(fs=fs,policy=pol,envelope=shape,objective=lab,target=int(target),achieved=achieved,cost_db=price,penalized_db=cost[ii],
                            delta_cost_per_achieved_db=(price-last[1])/(achieved-last[0]) if last and achieved!=last[0] else '',**meta(ii)))
                        last=achieved,price
                for b in (.25,.5,1,2,3,6,10):
                    mask=eligible[jd[eligible].max(1)<=b+1e-7]
                    if len(mask):
                        # The soft objective is a preference rather than an admissibility condition.
                        score=s[mask]-(.5*draw[mask] if shape=='soft' else 0)
                        ii=mask[np.argmax(score)]
                        inverse.append(dict(fs=fs,policy=pol,envelope=shape,budget_db=b,achieved=s[ii],**meta(ii)))
            for b in (.25,.5,1,2,3,6,9,12,18,24):
                for shape,sel in [('free',np.ones(len(n),bool)),('strict',draw<.001)]:
                    mask=np.flatnonzero((peak<=b+1e-8)&sel);ii=mask[np.argmax(s[mask])]
                    gains.append(dict(fs=fs,policy=pol,envelope=shape,peak_cap=b,achieved=s[ii],**meta(ii)))
        for lim in (0,.25,1,3,6,12,24):
            for width,col in [(2500,10),(5000,11),(10000,12)]:
                for target in (6,15,30,60,120):
                    mask=np.flatnonzero((v[:,col]<=lim+.001)&(v[:,4]>=target))
                    if len(mask):
                        ii=mask[np.argmin(jd[mask,2])];sens.append(dict(fs=fs,scope='smoothing',width=width,limit=lim,target=target,**meta(ii)))
        for strength in (0,.1,.25,.5,1.,2.):
            for target in (6,15,30,60,120):
                mask=np.flatnonzero(v[:,4]>=target)
                ii=mask[np.argmin(jd[mask,2]+strength*draw[mask])]
                sens.append(dict(fs=fs,scope='regularization',width=5000,limit=strength,target=target,**meta(ii)))
        for r in rows('measured-response.csv'):
            if int(r['fs'])!=fs:continue
            same=lambda k:float(r[k]);base=(v[:,3]>=same('audio')-1e-6)&(v[:,4]>=same('source')-1e-6)&np.all(jd<=[same('J0_db')+.0001,same('J2_db')+.0001,same('J4_db')+.0001],axis=1)&(labels!='bank:'+r['name'])
            strict=(v[:,3]>same('audio')+.02)|(v[:,4]>same('source')+.02)|np.any(jd<[same(k)-.005 for k in ('J0_db','J2_db','J4_db')],axis=1)
            for eng in (False,True):
                m=base&(peak<=same('peak_dense')+.001)&(n<=int(r['order'])) if eng else base
                m=m&(strict|((n<int(r['order'])) if eng else False))
                valid=np.flatnonzero(m);out=dict(fs=fs,bits=r['bits'],name=r['name'],engineering=eng,count=len(valid))
                if len(valid):out.update(meta(valid[np.argmin(jd[valid].max(1))]))
                dom.append(out)
    write('frontier.csv',fronts);write('suppression-at-budget.csv',inverse);write('peak-frontier.csv',gains);write('envelope-sensitivity.csv',sens);write('dominance.csv',dom)
if __name__=='__main__':main()
