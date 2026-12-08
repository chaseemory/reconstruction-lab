from finalists import *
def main():
    cert=[];summary=[];screen=[]
    for target,cut in [(680,.9809),(740,.9809),(800,.9809),*[(t,c) for t in (400,600) for c in (20000/22050,.95,.99,vi.PROFILES['Intense'][2])]]:
        candidates=[]
        for dbeta in (-1.5,-.75,0,.75):
            b=round((target/8.685889638+dbeta)*16)/16
            base=2*math.ceil(b/np.pi/(1-cut))
            for dk in (-4,4,12,24):
                k=base+dk;a,n=grid_response(k,b,pad=4);m=(len(a)-1)*2;err=0
                for f in (2,4,8,16):
                    v=aliases(a,f);err=max(err,max(abs(v[:math.floor(cut*m/32)+1])),max(abs(v[math.ceil((2-cut)*m/32):])))
                screen.append(dict(target=target,cut=cut,k=k,beta=b,witness_db=db(err)))
                if db(err)<-target:candidates.append((k,db(err),b))
        for k,_,b in sorted(candidates):
            rr=bands(k,b,cut,pad=32);cert.extend(dict(target=target,**r) for r in rr)
            if max(max(r['pass_bound'],r['stop_bound']) for r in rr)<=-target:
                summary.append(dict(target=target,cut=cut,k=k,beta=b,n=16*k+1));break
        save('extended-frontier.csv',summary);save('extended-certificates.csv',cert);save('extended-screen.csv',screen)
        print(target,cut,flush=True)
if __name__=='__main__':main()
