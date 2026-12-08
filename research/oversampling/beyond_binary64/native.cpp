// Stereo direct FIR. Integer GEMM evaluates exact small-digit products;
// each returned digit sum is integral and exactly representable in binary64.
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <arm_neon.h>
#include <array>
#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <limits>
#include <mpfr.h>
using U=uint64_t;using I=int64_t;using U2=unsigned __int128;using I2=__int128;
struct Wide{
    U w[5]{};
    void add(I value,int shift){
        int j=shift/64,b=shift%64;
        U sign=U(-(value<0)),v=U(value),carry=0;
        for(int i=j;i<5;++i){
            U word=i==j?v<<b:(i==j+1 && b?(sign<<b)|(v>>(64-b)):sign);
            U2 t=U2(w[i])+word+carry;w[i]=U(t);carry=U(t>>64);
        }
    }
    // Checked saturation and round-to-nearest-even at output. Widths used here are <=128.
    void finish(int drop,int bits,U*out)const{
        bool neg=w[4]>>63;U mag[5];U carry=neg;
        for(int i=0;i<5;++i){U2 t=U2(neg?~w[i]:w[i])+carry;mag[i]=U(t);carry=U(t>>64);}
        auto word=[&](int shift){int i=shift/64,b=shift%64;if(i>=5)return U(0);
            return (mag[i]>>b)|(b && i<4?mag[i+1]<<(64-b):0);};
        bool up=false;
        if(drop){int i=(drop-1)/64,b=(drop-1)%64;bool sticky=bool(mag[i]&((U(1)<<b)-1));
            for(int j=0;j<i;++j)sticky|=bool(mag[j]);
            up=((mag[i]>>b)&1) && (sticky || (word(drop)&1));}
        U2 v=U2(word(drop))|(U2(word(drop+64))<<64);
        U2 lim=(U2(1)<<(bits-1))-!neg;
        bool overflow=v>lim || (up && v==lim);
        for(int i=drop+128;i<320;i+=64)overflow|=word(i)!=0;
        v=overflow?lim:v+up;if(neg)v=-v;out[0]=U(v);out[1]=U(v>>64);
    }
};
struct Workspace{std::vector<double>x,c,y;std::vector<I>diags;};
extern "C" void* new_work(){return new Workspace;}
extern "C" void free_work(void*p){delete static_cast<Workspace*>(p);}
// Coefficients are prepacked as [tap, output phase, coefficient digit].
// x is [time, stereo, input digit]. Input history already includes k past frames.
extern "C" void digits(void* ptr,int mode,int k,int f,int n,int nx,int nc,int radix,
    int xb,int cb,int ob,const double*x,const double*c,U*out,U*exact){
    auto&w=*static_cast<Workspace*>(ptr);
    int cols=(f-1)*nc, nr=2*n*nx;
    w.y.resize(size_t(nr)*cols);
    if(mode>=2){
        // Transposed packing in small input-frame tiles; contiguous source and destination.
        int tile=mode==3?32:mode==4?64:mode==5?8:16;
        w.x.resize(size_t(tile)*2*nx*k);
        for(int i=0;i<n;i+=tile){
            int frames=std::min(tile,n-i),rows=2*frames*nx;
            for(int j=0;j<k;j++)std::memcpy(w.x.data()+j*rows,x+((i+k-j)*2)*nx,rows*sizeof(double));
            cblas_dgemm(CblasRowMajor,CblasTrans,CblasNoTrans,rows,cols,k,1.,w.x.data(),rows,c,cols,0.,w.y.data()+i*2*nx*cols,cols);
        }
    }else{
    w.x.resize(size_t(nr)*k);
    for(int i=0;i<n;i++)for(int ch=0;ch<2;ch++)for(int t=0;t<nx;t++){
        double*row=&w.x[((2*i+ch)*nx+t)*k];
        for(int j=0;j<k;j++)row[j]=x[((i+k-j)*2+ch)*nx+t];
    }
    if(mode==0)cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,nr,cols,k,1.,w.x.data(),k,c,cols,0.,w.y.data(),cols);
    else {
        // Integer NEON control, explicit signed 32x32 -> 64 widening.
        for(int i=0;i<nr;i++)for(int p=0;p<cols;p+=2){
            int64x2_t sum=vdupq_n_s64(0);
            for(int j=0;j<k;j++){
                auto a=vdup_n_s32(int32_t(w.x[i*k+j]));
                int32_t data[2]={int32_t(c[j*cols+p]),p+1<cols?int32_t(c[j*cols+p+1]):0};
                sum=vmlal_s32(sum,a,vld1_s32(data));
            }
            w.y[i*cols+p]=double(vgetq_lane_s64(sum,0));if(p+1<cols)w.y[i*cols+p+1]=double(vgetq_lane_s64(sum,1));
        }
    }
    }
    for(int i=0;i<n;i++)for(int ch=0;ch<2;ch++)for(int p=0;p<f;p++){
        Wide a;
        if(p==0){for(int t=0;t<nx;t++)a.add(I(x[((i+k/2)*2+ch)*nx+t]),t*radix+cb-1);}
        else{
            I sums[20]{};
            for(int t=0;t<nx;t++)for(int u=0;u<nc;u++)
                sums[t+u]+=I(w.y[((2*i+ch)*nx+t)*cols+(p-1)*nc+u]);
            for(int s=0;s<nx+nc-1;s++)a.add(sums[s],radix*s);
        }
        size_t id=(size_t(i)*f+p)*2+ch;
        if(exact)std::memcpy(exact+5*id,a.w,40);
        a.finish(xb+cb-ob-1,ob,out+2*id);
    }
}
// Folded scalar input <=56 bits, proven accumulator <=128 bits.
extern "C" void scalar(int k,int f,int n,int xb,int cb,int ob,const I*x,const I*c,U*out){
    for(int i=0;i<n;i++)for(int ch=0;ch<2;ch++){
        auto store=[&](int p,I2 v){Wide q;q.w[0]=U(v);q.w[1]=U(U2(v)>>64);q.w[2]=q.w[3]=q.w[4]=U(-(v<0));q.finish(xb+cb-ob-1,ob,out+2*((i*f+p)*2+ch));};
        store(0,I2(x[2*(i+k/2)+ch])*(I2(1)<<(cb-1)));
        for(int p=1;p<=f/2;p++){I2 a=0,b=0;
            for(int j=0;j<k/2;j++){
                I early=x[2*(i+1+j)+ch],late=x[2*(i+k-j)+ch];
                a+=I2(early+late)*c[j*f+2*(p-1)];b+=I2(early-late)*c[j*f+2*(p-1)+1];
            }store(p,a+b);if(p<f/2)store(f-p,a-b);
        }
    }
}
struct DD{double h,l;};
inline DD two(double a,double b){double v=a+b,t=v-a;return {v,(a-(v-t))+(b-t)};}
inline DD add(DD a,DD b){DD v=two(a.h,b.h),w=two(a.l,b.l),t=two(v.h,v.l+w.h);return two(t.h,t.l+w.l);}
inline DD neg(DD a){return {-a.h,-a.l};}
inline DD mul(DD a,DD b){double p=a.h*b.h;return two(p,std::fma(a.h,b.h,-p)+((a.h*b.l+a.l*b.h)+a.l*b.l));}
extern "C" void floating(int k,int f,int n,const DD*x,const DD*c,DD*y){
    for(int i=0;i<n;i++)for(int ch=0;ch<2;ch++){
        y[2*i*f+ch]=x[2*(i+k/2)+ch];
        for(int p=1;p<=f/2;p++){DD s{},d{};
            for(int j=0;j<k/2;j++){DD a=x[2*(i+1+j)+ch],b=x[2*(i+k-j)+ch];
                s=add(s,mul(add(a,b),c[j*f+2*p-2]));d=add(d,mul(add(a,neg(b)),c[j*f+2*p-1]));}
            y[2*(i*f+p)+ch]=add(s,d);if(p<f/2)y[2*(i*f+f-p)+ch]=add(s,neg(d));
        }
    }
}

