"""Read actual signed timing and waveform records from either archive layout."""
from gauntlet import *
from observe import LABELS,TIME,WAVE
from residuals import exact_sample,read
def observation(sh,band,fs,bits,off,seed,view,profile):
    stem=f'{sh}-{band}-{fs}';paths=list(sources(stem));group=next(g for g,v in GROUPS.items() if view in v)
    paths.extend(('II',p) for p in (HERE/'records'/group).glob('*/*/'+stem+'.zst'))
    if not any(lab=='II' for lab,p in paths):paths.extend(('II',p) for p in (HERE/'records'/group).glob('*/*/'+stem+'.npz'))
    matches=[]
    for lab,p in paths:
        if not relevant(lab,CODE[profile]):continue
        z=get(p,['keys','names','views','timing','wave'])
        if view not in z['views'] or CODE[profile] not in z['names']:continue
        k=(off,bits,list(z['names']).index(CODE[profile]),0 if profile=='Standard' else seed,list(z['views']).index(view))
        ix=np.flatnonzero(np.all(z['keys']==k,axis=1))
        if len(ix):matches.append((p,z['timing'][ix[0]],z['wave'][ix[0]]))
    if len(matches)!=1:raise ValueError(f'{len(matches)} records for {profile} {stem} {off} {seed} {view}')
    return matches[0]
def main():
    p=argparse.ArgumentParser()
    for k,default in [('shape','background'),('band',5000),('rate',768000),('bits',32),('offset',44),('seed',11),('view','protected-source'),('profile','Deep'),('sample',7)]:p.add_argument('--'+k,type=type(default),default=default)
    a=p.parse_args();args=(a.shape,a.band,a.rate,a.bits,a.offset,a.seed,a.view);root,tr,w=observation(*args,a.profile);_,st,sw=observation(*args,'Standard')
    floor={int(r['derivative']):float(r['reference_scale']) for r in table(X/'resolution.csv') if int(r['bits'])==a.bits}
    for r in table(HERE/'deep-projection-check.csv'):
        if int(r['bits'])==a.bits:
            j=int(r['order']);floor[j]=max(floor[j],4*float(r['jet_difference']))
    feats={}
    for j,n in enumerate(LABELS):
        delta=tr[j,0]-st[j,0];value=delta*tr[j,2]*a.rate/16
        valid=bool(np.isfinite(delta))
        feats[n]=dict(zip(TIME,tr[j].tolist()),standard_shift_s=st[j,0],increment_s=delta,below_empirical_scale=(bool(abs(value)<floor[(1,1,0,0,2,1)[j]]) if valid and a.view.startswith(('interior','protected')) and a.profile!='Standard' else None))
    out=dict(file=str(root.relative_to(root.parents[3])) if root.is_relative_to(HERE) else root.name,features=feats,standard_wave=dict(zip(WAVE,sw[1].tolist())),quant_wave=dict(zip(WAVE,w[0].tolist())),total_wave=dict(zip(WAVE,w[1].tolist())))
    if a.profile!='Standard':
        guard=24576 if a.view.startswith('protected') or protected_case(a.shape,a.band,a.offset) else 3072
        with read(a.shape,a.band,a.offset) as z:
            triple=exact_sample(z,a.rate,a.bits,a.seed,a.profile,guard,a.sample)
            assert triple[0]+triple[1]==triple[2]
            out['full_band_signed_residual_at_sample']=[str(v) for v in triple]
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
