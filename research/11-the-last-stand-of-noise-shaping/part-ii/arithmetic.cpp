// Offline comparison of the native quantizer with 113-bit recurrence driven by its observed innovations.
#include <boost/multiprecision/cpp_bin_float.hpp>
#include <cstdio>
#include <vector>
using Real=boost::multiprecision::cpp_bin_float_quad;
int main(){
    int n,frames;
    if(std::fread(&n,sizeof n,1,stdin)!=1 || std::fread(&frames,sizeof frames,1,stdin)!=1 || n<0 || n>16 || frames<1)return 1;
    double h[16][4]{};
    if(std::fread(h,4*sizeof(double),n,stdin)!=static_cast<size_t>(n))return 2;
    Real s[16]{}, t[16]{};
    for(int i=0;i<frames;++i){
        double x[4]; // innovation, native exact residual high and low, native feedback
        if(std::fread(x,sizeof(double),4,stdin)!=4)return 3;
        Real fb=0;
        for(int j=0;j<n;++j)fb+=s[j];
        Real w=x[0];
        Real r=Real(x[1])+Real(x[2]);
        double e[3]={static_cast<double>(r-w-fb),static_cast<double>(r-w-Real(x[3])),static_cast<double>(Real(x[3])-fb)};
        if(std::fwrite(e,sizeof(double),3,stdout)!=3)return 4;
        for(int j=0;j<n;++j){
            Real old=s[j];s[j]=Real(h[j][0])*w-Real(h[j][2])*old+t[j];
            t[j]=Real(h[j][1])*w-Real(h[j][3])*old;w+=old;
        }
    }
}
