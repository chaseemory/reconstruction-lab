// build.py supplies outside.cpp from the archived variable-support kernel.
#define run archived
#include "outside.cpp"
#undef run
#include <algorithm>
#include <type_traits>
#include <cstdlib>
using V=float64x2_t;
static inline V errsum(V a,V b,V sum){
    V bv=sum-a;
    return (a-(sum-bv))+(b-bv);
}
#include "tail.inc"
template<int M> struct Dot{
    static constexpr int slots=M==2?2:M==3?4:M==4?13:1;
    V s[slots]{},corr{},block{};
    inline void add(int j,V x,V w){
        if constexpr(M==4){
            V value=x*w;
            for(int r=0;r<slots;++r){
                if(!((j>>r)&1)){s[r]=value;break;}
                value+=s[r];s[r]=vdupq_n_f64(0);
            }
        }else if constexpr(M==5){
            block=vfmaq_f64(block,x,w);
            if((j&31)==31){s[0]+=block;block=vdupq_n_f64(0);}
        }else if constexpr(M==6){
            V y=x*w-corr,t=s[0]+y;corr=(t-s[0])-y;s[0]=t;
        }else if constexpr(M==7){
            V p=x*w,t=s[0]+p;
            corr+=vbslq_f64(vcgeq_f64(vabsq_f64(s[0]),vabsq_f64(p)),(s[0]-t)+p,(p-t)+s[0]);
            s[0]=t;
        }else{s[j%slots]=vfmaq_f64(s[j%slots],x,w);}
    }
    inline void exact(V x,V xt,V w){
        V p=x*w,t=s[0]+p;
        V tail=vfmaq_f64(-p,w,x)+errsum(s[0],p,t);
        corr+=vfmaq_f64(tail,xt,w);s[0]=t;
    }
    inline V value() const{
        V v=s[0];
        for(int i=1;i<slots;++i)v+=s[i];
        if constexpr(M==5)v+=block;
        if constexpr(M==7)v+=corr;
        return v;
    }
};
template<int M,int F,int N=-1> static void calculate(int k,const double*x,const double*c,double*y,int n){
    constexpr int groups=F==2?1:F/4;
    constexpr int channels=F==2?1:2;
    constexpr int center=N>=0?N:M==8?1:M==9||M==12||M==13?4:M==10?16:0;
    for(int i=0;i<n;++i){
        Dot<M> pos[channels][groups],neg[channels][groups];
        auto row=[&](int j,int index,auto corrected){
            constexpr bool fix=decltype(corrected)::value;
            for(int ch=0;ch<channels;++ch){
                V a,b;
                if constexpr(F==2){a=vld1q_f64(x+2*(i+1+j));b=vld1q_f64(x+2*(i+k-j));}
                else{a=vdupq_n_f64(x[2*(i+1+j)+ch]);b=vdupq_n_f64(x[2*(i+k-j)+ch]);}
                V sx=a+b,dx=a-b;
                for(int g=0;g<groups;++g){
                    V w,u{};
                    if constexpr(F==2)w=vdupq_n_f64(c[j]);
                    else{w=vld1q_f64(c+j*F+2*g);u=vld1q_f64(c+j*F+F/2+2*g);}
                    if constexpr(fix && M==12){
                        pos[ch][g].add(index,a,w);pos[ch][g].add(index,b,w);
                        if constexpr(F>2){neg[ch][g].add(index,a,u);neg[ch][g].add(index,-b,u);}
                    }else if constexpr(fix){
                        pos[ch][g].exact(sx,errsum(a,b,sx),w);
                        if constexpr(F>2)neg[ch][g].exact(dx,errsum(a,-b,dx),u);
                    }else{
                        pos[ch][g].add(index,sx,w);
                        if constexpr(F>2)neg[ch][g].add(index,dx,u);
                    }
                }
            }
        };
        int stop=M==11?0:k/2-center;
        for(int j=0;j<stop;++j)row(M==1?k/2-1-j:j,j,std::false_type{});
        for(int j=stop;j<k/2;++j)row(M==13?k/2-1-(j-stop):j,j,std::true_type{});
        vst1q_f64(y+2*i*F,vld1q_f64(x+2*(i+k/2)));
        for(int ch=0;ch<channels;++ch)for(int g=0;g<groups;++g){
            V a=pos[ch][g].value(),b=neg[ch][g].value(),p=a+b,m=a-b;
            if constexpr(M>=8 && M!=12){
                V u=pos[ch][g].corr,v=neg[ch][g].corr;
                p+=errsum(a,b,p)+(u+v);m+=errsum(a,-b,m)+(u-v);
            }
            if constexpr(F==2)vst1q_f64(y+2*(i*F+1),p);
            else for(int t=0;t<2;++t){int phase=2*g+t+1;
                y[2*(i*F+phase)+ch]=p[t];
                if(phase<F/2)y[2*(i*F+F-phase)+ch]=m[t];}
        }
    }
}
template<int M> static void dispatch(int f,int k,const double*x,const double*c,double*y,int n){
    if(f==2)calculate<M,2>(k,x,c,y,n);
    if(f==4)calculate<M,4>(k,x,c,y,n);
    if(f==8)calculate<M,8>(k,x,c,y,n);
    if(f==16)calculate<M,16>(k,x,c,y,n);
}
template<int Count,bool Wing> static void tails(int f,int k,const double*x,const double*c,double*y,int n){
    if(f==2){if constexpr(Wing)archived(f,k,x,c,y,n);else calculate<9,2,Count>(k,x,c,y,n);}
    if(f==4)tailrender<4,Count,Wing>(x,c,y,n,k);
    if(f==8)tailrender<8,Count,Wing>(x,c,y,n,k);
    if(f==16)tailrender<16,Count,Wing>(x,c,y,n,k);
}
#define CASE(M) case M:dispatch<M>(f,k,x,c,y,n);break;
extern "C" void variant(int m,int f,int k,const double*x,const double*c,double*y,int n){
    switch(m){case 0:archived(f,k,x,c,y,n);break;
    CASE(1) CASE(2) CASE(3) CASE(4) CASE(5) CASE(6) CASE(7) CASE(8) CASE(9) CASE(10) CASE(11) CASE(12) CASE(13)
    case 14:tails<1,false>(f,k,x,c,y,n);break;
    case 15:tails<4,false>(f,k,x,c,y,n);break;
    case 16:tails<12,false>(f,k,x,c,y,n);break;
    case 17:tails<32,false>(f,k,x,c,y,n);break;
    case 18:tails<1,true>(f,k,x,c,y,n);break;
    default:std::abort();}
}
extern "C" void run(int f,int k,const double*x,const double*c,double*y,int n){
    static int method=std::atoi(std::getenv("VI_METHOD"));variant(method,f,k,x,c,y,n);
}
