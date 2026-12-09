"""Certify the actual innovation input column separately from arbitrary state disturbances."""
from free_qual import *
def main():
    rows=[];stages=[];pairs={}
    for name,fs,b,s in list(policies(True))+list(selected()):
        if not len(s):continue
        for order in ('original','reverse','balanced'):
            a=ordering(s,order,fs);k=a.tobytes()
            if k not in pairs:pairs[k]=certificate(a,direct=True)
            c,detail=pairs[k];key=dict(policy=name,fs=fs,bits=b,ordering=order)
            rows.append(dict(**key,**c));stages.extend(dict(**key,**r) for r in detail)
    save('invariant.csv',rows);save('invariant-sections.csv',stages)
if __name__=='__main__':main()
