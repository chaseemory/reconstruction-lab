from finalists import *
def main():
    out=[]
    for r in csv.DictReader((D/'extended-frontier.csv').open()):
        if float(r['cut'])!=.9809:continue
        k=int(r['k']);b=float(r['beta'])
        # Direct edge oracle against the independent wide FFT before using a new precision class.
        a,norm=grid_response(k,b,pad=32);m=(len(a)-1)*2
        for f in (2,4,8,16):
            h=coeff(k,b,f);v=aliases(a,f)
            with mp.workprec(350):
                for j in [m//128,math.floor(.9809*m/32),math.ceil(1.0191*m/32)]:
                    w=mp.expj(2*mp.pi*j/(m*f/16));z=mp.mpc(1);ss=h[len(h)//2]
                    for t in h[len(h)//2+1:]:z*=w;ss+=2*int(t)*z.real
                    d=ss/(f*2**S)-int(j<=m//32);diff=abs(float(d)-v[j]);parts=sum(abs(a[min(q,m-q)]) for i in range(16//f) for q in [(j+i*m*f//16)%m])
                    assert diff<1e-60+1e-14*parts,(f,j,d,v[j])
                    out.append(dict(k=k,f=f,j=j,mpfr=float(d),grid=v[j],difference=diff))
        for method in ('q96','q128','double-double','binary128-rn-dot'):
            for sh,bw in OLD:
                run((method,sh,bw,[44,160],k,b,16,True))
        save('deep-grid-check.csv',out)
if __name__=='__main__':main()
