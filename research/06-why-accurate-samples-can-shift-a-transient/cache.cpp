#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <cstdio>
#include <vector>
extern "C" void variant(int,int,int,const double*,const double*,double*,int);
int main(){
    const int k=1236,L=16,words=k*8;
    std::vector<double> panels(words*128),x(2*(k+256)),y(2*L*256);
    std::ifstream in("standard.lanes",std::ios::binary);if(!in.read((char*)panels.data(),words*8))return 1;
    for(int b=1;b<128;++b)std::copy_n(panels.data(),words,panels.data()+b*words);
    for(size_t i=0;i<x.size();++i)x[i]=std::sin(.27*i);
    puts("method_index,rep,block,panels,bytes,ns_per_stereo_frame,checksum");
    for(int rep=0;rep<3;++rep)for(int m:{0,15,11})for(int block:{1,256})for(int banks:{1,8,128}){
        int calls=std::max(256,16384/block);
        for(int i=0;i<128;++i)variant(m,L,k,x.data(),panels.data()+i%banks*words,y.data(),block);
        auto t=std::chrono::steady_clock::now();double sum=0;
        for(int i=0;i<calls;++i){variant(m,L,k,x.data(),panels.data()+i%banks*words,y.data(),block);sum+=y[(i*7)%(32*block)];}
        auto dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
        printf("%d,%d,%d,%d,%d,%.4f,%.15g\n",m,rep,block,banks,words*banks*8,1e9*dt/(calls*block),sum);
    }
}
