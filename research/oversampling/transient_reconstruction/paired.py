from experiment import *
def main():
    tab=Table('paired.csv',['shape','band','shift_256','kernel','peak_difference','rms_difference','different_channel_samples','all_samples'])
    for b in BANDS:
      for shape in SHAPES:
        s=Signal(shape,b);H,Q=s.grid(s.L*256,0)
        offs=[0,8,16,44,96,128,179,240]
        if b==23500 and shape in ['pulse','asymmetric','pair','edge-rich']:offs=sorted(set(offs)|set(range(0,256,2)))
        for off in offs:
            x=H[(np.arange(s.L)*256-off)%len(H)]
            for kernel in ['wings','neon']:
                u=render(4096,x,kernel);v=render(65536,x,kernel);e=v-u
                tab.row(dict(shape=shape,band=b,shift_256=off,kernel=kernel,peak_difference=max(abs(e)),rms_difference=np.sqrt(np.mean(e*e)),different_channel_samples=np.count_nonzero(u!=v),all_samples=len(u)))
if __name__=='__main__':main()
