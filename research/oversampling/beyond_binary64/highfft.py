"""Widen the fixed FFT by one machine word for the diagnostic ~700–800 dB cells."""
from pathlib import Path
def widen(text):
    text=text.replace('U l=0,m=0,h=0;','U l=0,m=0,h=0,top=0;').replace('U c=0):l(a),m(b),h(c){}','U c=0,U d=0):l(a),m(b),h(c),top(d){}')
    text=text.replace('return {U(a),U(t),h+b.h+U(t>>64)};', 'U2 v=U2(h)+b.h+U(t>>64);return {U(a),U(t),U(v),top+b.top+U(v>>64)};')
    text=text.replace('Q(~l,~m,~h)','Q(~l,~m,~h,~top)').replace('bool neg=h>>63','bool neg=top>>63').replace('double n=double(v.h)','double n=double(v.top)*0x1p192+double(v.h)')
    text=text.replace('a.l,a.m,a.h','a.l,a.m,a.h,a.top').replace('b.l,b.m,b.h','b.l,b.m,b.h,b.top').replace('p[6]{}','p[8]{}').replace('i<3;i++','i<4;i++').replace('j<3;j++','j<4;j++').replace('p[i+3]=carry','p[i+4]=carry')
    text=text.replace('Q hi(p[3],p[4],p[5])','Q hi(p[4],p[5],p[6],p[7])').replace('a.h>>63','a.top>>63').replace('b.h>>63','b.top>>63')
    text=text.replace('(p[2]>>48)','(p[3]>>48)').replace('(hi.m>>48)|(hi.h<<16)}','(hi.m>>48)|(hi.h<<16),(hi.h>>48)|(hi.top<<16)}')
    text=text.replace('value,176','value,240').replace('u[3]{}','u[4]{}').replace('Q a(u[0],u[1],u[2])','Q a(u[0],u[1],u[2],u[3])')
    text=text.replace('limbs[3];if(fread(limbs,8,3,src)!=3)','limbs[4];if(fread(limbs,8,4,src)!=4)').replace('Q(limbs[0],limbs[1],limbs[2])','Q(limbs[0],limbs[1],limbs[2],limbs[3])').replace('Q(0,0,1ULL<<48)','Q(0,0,0,1ULL<<48)').replace('0x1p-176','0x1p-240').replace('mpfr_inits2(256','mpfr_inits2(350')
    return text
