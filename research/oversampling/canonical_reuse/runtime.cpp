// Specialize the existing M1 outside-in phase-lane loop to two or four vectors.
// Its packed phase pairs use half-sums and half-differences, exact binary shifts
// of the deployment representation. The half phase uses its original tap.
#include <arm_neon.h>
#include <cstddef>
template<int L>
static void render(const double* x,const double* c,double* y,int n){
    using V=float64x2_t;
    for (int i = 0; i < n; ++i) {
        V sums[2][L/4]{}, differences[2][L/4]{};
        for (int j = 0; j < 2048; ++j) {
            const double* row = c + j*L;
            for (int ch = 0; ch < 2; ++ch) {
                double a = x[2*(i+1+j)+ch], b = x[2*(i+4096-j)+ch];
                for (int v = 0; v < L/4; ++v) {
                    sums[ch][v] = vfmaq_n_f64(sums[ch][v], vld1q_f64(row+2*v), a+b);
                    differences[ch][v] = vfmaq_n_f64(differences[ch][v], vld1q_f64(row+L/2+2*v), a-b);
                }
            }
        }
        for (int ch = 0; ch < 2; ++ch) {
            y[2*i*L+ch] = x[2*(i+2048)+ch];
            for (int v = 0; v < L/4; ++v) {
                double pos[2], neg[2];
                vst1q_f64(pos, vaddq_f64(sums[ch][v],differences[ch][v]));
                vst1q_f64(neg, vsubq_f64(sums[ch][v],differences[ch][v]));
                for (int lane = 0; lane < 2; ++lane) {
                    int p = 2*v+lane+1;
                    y[2*(i*L+p)+ch] = pos[lane];
                    if (p < L/2) y[2*(i*L+L-p)+ch] = neg[lane];
                }
            }
        }
    }
}
extern "C" void contour_high(int l,const double*x,const double*c,double*y,int n){
    if(l==8)render<8>(x,c,y,n);else render<16>(x,c,y,n);
}
