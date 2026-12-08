"""Parameterize the archived MPFR tap/pack generator and double-double FFT."""
from common import *
import platform
def edit(src,a,b):
    assert src.count(a)==1,a
    return src.replace(a,b)
def build():
    flags=['-O3','-I/opt/homebrew/include','-L/opt/homebrew/lib','-lmpfr']
    src=(R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c').read_text()
    src=edit(src,'argc != 4','argc != 7')
    src=src.replace('mpfr_set_ui(z, 324, R);','double beta=strtod(argv[4],NULL), shape=strtod(argv[6],NULL); mpfr_set_d(z,beta,R); mpfr_sqr(z,z,R); mpfr_div_ui(z,z,4,R);')
    src=edit(src,'mpfr_set_ui(scale, 324, R);','mpfr_set(scale,z,R);')
    src=edit(src,'  mpfr_t angle','  double *tail=calloc(length,sizeof(double)); FILE *tf=fopen(argv[5],"wb"); if(!tail||!tf)return 1;\n  mpfr_t angle')
    src=edit(src,'      h[index] =','''      if(shape!=0) {
        mpfr_set_ui(value,t,R); mpfr_div_ui(value,value,mid,R); mpfr_sqr(value,value,R);
        mpfr_mul_d(value,value,shape,R); mpfr_add_ui(value,value,1,R);
        mpfr_mul(phase[p],phase[p],value,R);
      }
      h[index] =''')
    src=edit(src,'    }\n    for (int p = 1; p < 8;', '''      mpfr_sub_d(value,phase[p],h[index],R);
      tail[index]=tail[length-1-index]=mpfr_get_d(value,R);
    }
    for (int p = 1; p < 8;''')
    src=edit(src,'  return fclose(raw)', '  if(fwrite(tail,8,length,tf)!=length || fclose(tf))return 1; return fclose(raw)')
    (T/'gen.c').write_text(src)
    subprocess.run(['cc',T/'gen.c',*flags,'-o',T/'gen'],check=True)
    src=(R/'02-what-a-million-taps-bought/ddgrid.cpp').read_text()
    start=src.index('int main(');end=src.index(' mpfr_t t,c,')
    src=src[:start]+'''extern "C" void grid(const double* h,const double* low,int n,int factor,int m,double*out){
 std::vector<Z>a(m); static std::vector<Z>w;
 for(int i=0;i<n;i++)a[(m+i-n/2)%m].r={h[i]/factor,low[i]/factor};
 if((int)w.size()!=m/2){ w.resize(m/2);
'''+src[end:]
    src=edit(src,' for(size_t i=1,j=0;', ' mpfr_clears(t,c,s,x,y,u,v,(mpfr_ptr)0); }\n for(size_t i=1,j=0;')
    src=src[:src.index(' FILE *out=')]+''' for(int i=0;i<=m/2;i++){DD v=a[i].r;if(i<=m/(2*factor))v=add(v,{-1.,0.});out[i]=v.a+v.b;}
}
'''
    # Cache roots per grid size for the mixed factor search.
    src=src.replace('static std::vector<Z>w;', 'static std::map<int,std::vector<Z>> roots; auto &w=roots[m];')
    (T/'grid.cpp').write_text('#include <map>\n'+src)
    subprocess.run(['clang++','-std=c++20','-ffp-contract=off','-dynamiclib',T/'grid.cpp',*flags,'-o',T/'grid.so'],check=True)
    # Compile oracle for independent spot checks and the native periodic reference.
    subprocess.run(['cc','-dynamiclib',R/'01-from-pre-echo-to-a-pi-filter/filter-design/response.c',*flags,'-o',T/'response.so'],check=True)
    subprocess.run(['clang++','-std=c++20','-mcpu=apple-m1','-dynamiclib',R/'02-what-a-million-taps-bought/native.cpp','-framework','Accelerate',*flags,'-o',T/'native.so'],check=True)
if __name__=='__main__':build()
