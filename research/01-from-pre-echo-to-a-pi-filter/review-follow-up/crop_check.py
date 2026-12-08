"""Test the proposed 4x shortened fallback against the independently windowed design."""
import json, math
import numpy as np
from filter_check import HERE, response, enclosure
p=HERE/'coefficients'
h=np.fromfile(p/'L4-N16385-B36.f64','<f8')
g=np.fromfile(p/'L4-N8193-B36.f64','<f8')
rows={}
for name,arr in [('independent',g),('center_crop',h[4096:-4096]),('every_other',h[::2].copy())]:
    l=2 if name=='every_other' else 4
    m=64*(len(arr)-1); ny=m//(2*l)
    e=response(arr,m,l)
    bound=lambda v:enclosure(v,sum(abs(arr))/l,math.pi/64)
    rows[name]=dict(l=l,max_difference_from_8193_4x=max(abs(g-arr)),pass_db=-20*math.log1p(-bound(e[:ny-736+1]))/math.log(10),
                    stop_db=-20*math.log10(bound(e[ny+736:])),grid_stop_db=-20*math.log10(max(abs(e[ny+736:]))))
(HERE/'fallback.json').write_text(json.dumps(rows,indent=2)+'\n')
