"""Parameterize two established research tools in a disposable build directory."""
from pathlib import Path
import subprocess
D=Path(__file__).resolve().parent
R=D.parent
T=Path('/tmp/contour-canonical')
T.mkdir(exist_ok=True)
def build():
    src=(R/'01-from-pre-echo-to-a-pi-filter/apple-silicon/precise.c').read_text()
    src=src.replace('argc != 4','argc != 6').replace('mpfr_set_ui(z, 324, R);','double beta=strtod(argv[4], NULL); mpfr_set_d(z,beta*beta/4,R);').replace('mpfr_set_ui(scale, 324, R);','mpfr_set_d(scale,beta*beta/4,R);')
    src=src.replace('mpfr_t angle','double *tail=calloc(length,sizeof(double)); FILE *tf=fopen(argv[5],"wb"); if(!tail||!tf)return 1;\n  mpfr_t angle')
    marker='h[index] = h[length - 1 - index] = mpfr_get_d(phase[p], R);'
    src=src.replace(marker,marker+'\n      mpfr_sub_d(value,phase[p],h[index],R); tail[index]=tail[length-1-index]=mpfr_get_d(value,R);')
    src=src.replace('return fclose(raw)', 'if(fwrite(tail,8,length,tf)!=length || fclose(tf))return 1; return fclose(raw)')
    (T/'gen.c').write_text(src)
    src=(R/'02-what-a-million-taps-bought/ddgrid.cpp').read_text().replace('argc!=4','argc!=5').replace('n=16*k+1','factor=std::stoul(argv[4]), n=factor*k+1').replace('=h[i]/16','=h[i]/factor').replace('i<=m/32','i<=m/(2*factor)')
    src=src.replace('m<16*(n-1)','m<64*(n-1)')
    (T/'grid.cpp').write_text(src)
    flags=['-O3','-I/opt/homebrew/include','-L/opt/homebrew/lib','-lmpfr']
    subprocess.run(['cc',T/'gen.c',*flags,'-o',T/'gen'],check=True)
    subprocess.run(['clang++','-std=c++20','-ffp-contract=off',T/'grid.cpp',*flags,'-o',T/'grid'],check=True)
if __name__=='__main__':build()
