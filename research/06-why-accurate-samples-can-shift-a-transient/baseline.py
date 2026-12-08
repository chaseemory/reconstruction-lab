from common_vi import *
import hashlib
from verify import audit
from importlib.util import spec_from_file_location,module_from_spec
def main():
    ds=R/'05-bandwidth-on-one-pi4-core';s=spec_from_file_location('previous_broadband',R/'04-shortest-fp64-limited-filter/temporal.py')
    mod=module_from_spec(s);s.loader.exec_module(mod);mod.profiles=lambda:[('9808',.9809,1236,36.90625,0.)]
    mod.table=lambda name,rows:save('baseline-'+name+'.csv',rows)
    if len(sys.argv)>1:mod.run()
    checks=audit(1236,36.90625,0.,.9809,330,32)
    if max(max(r['pass_db'],r['stop_db']) for r in checks)>-330:
        checks=audit(1236,36.90625,0.,.9809,330,64)
    save('baseline-bounds.csv',checks)
    source=ds/'validation/9808';records=[]
    def read(p):return list(csv.DictReader(p.open()))
    rows=[r for r in read(source/'transients.csv') if r['factor']=='16']+[dict(r,shape='exact-edge',band_hz='23541.6',shift256=r['offset256']) for r in read(source/'exact-edge.csv') if r['factor']=='16' and r['recipe']=='candidate']
    for key in ('peak_s','rise0_s','fall0_s','slope_s','pair_separation_s','fwhm_s','rise_time_s','decay_time_s'):
        r=max((r for r in rows if math.isfinite(float(r.get(key) or 'nan'))),key=lambda r:abs(float(r[key])))
        sh=r['shape'];hz=float(r['band_hz']);off=int(r['shift256'])
        sig=stimulus(.9809) if sh=='exact-edge' else lab.Signal(sh,int(hz))
        h,l=sig.grid(sig.L*16,off);y=tr.render(h[::16].copy(),1236,36.90625,0.,16)
        z=lab.temporal(sig,sig.features(),off,lab.Residual((y-h)-l,sig.L))[key]
        assert abs(z-float(r[key]))<max(1e-29,abs(z)*1e-8)
        records.append(dict(metric=key,shape=sh,hz=hz,shift256=off,replayed_s=z,archived_s=r[key],normalized_db=db(abs(z)*48000),bits=-math.log2(abs(z)*48000)))
    save('baseline-features.csv',records)
if __name__=='__main__':main()
