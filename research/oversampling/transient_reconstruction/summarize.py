"""Paired descriptive summaries; candidates get identical shifts and stimuli."""
import csv,gzip,json,math
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
def read(name):
    path = D / (name + '.csv')
    compressed = path.with_suffix('.csv.gz')
    source = gzip.open(compressed, 'rt', newline='') if compressed.exists() else path.open(newline='')
    with source:
        return list(csv.DictReader(source))
def select(r,**kw):return [x for x in r if all(x[f]==str(v) for f,v in kw.items())]
def values(rows,q):return np.array([float(r[q]) for r in rows if r[q] and np.isfinite(float(r[q]))])
def vals(rows,q):return abs(values(rows,q))
def main():
    rows=read('common');summary={}
    metrics=['max_abs','rms','relative_rms','integrated_energy','local_max','pre_energy','post_energy','base_rms','image_rms','derivative_grid_max_per_s','peak_amplitude_error','peak_s','rise0_s','rise50_s','fwhm_s','rise_time_s','decay_time_s','pair_separation_s','slope_s','max_rising_slope_error_per_s']
    with (D/'matched-summary.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['kernel','metric','matched_count','65k_median_abs','million_median_abs','65k_p95_abs','million_p95_abs','65k_max_abs','million_max_abs','million_lower','equal'])
        for kernel in ['wings','neon']:
            a=select(rows,k=4096,kernel=kernel);b=select(rows,k=65536,kernel=kernel)
            assert [(x['shape'],x['band_hz'],x['shift_256'])for x in a]==[(x['shape'],x['band_hz'],x['shift_256'])for x in b]
            for q in metrics:
                pairs=[(abs(float(x[q])),abs(float(y[q])))for x,y in zip(a,b) if x[q] and y[q] and np.isfinite(float(x[q])) and np.isfinite(float(y[q]))]
                u,v=np.array(pairs).T;w.writerow([kernel,q,len(u),np.median(u),np.median(v),np.quantile(u,.95),np.quantile(v,.95),max(u),max(v),sum(v<u),sum(v==u)])
    r=read('paired')
    for kernel in ['wings','neon']:
        a=select(r,kernel=kernel);summary[kernel]=dict(paired_count=len(a),max_sample_difference=max(vals(a,'peak_difference')),median_rms_difference=np.median(vals(a,'rms_difference')))
    a=read('timing-independent')
    summary['timing_crosscheck']={k:max(vals(select(a,k=k),'difference_s')) for k in ['4096','65536','256']}
    summary['checks']={name:len(read(name)) for name in ['common','stress','edge-detail','edge-shifts','isolated','short-control','quantization','attribution','phase','response-prediction','timing-independent','timing-injections']}
    (D/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':main()
