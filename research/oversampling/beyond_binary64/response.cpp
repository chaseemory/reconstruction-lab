// Offline only: integer radix-two FFT at a fixed 176 fractional bits.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <mpfr.h>
using U=uint64_t;using U2=unsigned __int128;
struct Q{
    U l=0,m=0,h=0;
    Q()=default;
    Q(U a,U b=0,U c=0):l(a),m(b),h(c){}
    Q operator+(Q b)const{U2 a=U2(l)+b.l,t=U2(m)+b.m+U(a>>64);return {U(a),U(t),h+b.h+U(t>>64)};}
    Q operator-()const{return Q(~l,~m,~h)+Q(1);}
    Q operator-(Q b)const{return *this+(-b);}
    explicit operator double()const{
        bool neg=h>>63;Q v=neg?-*this:*this;
        double n=double(v.h)*0x1p128+double(v.m)*0x1p64+double(v.l);return neg?-n:n;
    }
};
struct Z{Q r,i;};
static Q mul(Q a,Q b){
    U x[]={a.l,a.m,a.h},y[]={b.l,b.m,b.h},p[6]{};
    for(int i=0;i<3;i++){
        U carry=0;
        for(int j=0;j<3;j++){
            U2 t=U2(x[i])*y[j]+p[i+j]+carry;p[i+j]=U(t);carry=U(t>>64);
        }
        p[i+3]=carry;
    }
    Q hi(p[3],p[4],p[5]);
    if(a.h>>63)hi=hi-b;
    if(b.h>>63)hi=hi-a;
    return {(p[2]>>48)|(hi.l<<16),(hi.l>>48)|(hi.m<<16),(hi.m>>48)|(hi.h<<16)};
}
static Q word(mpfr_t value,mpfr_t tmp,mpz_t z){
    mpfr_mul_2ui(tmp,value,176,MPFR_RNDN);mpfr_get_z(z,tmp,MPFR_RNDN);
    bool negative=mpz_sgn(z)<0; mpz_abs(z,z);
    uint64_t u[3]{};size_t n;
    mpz_export(u,&n,-1,8,0,0,z);
    Q a(u[0],u[1],u[2]);
    return negative?-a:a;
}
int main(int argc,char**argv){
    if(argc!=4)return 2;
    int m=atoi(argv[1]);std::vector<Z>a(m),w(m/2);
    FILE*src=fopen(argv[2],"rb");FILE*dst=fopen(argv[3],"wb");if(!src||!dst)return 2;
    int n; if(fread(&n,4,1,src)!=1)return 2;
    for(int i=0;i<n;i++){
        uint64_t limbs[3];if(fread(limbs,8,3,src)!=3)return 2;
        a[(i-n/2+m)%m].r=Q(limbs[0],limbs[1],limbs[2]);
    }
    mpfr_t x,y,c,s,t,u,v;mpfr_inits2(256,x,y,c,s,t,u,v,(mpfr_ptr)0);mpz_t z;mpz_init(z);
    mpfr_set_si(t,-2,MPFR_RNDN);mpfr_div_ui(t,t,m,MPFR_RNDN);mpfr_cospi(c,t,MPFR_RNDN);mpfr_sinpi(s,t,MPFR_RNDN);
    mpfr_set_ui(x,1,MPFR_RNDN);
    mpfr_set_zero(y,1);
    for(int i=0;i<m/2;i++){
        w[i]={word(x,t,z),word(y,t,z)};
        mpfr_mul(t,y,s,MPFR_RNDN);mpfr_fms(u,x,c,t,MPFR_RNDN);
        mpfr_mul(t,y,c,MPFR_RNDN);mpfr_fma(v,x,s,t,MPFR_RNDN);mpfr_swap(x,u);mpfr_swap(y,v);
    }
    for(int i=1,j=0;i<m;i++){int b=m>>1;while(j&b){j^=b;b>>=1;}j^=b;if(i<j)std::swap(a[i],a[j]);}
    for(int len=2;len<=m;len*=2)for(int i=0;i<m;i+=len)for(int j=0;j<len/2;j++){
        Z u=a[i+j],v=a[i+j+len/2],h=w[j*(m/len)];
        Q r=mul(v.r,h.r)-mul(v.i,h.i),t=mul(v.r,h.i)+mul(v.i,h.r);
        a[i+j]={u.r+r,u.i+t};a[i+j+len/2]={u.r-r,u.i-t};
    }
    for(int i=0;i<=m/2;i++){
        Q r=a[i].r;if(i<=m/32)r=r-Q(0,0,1ULL<<48);
        double d=double(r)*0x1p-176;if(fwrite(&d,8,1,dst)!=1)return 2;
    }
    return fclose(dst);
}
