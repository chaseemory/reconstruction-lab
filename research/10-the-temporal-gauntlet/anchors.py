"""High-precision analytic locations for reconstructing absolute feature timestamps."""
from fixtures import *
from observe import *
from banks import table
def main():
    rows=[]
    for (sh,b),off in jobs().items():
        s=stimulus(sh,b);cache={}
        for fs in (705600,768000):
            for view in ('full','audio','source','interior-audio','interior-source','protected-audio','protected-source','lp40','lp55','lp120'):
                if view.startswith('lp') and not (sh in ('hold1','hold3','edge-rich','pair','asymmetric') and (sh.startswith('hold') or (sh,b) in OLD)):continue
                g=transfer(view,s.bins*fs/(s.L*16),fs)
                if g.astype(complex).tobytes() not in cache:
                    p,anc=geometry(s,view,fs);points={}
                    for k,t,m,_,_,_ in anc:
                        with vi.mp.workdps(76):
                            root=vi.mp.findroot(lambda u:p.mval(u,m),vi.mp.mpf(t),df=lambda u:p.mval(u,m+1),solver='newton',verify=False)
                            # Keep periodic branch nearest the actual reported grid anchor.
                            points[k]=vi.mp.nstr(root,62)
                    cache[g.astype(complex).tobytes()]=points
                pts=cache[g.astype(complex).tobytes()]
                for k,feat in enumerate(LABELS):
                    rows.append(dict(shape=sh,band=b,fs=fs,view=view,feature=feat,root_frame_decimal=pts.get(k,''),input_period_frames=s.L))
    table('anchors.csv',rows)
if __name__=='__main__':main()
