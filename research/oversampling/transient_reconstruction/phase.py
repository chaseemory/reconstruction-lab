from experiment import *
def run():
    tab=Table('phase.csv.gz',['shape','band','shift_256','phase','k','kernel','max_abs','rms'])
    for name in ['pulse','asymmetric','pair','edge-rich']:
        s=Signal(name,23500);H,Q=s.grid(96*256,0)
        for off in range(0,256,2):
            ix=(np.arange(1536)*16-off)%len(H);h,l=H[ix],Q[ix]
            for k in [4096,65536]:
                for kernel in ['wings','neon']:
                    y=render(k,h[::16],kernel);e=((y-h)-l).reshape(-1,16)
                    for p,(mx,rm) in enumerate(zip(np.max(abs(e),axis=0),np.sqrt(np.mean(e*e,axis=0)))):
                        tab.row(dict(shape=name,band=23500,shift_256=off,phase=p,k=k,kernel=kernel,max_abs=mx,rms=rm))
if __name__=='__main__':run()
