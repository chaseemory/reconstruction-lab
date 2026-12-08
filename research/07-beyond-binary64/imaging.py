from finalists import *
def main():
    rows=[]
    for p,(k,b,cut) in vi.PROFILES.items():
        a,norm=grid_response(k,b,pad=32);m=2*(len(a)-1)
        for f in (2,4,8,16):
            z=aliases(a,f);period=m*f//16;ny=m//32
            q=np.arange(int(ny*cut)+1);rss=np.zeros(len(q))
            for l in range(f):
                j=(q+l*m//16)%period;rr=z[np.minimum(j,period-j)];rss+=rr**2
            rows.append(dict(profile=p,k=k,f=f,probe='passband max',source_hz=np.argmax(rss)*48000/(m//16),rss_error=np.sqrt(max(rss))))
            for frac in (cut,(1+cut)/2,.999,1):
                q=round(ny*frac);j=(q+np.arange(f)*m//16)%period;ix=np.minimum(j,period-j);g=z[ix].copy()
                if q==ny:g[ix==ny]+=1;g[0]-=1
                rows.append(dict(profile=p,k=k,f=f,probe='tone',source_hz=q*48000/(m//16),base_error=g[0],max_image=max(abs(g[1:])),rss_error=np.linalg.norm(g)))
    save('complex-response.csv',rows)
if __name__=='__main__':main()
