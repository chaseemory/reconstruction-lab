"""Read individual matched case observations directly from the distributed lossless records."""
import argparse,csv,sys
from decimal import Decimal,localcontext
import numpy as np
from paths import D
from archive import read_case
def main():
    parser=argparse.ArgumentParser()
    for key in ('shape','design','view'):parser.add_argument('--'+key,required=True)
    for key in ('band','rate','bits','offset','seed'):parser.add_argument('--'+key,type=int,required=True)
    a=parser.parse_args();folder='protected' if a.view.startswith('protected') else 'cases'
    d=read_case(D/'records'/folder/f'{a.shape}-{a.band}-{a.rate}.zst')
    names=list(d['names']);views=list(d['views']);k=d['keys']
    def find(design,seed):
        i=np.flatnonzero(np.all(k==[a.offset,a.bits,names.index(design),seed,views.index(a.view)],axis=1))
        if len(i)!=1:raise SystemExit('No observation for these coordinates.')
        return i[0]
    i=find(a.design,a.seed);ref=find('standard',0)
    anchors={r['feature']:r for r in csv.DictReader((D/'anchors.csv').open()) if (r['shape'],r['band'],r['fs'],r['view'])==(a.shape,str(a.band),str(a.rate),a.view)}
    keys=['feature','status','roots','ideal_seconds','standard_seconds','delivered_seconds','interp_s','quant_s','total_s','total_Ts','total_bits','local_derivative_input_units','linear_s']
    out=csv.DictWriter(sys.stdout,keys);out.writeheader()
    with localcontext() as c:
        c.prec=70
        for j,label in enumerate(d['features']):
            t=d['timing'][i,j];baseline=d['timing'][ref,j,0];r=anchors[label]
            ideal=None
            if r['root_frame_decimal']:
                anchor=Decimal(r['root_frame_decimal'])+Decimal(a.offset)/256
                expected=float(t[3]);period=int(r['input_period_frames'])
                if np.isfinite(expected):anchor+=round((expected-float(anchor))/period)*period
                ideal=anchor/(Decimal(a.rate)/16)
            dt=Decimal.from_float(float(t[0]));di=Decimal.from_float(float(baseline))
            out.writerow(dict(feature=label,status=int(t[5]),roots=t[6],ideal_seconds=ideal,standard_seconds=ideal+di if ideal is not None else '',delivered_seconds=ideal+dt if ideal is not None else '',interp_s=di,quant_s=dt-di,total_s=dt,total_Ts=t[0]*a.rate/16,total_bits=-np.log2(abs(t[0])*a.rate/16) if t[0] else np.inf,local_derivative_input_units=t[2],linear_s=t[1]))
if __name__=='__main__':main()
