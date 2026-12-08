"""Test cropped, rewindowed and double-angle alternatives for unequal supports."""
from finalists import *
def main():
    base=taps(36,16);out=[]
    for f,k in [(4,2048),(2,2048),(2,8192)]:
        n=f*k+1;mid=n//2;bank=R/'01-from-pre-echo-to-a-pi-filter/review-follow-up/coefficients'/f'L{f}-N{n}-B36.f64'
        exact=np.fromfile(bank,'<f8');choices={'independent':exact}
        if k<K:
            h=taps(36,f);small=h[len(h)//2-mid:len(h)//2+mid+1].copy()
            choices['center-crop']=small;rw=small.copy()
            for j in range(1,mid):
                if j%f:
                    u=mp.mpf(j)/mid;win=lambda t:mp.besseli(0,36*mp.sqrt(1-t*t))
                    rw[mid+j]=rw[mid-j]=float(mp.mpf(float(small[mid+j]))*win(u)/win(u/2))
            choices['rewindow-rounded']=rw
        else:
            v=np.zeros(n);v[mid]=1;root=mp.sqrt(mp.mpf('.5'))
            for j in range(1,mid,2):
                v[mid+j]=v[mid-j]=float(mp.mpf(float(base[len(base)//2+4*j]))*root*(1 if j%8 in [1,7] else -1))
            choices['double-angle-rounded']=v
        for label,h in choices.items():
            e=response(h,f,f'support-{f}-{k}-{label}')
            M=2*(len(e)-1);ny=M//(2*f);g=736
            a=enclosed(e[:ny-g+1],h,f,M);s=enclosed(e[ny+g:],h,f,M)
            out.append(dict(factor=f,k=k,method=label,pass_hz=24000-11.5*48000/k,pass_bound=a,stop_db=-db(s),changed_taps=np.count_nonzero(h!=exact),max_delta=max(abs(h-exact))))
    table('support',out)
def db(v):return 20*np.log10(v)
if __name__=='__main__':main()
