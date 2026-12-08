"""Preserve the archived hot loop; correct the most heavily weighted inner rows in its epilogue."""
from pathlib import Path
def make(source):
    code=source[source.index('template<int L>'):source.index('extern "C"')]
    code=code.replace('template<int L>','template<int L,int Count,bool Wing>').replace('void render(','void tailrender(').replace('j < k/2','j < k/2-Count')
    old='''                vst1q_f64(pos, vaddq_f64(sums[ch][v],differences[ch][v]));
                vst1q_f64(neg, vsubq_f64(sums[ch][v],differences[ch][v]));'''
    replacement='''                V s=sums[ch][v],d=differences[ch][v],sc{},dc{};
                V high=s+d,low=s-d;
                for(int j=k/2-Count;j<k/2;++j){
                    V a=vdupq_n_f64(x[2*(i+1+j)+ch]), b=vdupq_n_f64(x[2*(i+k-j)+ch]);
                    V u=vld1q_f64(c+j*L+2*v), w=vld1q_f64(c+j*L+L/2+2*v);
                    V plus=a+b,minus=a-b;
                    if constexpr(Wing){
                        high=vfmaq_f64(vfmaq_f64(high,u,plus),w,minus);
                        low=vfmsq_f64(vfmaq_f64(low,u,plus),w,minus);
                    }else{
                        V p=u*plus,q=w*minus,ns=s+p,nd=d+q;
                        sc+=vfmaq_f64(vfmaq_f64(-p,u,plus)+errsum(s,p,ns),u,errsum(a,b,plus));
                        dc+=vfmaq_f64(vfmaq_f64(-q,w,minus)+errsum(d,q,nd),w,errsum(a,-b,minus));
                        s=ns;d=nd;
                    }
                }
                if constexpr(!Wing){
                    high=s+d;low=s-d;
                    high+=errsum(s,d,high)+(sc+dc);low+=errsum(s,-d,low)+(sc-dc);
                }
                vst1q_f64(pos,high);vst1q_f64(neg,low);'''
    assert old in code
    return code.replace(old,replacement)
