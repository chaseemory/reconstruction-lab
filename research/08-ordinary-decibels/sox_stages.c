#include <sox.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
extern double *lsx_make_lpf(int,double,double,double,double,sox_bool);
struct stage {int n,dc;double fc,beta,rho,scale;};
static struct stage measured[2];
static int count=0;
static void logger(unsigned level,const char *file,const char *fmt,va_list ap) {
    if(strstr(fmt,"make_lpf(n=") && count<2){
        struct stage *s=&measured[count++];
        s->n=va_arg(ap,int);s->fc=va_arg(ap,double);s->beta=va_arg(ap,double);
        s->rho=va_arg(ap,double);s->dc=va_arg(ap,int);s->scale=va_arg(ap,double);
    }
}
int main(void){
    sox_init();sox_globals.verbosity=6;sox_globals.output_message_handler=logger;
    sox_effect_t *e=sox_create_effect(sox_find_effect("rate"));
    char *args[]={"-v","-L","-b","95","768000"};
    if(sox_effect_options(e,5,args))return 1;
    e->in_signal.rate=48000;e->in_signal.channels=1;e->in_signal.precision=32;
    e->out_signal=e->in_signal;e->out_signal.rate=768000;e->flows=1;
    if(e->handler.start(e)||count!=2)return 2;
    for(int i=0;i<2;i++){
        struct stage s=measured[i];double *h=lsx_make_lpf(s.n,s.fc,s.beta,s.rho,s.scale,s.dc);
        fprintf(stderr,"%d %.17g %.17g %.17g\n",s.n,s.fc,s.beta,s.rho);
        fwrite(h,sizeof(double),s.n,stdout);free(h);
    }
    e->handler.stop(e);free(e->priv);free(e);sox_quit();return 0;
}
