// Chronological controls use each FP64 packed term directly; no re-rounding of reconstructed taps.
#include <arm_neon.h>
#include <cstdlib>
extern "C" void archived(int,int,const double*,const double*,double*,int);
template<bool Reverse> static void chronological(int k,const double*x,const double*c,double*y,int n){
    using V=float64x2_t;
    for(int i=0;i<n;++i){
        for(int ch=0;ch<2;++ch){
            V pos[4]{},neg[4]{};
            for(int t=0;t<k;++t){
                int h=Reverse?k-1-t:t,j=h<k/2?h:k-1-h;
                double a=x[2*(i+1+h)+ch],b=h<k/2?a:-a;
                for(int g=0;g<4;++g){
                    V u=vld1q_f64(c+16*j+2*g),v=vld1q_f64(c+16*j+8+2*g);
                    pos[g]=vfmaq_n_f64(vfmaq_n_f64(pos[g],u,a),v,b);
                    neg[g]=vfmsq_n_f64(vfmaq_n_f64(neg[g],u,a),v,b);
                }
            }
            y[32*i+ch]=x[2*(i+k/2)+ch];
            for(int g=0;g<4;++g)for(int t=0;t<2;++t){
                int p=2*g+t+1;y[32*i+2*p+ch]=pos[g][t];
                if(p<8)y[32*i+2*(16-p)+ch]=neg[g][t];
            }
        }
    }
}
static void blocks(int k,const double*x,const double*c,double*y,int n){
    using V=float64x2_t;
    for(int i=0;i<n;++i)for(int ch=0;ch<2;++ch){
        y[32*i+ch]=x[2*(i+k/2)+ch];
        for(int g=0;g<4;++g){
            V sum{},dif{};
            for(int start=0;start<k/2;start+=32){
                V p[32]{},q[32]{};
                for(int j=start;j<start+32 && j<k/2;++j){
                    double a=x[2*(i+1+j)+ch],b=x[2*(i+k-j)+ch];
                    p[j-start]=vmulq_n_f64(vld1q_f64(c+16*j+2*g),a+b);
                    q[j-start]=vmulq_n_f64(vld1q_f64(c+16*j+8+2*g),a-b);
                }
                for(int step=1;step<32;step*=2)for(int t=0;t<32;t+=2*step){p[t]+=p[t+step];q[t]+=q[t+step];}
                sum+=p[0];dif+=q[0];
            }
            V plus=sum+dif,minus=sum-dif;
            for(int t=0;t<2;++t){int p=2*g+t+1;y[32*i+2*p+ch]=plus[t];if(p<8)y[32*i+2*(16-p)+ch]=minus[t];}
        }
    }
}
extern "C" void ordered(int m,int f,int k,const double*x,const double*c,double*y,int n){
    if(f!=16)std::abort();
    if(m==0)archived(f,k,x,c,y,n);
    if(m==1)chronological<false>(k,x,c,y,n);
    if(m==2)chronological<true>(k,x,c,y,n);
    if(m==3)blocks(k,x,c,y,n);
}
extern "C" void run(int f,int k,const double*x,const double*c,double*y,int n){
    static int m=std::atoi(std::getenv("VI_METHOD"));ordered(m,f,k,x,c,y,n);
}
