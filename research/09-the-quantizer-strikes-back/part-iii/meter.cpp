// Offline radix-two transform. Input records are two exact binary64 residual limbs.
#include <boost/multiprecision/cpp_bin_float.hpp>
#include <cmath>
#include <complex>
#include <cstdio>
#include <fstream>
#include <vector>
using Real=boost::multiprecision::number<boost::multiprecision::cpp_bin_float<72>>;
struct Z {
    Real re,im;
    Z(Real a=0,Real b=0):re(a),im(b){}
};
static Z operator+(const Z&a,const Z&b){return {a.re+b.re,a.im+b.im};}
static Z operator-(const Z&a,const Z&b){return {a.re-b.re,a.im-b.im};}
static Z operator*(const Z&a,const Z&b){return {a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re};}
static Real norm(const Z&a){return a.re*a.re+a.im*a.im;}
static void fft(std::vector<Z>& x,const std::vector<Z>& roots){
    const int n=x.size();
    for(int i=1,j=0;i<n;i++){
        int bit=n>>1;
        while(j&bit){j^=bit;bit>>=1;}
        j^=bit;
        if(i<j)std::swap(x[i],x[j]);
    }
    for(int h=1;h<n;h*=2)for(int i=0;i<n;i+=2*h)for(int j=0;j<h;j++){
        Z a=x[i+j],b=x[i+j+h]*roots[j*(n/(2*h))];
        x[i+j]=a+b;x[i+j+h]=a-b;
    }
}
int main(int argc,char**argv){
    if(argc!=4&&argc!=5)return 1;
    int n=std::stoi(argv[1]),fs=std::stoi(argv[2]),target=std::stoi(argv[3]);
    if(n<2||(n&(n-1)))return 2;
    Real pi=acos(Real(-1)),sumw=0;std::vector<Real>w(n);std::vector<Z> roots(n/2),x(n);
    for(int k=0;k<n;k++){
        Real angle=pi*k/n;
        w[k]=pow(sin(angle),24);sumw+=w[k]*w[k];
        if(k<n/2)roots[k]=Z(cos(2*angle),-sin(2*angle));
    }
    std::vector<Real> synthetic;
    if(argc==5){
        synthetic.resize(n);std::ifstream spec(argv[4]);Real hz,peak,phase;
        while(spec>>hz>>peak>>phase){
            Real w=2*pi*hz/fs,c=2*cos(w),a=cos(phase),b=cos(phase-w);
            for(int i=0;i<n;++i){synthetic[i]+=peak*a;Real next=c*a-b;b=a;a=next;}
        }
        if(!spec.eof()||!target)return 4;
    }
    std::vector<double> limbs(2*n);Real power=0,dc=0;long blocks=0;
    do{
        if(!target && fread(limbs.data(),sizeof(double),limbs.size(),stdin)!=limbs.size())break;
        Real mean=0;
        for(int i=0;i<n;i++){
            Real v;
            if(!synthetic.empty())v=synthetic[i];
            else if(target){
                // Off-lattice ultrasonic and in-band components plus DC.
                v=pow(Real(10),Real(-125)/20)*cos(2*pi*Real("111111.371")*i/fs);
                if(target!=-999)v+=pow(Real(10),Real(target)/20)*(Real(".5")+sqrt(Real("1.5"))*sin(2*pi*Real("7831.23")*i/fs));
            }else v=Real(limbs[2*i])+Real(limbs[2*i+1]);
            mean+=v;x[i]=Z(v*w[i],0);
        }
        dc+=mean/n;fft(x,roots);
        for(int j=0;j<=20000LL*n/fs;j++)power+=(j?2:1)*norm(x[j]);
        blocks++;
    }while(!target);
    if(!blocks)return 3;
    std::cout<<std::setprecision(18)<<10*log10(power/(blocks*n*sumw))<<" "<<dc/blocks<<" "<<blocks<<"\n";
}
