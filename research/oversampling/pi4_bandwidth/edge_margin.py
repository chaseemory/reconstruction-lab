"""Matched-K control at the 98.56% edge, where finite and stored-coefficient RMS are close."""
from shared import HERE,write
from certify import verify
from search import screen
from validate import exact_edge,edge_stages,tr
import numpy as np

def main():
    k=1614;cut=.9856;s=exact_edge.stimulus(cut)
    high,low=s.grid(16*s.L,44);rows=[]
    for num in range(1152,1201): # [36, 37.5], spacing 1/32
        beta=num/32
        probe=screen(k,beta,0.,pad=16)[-1]
        room=k*(1-cut)/2-probe['guard']
        # The coarse grid can round outward by half of a grid bin.
        if room < -32*k/probe['grid']:
            rows.append(dict(k=k,beta=beta,screen_margin=room,certified=0));continue
        cert=verify(k,beta,cut)
        if not cert:
            rows.append(dict(k=k,beta=beta,screen_margin=room,certified=0));continue
        r=dict(k=k,beta=beta,screen_margin=room,certified=1,
               pass_db=max(v['pass_db'] for v in cert),stop_db=max(v['stop_db'] for v in cert))
        for f in (2,16):
            y=tr.render(high[::16].copy(),k,beta,0.,f)
            vals=edge_stages(y,high,low,k,beta,f,s.L)
            for stage in ('finite','effective_coefficient','arithmetic'):
                r[stage+str(f)]=np.sqrt(np.mean(vals[stage]**2))
        rows.append(r)
    write('margin-control.csv',rows)
if __name__=='__main__':main()