// Balanced signed base-2^25 digits. Eight pairs of 64-bit integer SIMD
// accumulators span the phases. Carry is deferred until each complete dot.
template<int F> static void intph(int k,int n,int nx,int nc,int xb,int cb,int ob,const int32_t*x,const int32_t*c,U*out){
    constexpr int lanes=F/2;
    for(int i=0;i<n;i++)for(int ch=0;ch<2;ch++){
        I diag[12][F]{};
        for(int t=0;t<nx;t++)for(int u=0;u<nc;u++){
            int64x2_t acc[lanes]{};
            for(int j=0;j<k;j++){
                auto a=vdup_n_s32(x[((i+k-j)*2+ch)*nx+t]);
                const auto*row=c+(u*k+j)*F;
                for(int p=0;p<lanes;p++)acc[p]=vmlal_s32(acc[p],a,vld1_s32(row+2*p));
            }
            for(int p=0;p<lanes;p++)vst1q_s64(diag[t+u]+2*p,vaddq_s64(acc[p],vld1q_s64(diag[t+u]+2*p)));
        }
        for(int p=0;p<F;p++){Wide a;
            if(p==0)for(int t=0;t<nx;t++)a.add(x[((i+k/2)*2+ch)*nx+t],25*t+cb-1);
            else for(int j=0;j<nx+nc-1;j++)a.add(diag[j][p],j*25);
            a.finish(xb+cb-ob-1,ob,out+2*((i*F+p)*2+ch));
        }
    }
}
extern "C" void intphase(int k,int f,int n,int nx,int nc,int xb,int cb,int ob,const int32_t*x,const int32_t*c,U*out){
    if(f==16)intph<16>(k,n,nx,nc,xb,cb,ob,x,c,out);
    if(f==8)intph<8>(k,n,nx,nc,xb,cb,ob,x,c,out);
    if(f==4)intph<4>(k,n,nx,nc,xb,cb,ob,x,c,out);
    if(f==2)intph<2>(k,n,nx,nc,xb,cb,ob,x,c,out);
}
using Vec=float64x2_t;
struct Pair{Vec h,l;};
inline Pair twov(Vec a,Vec b){Vec s=a+b,t=s-a;return {s,(a-(s-t))+(b-t)};}
inline Pair addv(Pair a,Pair b){Pair v=twov(a.h,b.h);return twov(v.h,v.l+(a.l+b.l));}
inline Pair minusv(Pair a){return {-a.h,-a.l};}
inline void dotv(Pair&acc,Pair x,Pair c){
    Vec p=x.h*c.h;Pair s=twov(acc.h,p);
    Vec tail=vfmaq_f64(-p,x.h,c.h);
    tail=vfmaq_f64(tail,x.h,c.l);tail=vfmaq_f64(tail,x.l,c.h);
    acc.h=s.h;acc.l+=s.l+tail;
}
extern "C" void ddvector(int k,int f,int n,const DD*x,const DD*c,DD*y){
    for(int i=0;i<n;i++){
        for(int ch=0;ch<2;ch++)y[(i*f)*2+ch]=x[(i+k/2)*2+ch];
        for(int p=1;p<=f/2;p++){
            Pair s{},d{};
            for(int j=0;j<k/2;j++){
                auto a=vld2q_f64((const double*)(x+2*(i+1+j))),b=vld2q_f64((const double*)(x+2*(i+k-j)));
                Pair v{a.val[0],a.val[1]},w{b.val[0],b.val[1]};
                DD u=c[j*f+2*p-2],v2=c[j*f+2*p-1];
                dotv(s,addv(v,w),{vdupq_n_f64(u.h),vdupq_n_f64(u.l)});
                dotv(d,addv(v,minusv(w)),{vdupq_n_f64(v2.h),vdupq_n_f64(v2.l)});
            }
            Pair h=addv(s,d),l=addv(s,minusv(d));
            float64x2x2_t hi={{h.h,h.l}},lo={{l.h,l.l}};vst2q_f64((double*)(y+2*(i*f+p)),hi);
            if(p<f/2)vst2q_f64((double*)(y+2*(i*f+f-p)),lo);
        }
    }
}
#include <libproc.h>
#include <unistd.h>
extern "C" int singlethread(){return BLASSetThreading(BLAS_THREADING_SINGLE_THREADED);}
extern "C" void counters(U*dst){
    rusage_info_v4 u{};if(proc_pid_rusage(getpid(),RUSAGE_INFO_V4,(rusage_info_t*)&u))std::abort();
    dst[0]=u.ri_instructions;dst[1]=u.ri_cycles;
}
// Streaming ingress: signed PCM in 32/64-bit words or a pair of 64-bit words.
template<typename Input> static void slice_codes(const Input*in,double*out,int count,int digits,int radix){
    const U2 mask=(U2(1)<<radix)-1;const I2 half=I2(1)<<(radix-1);
    for(int i=0;i<count;i++){
        I2 x=in[i];
        for(int j=0;j<digits-1;j++){
            I digit=I((U2(x)+U2(half))&mask)-I(half);
            out[i*digits+j]=double(digit);
            // Shift the quotient before including the balancing carry, including INT128_MAX.
            x=(x>>radix)+((U2(x)&mask)>=U2(half));
        }
        out[i*digits+digits-1]=double(x);
    }
}
extern "C" void encode(int words,int count,int digits,int radix,const void*in,double*out){
    if(words==32)slice_codes(static_cast<const int32_t*>(in),out,count,digits,radix);
    else if(words==64)slice_codes(static_cast<const I*>(in),out,count,digits,radix);
    else slice_codes(static_cast<const I2*>(in),out,count,digits,radix);
}
#include <mach/mach_time.h>
extern "C" void wait_nanos(uint64_t ns){
    static mach_timebase_info_data_t scale=[](){mach_timebase_info_data_t s;mach_timebase_info(&s);return s;}();
    mach_wait_until(mach_absolute_time()+U(U2(ns)*scale.denom/scale.numer));
}
