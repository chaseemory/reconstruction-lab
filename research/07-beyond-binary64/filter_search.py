from response import *
def main():
    compile_fft();raw=[];cert=[];best=[]
    for p,(k,b,cut) in vi.PROFILES.items():
        rs=bands(k,b,cut,pad=32);cert.extend(dict(profile=p,target=0,**r) for r in rs)
    for target in (330,360,400,450,500,600):
        cut=.9809
        for headroom in (0,1,2):
            attempts=[]
            for delta in (-1.5,-.75,0.,.75):
                b=round((target/8.685889638+delta+headroom)*16)/16
                base=2*math.ceil((b/np.pi)/(1-cut))
                for dk in (-12,-4,4,12,24):
                    k=base+dk;v,n=grid_response(k,b,pad=4);m=(len(v)-1)*2
                    err=0.
                    for f in (2,4,8,16):
                        z=aliases(v,f)
                        err=max(err,max(abs(z[:math.floor(cut*m/32)+1])),max(abs(z[math.ceil((2-cut)*m/32):])))
                    row=dict(target=target,k=k,beta=b,witness_db=db(err));raw.append(row)
                    if db(err)<=-target:attempts.append((k,db(err),b))
            winner=None
            for k,_,b in sorted(attempts):
                rs=bands(k,b,cut,pad=32);cert.extend(dict(profile='search',target=target,**r) for r in rs)
                if max(max(r['pass_bound'],r['stop_bound']) for r in rs)<=-target:
                    winner=(k,b);break
            if winner:
                best.append(dict(target=target,k=k,beta=b,n=16*k+1,cut=cut))
                break
        save('filter-screen.csv',raw);save('certificates.csv',cert);save('filter-frontier.csv',best)
        print(target,winner,flush=True)
if __name__=='__main__':main()
