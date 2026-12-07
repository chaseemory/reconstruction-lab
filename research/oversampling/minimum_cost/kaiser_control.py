"""Fine plain-Kaiser control at and below the lowest-cost operating point."""
from verify import *
from search import screen
def main():
    out=[];hits=[]
    for k in (234,236,238,240):
        for b in np.arange(34.25,35.412,.015625):
            row=next(z for z in screen(k,b,0.) if z['target']==320)
            g=float(row['guard']);spacing=16*k/row['grid']
            result=dict(k=k,beta=b,guard=g,verdict='grid violation')
            if g<=k*(1-BANDS[0])/2+spacing+1e-12:
                for pad in (32,64,128,256):
                    v=audit(k,b,0.,BANDS[0],320,pad)
                    mx=max(max(z['pass_bound'],z['stop_bound']) for z in v)
                    witness=max(max(z['grid_witness'],abs(z['pass_edge']),abs(z['stop_edge'])) for z in v)
                    result.update(bound_db=db(mx),witness_db=db(witness))
                    if mx<=1e-16:result['verdict']='certified';hits.extend(v);break
                    if witness>1e-16:result['verdict']='grid or edge violation';break
                    result['verdict']='not enclosed'
            out.append(result)
        table('kaiser-local',out)
    if hits:table('kaiser-hits',hits)
    table('plain-kaiser-control',[r for pad in (32,64,128,256) for r in audit(240,34.875,0.,BANDS[0],320,pad)])
if __name__=='__main__':main()
