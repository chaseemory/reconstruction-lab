// Input adapter (binary64 to centered PCM parts), RNG and persistent stereo shaper included.
#include "extended.cpp"
#include <chrono>
#include <ctime>
#include <fstream>
#include <iostream>
#include <iomanip>
int main(int argc,char**argv){
    if(argc!=6)return 2;
    int fs=std::stoi(argv[1]),bits=std::stoi(argv[2]),mode=std::stoi(argv[3]),reps=std::stoi(argv[4]);
    std::ifstream in(argv[5]);std::vector<double> taps;double z;
    while(in>>z)taps.push_back(z);
    if(taps.empty()||taps.size()%4)return 3;
    auto *s=ext_new(taps.data(),int(taps.size()/4),bits,341,mode);
    const int n=2048;std::vector<double>x(2*n),base(2*n),frac(2*n),lo(2*n);std::vector<int32_t>y(2*n);
    for(int i=0;i<2*n;i++)x[i]=.413*std::sin(.021*i)+.231*std::cos(.0041*i);
    auto start=std::clock();std::vector<double>times;int64_t hash=0;
    for(int i=0;i<reps;++i){
        auto w=std::chrono::steady_clock::now();
        for(int j=0;j<2*n;++j){double a=std::ldexp(x[j],bits-1);base[j]=std::nearbyint(a);frac[j]=a-base[j];}
        if(ext_run(s,base.data(),frac.data(),lo.data(),y.data(),n))return 4;
        hash+=y[(37*i)%(2*n)];
        times.push_back(std::chrono::duration<double,std::micro>(std::chrono::steady_clock::now()-w).count());
    }
    double sec=double(std::clock()-start)/CLOCKS_PER_SEC;
    std::sort(times.begin(),times.end());ext_destroy(s);
    std::cout<<std::setprecision(12)<<100*sec*fs/(reps*n)<<','<<times[(reps-1)*99/100]<<','<<times[(reps-1)*999/1000]<<','<<times.back()<<','<<hash<<'\n';
}
