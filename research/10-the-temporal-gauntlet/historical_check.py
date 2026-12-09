"""Replay all 141 identified baseline records against their signed Lab V displacements."""
from paths import *
from banks import table
import csv,numpy as np
def main():
    rows=[]
    for filename in ('transients.csv','exact-edge.csv'):
        for r in csv.DictReader((V/'validation/9808'/filename).open()):
            if r['factor']!='16' or (filename.startswith('exact') and r['recipe']!='candidate'):continue
            sh,b,o=(r['shape'],int(float(r['band_hz'])),int(r['shift256'])) if filename=='transients.csv' else ('exact-edge',0,int(r['offset256']))
            p=D/'cases'/f'{sh}-{b}-768000.npz'
            with np.load(p) as d:
                k=d['keys'];t=d['timing'][np.flatnonzero(np.all(k==[o,32,0,0,0],axis=1))[0]]
                for i,label in ((0,'peak'),(2,'rise0'),(3,'fall0'),(4,'slope')):
                    a=float(r.get(label+'_s') or 'nan');v=t[i,0]
                    rows.append(dict(shape=sh,band=b,off=o,metric=label,earlier_s=a,now_s=v,difference_s=v-a))
    assert len(rows)==141*4
    table('historical-replay.csv',rows)
if __name__=='__main__':main()
