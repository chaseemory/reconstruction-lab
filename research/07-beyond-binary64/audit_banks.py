"""Compare the 224-fraction filter lattice to an independent 384-bit regeneration."""
from banks import *
def main():
    build();src=(T/'taps.c').read_text().replace('bits = 320, order = 170','bits = 384, order = 220').replace('phase[p],224,R','phase[p],336,R')
    (T/'audit-taps.c').write_text(src);subprocess.run(['cc','-O3','-I/opt/homebrew/include',T/'audit-taps.c','-L/opt/homebrew/lib','-lmpfr','-o',T/'audit-taps'],check=True)
    rows=[]
    configs=[(k,b) for k,b,cut in vi.PROFILES.values()]+[(int(r['k']),float(r['beta'])) for path in ('filter-frontier.csv','extended-frontier.csv') for r in csv.DictReader((D/path).open()) if float(r['cut'])==.9809]
    for k,b in configs:
        path=T/'recheck.txt';subprocess.run([T/'audit-taps',str(k),path,os.devnull,str(b)],check=True)
        true=np.array([int(v) for v in path.read_text().split()],object).reshape(k//2,15);low=taps(k,b)[:8*k].reshape(k//2,16)[:,1:]
        # Original coefficient recipe independently recovers the same 224-fraction approximation.
        assert all(rn(v,112)==w for v,w in zip(true.flat,low.flat))
        for form,n in [('fixed',64),('fixed',72),('fixed',80),('fixed',96),('fixed',128),('float',53),('float',113),('dd',53)]:
            def rq(x,scale):
                if form=='fixed':return rn(x,scale-n+1)<<(scale-n+1)
                step=max(0,abs(x).bit_length()-n);h=rn(x,step)<<step
                if form=='dd':
                    z=x-h;shift=max(0,abs(z).bit_length()-53);h+=rn(z,shift)<<shift
                return h
            diff=changed=words=0
            for j in range(k//2):
                for p in range(8):
                    for sign in ([1,-1] if p<7 else [1]):
                        v=true[j,p]+sign*true[j,14-p];w=low[j,p]+sign*low[j,14-p]
                        e=rq(v,337)-(rq(rn(w,1),224)<<113)
                        changed+=bool(e);diff=max(diff,abs(e));words+=1
            rows.append(dict(k=k,beta=b,fmt=form,bits=n,words=words,changed=changed,max_absolute=math.ldexp(float(diff),-337)))
        save('coefficient-rounding.csv',rows)
if __name__=='__main__':main()
