"""Instantiate the prior direct outside-in stereo kernel for variable support."""
from common import *
def emit():
    code=(R/'03-one-prototype-for-2x-4x-8x-and-16x/runtime.cpp').read_text()
    code=code[:code.index('extern "C"')].replace('double* y,int n)', 'double* y,int n,int k)').replace('j < 2048','j < k/2').replace('i+4096-j','i+k-j').replace('i+2048','i+k/2')
    code+='''
extern "C" void run(int l,int k,const double*x,const double*c,double*y,int n) {
    if (l == 16) render<16>(x,c,y,n,k);
    else if (l == 8) render<8>(x,c,y,n,k);
    else if (l == 4) render<4>(x,c,y,n,k);
    else for (int i=0;i<n;i++) {
        auto sum=vdupq_n_f64(0.);
        for(int j=0;j<k/2;j++) {
            auto pair=vaddq_f64(vld1q_f64(x+2*(i+j+1)),vld1q_f64(x+2*(i+k-j)));
            sum=vfmaq_n_f64(sum,pair,c[j]);
        }
        vst1q_f64(y+4*i,vld1q_f64(x+2*(i+k/2)));
        vst1q_f64(y+4*i+2,sum);
    }
}
'''
    (T/'kernel.cpp').write_text(code)
    subprocess.run(['clang++','-std=c++20','-O3','-mcpu=apple-m1','-dynamiclib',T/'kernel.cpp','-o',T/'kernel.so'],check=True)
    subprocess.run(['clang++','-std=c++20','-O3','-mcpu=apple-m1',T/'kernel.cpp',D/'bench.cpp','-o',T/'bench'],check=True)
def lanes(compact,f):
    if f==2:return compact.copy()
    panel=np.zeros((len(compact),f));panel[:,:f//2-1]=compact[:,:-1:2]/2
    panel[:,f//2:-1]=compact[:,1:-1:2]/2;panel[:,f//2-1]=compact[:,-1]
    return panel
if __name__=='__main__':emit()
