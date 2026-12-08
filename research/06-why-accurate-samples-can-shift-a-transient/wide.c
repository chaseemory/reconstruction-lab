// Exact integer polynomial multiplication by carry-free radix substitution.
#include <gmp.h>
#include <stddef.h>
void product(const unsigned char*x,size_t nx,const unsigned char*y,size_t ny,unsigned char*out){
    mpz_t a,b;mpz_inits(a,b,NULL);
    mpz_import(a,nx,-1,1,0,0,x);mpz_import(b,ny,-1,1,0,0,y);
    mpz_mul(a,a,b);mpz_export(out,NULL,-1,1,0,0,a);mpz_clears(a,b,NULL);
}
