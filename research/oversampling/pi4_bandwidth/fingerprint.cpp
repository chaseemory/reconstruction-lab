// Stream the actual interleaved FP64 output to stdout for the cross-host digest.
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <vector>
extern "C" void run(int,int,const double*,const double*,double*,int);
int main(int argc,char**argv){
    if(argc!=5)return 2;
    int k=std::atoi(argv[1]), frames=std::atoi(argv[2]);
    std::vector<double> history(2*(k+frames)),panel(8*k),out(frames*32);
    std::ifstream x(argv[3],std::ios::binary), c(argv[4],std::ios::binary);
    if(!x.read(reinterpret_cast<char*>(history.data()),history.size()*8) ||
       !c.read(reinterpret_cast<char*>(panel.data()),panel.size()*8))return 3;
    run(16,k,history.data(),panel.data(),out.data(),frames);
    return std::fwrite(out.data(),8,out.size(),stdout)==out.size()?0:4;
}
