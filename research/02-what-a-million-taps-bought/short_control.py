"""Practical lower-rejection control at a shared 21.375 kHz pass edge."""
from experiment import *
from tightbands import bound
from pathlib import Path
import subprocess,json
def run():
    k=64;n=16*k+1;guard=3.5;beta=10
    sys.path.insert(0,str(D.parent/'01-from-pre-echo-to-a-pi-filter/filter-design'))
    from generate import generate
    exact=generate(n,16,beta);h=np.array(exact,float);t=np.array([float(z-mp.mpf(v)) for z,v in zip(exact,h)])
    pack=np.zeros((k//2,16));mid=8*k
    for p in range(1,8):
        a=exact[16-p:mid:16];b=exact[p:mid:16]
        pack[:,p-1]=[float((u+v)/2) for u,v in zip(a,b)]
        pack[:,p+7]=[float((u-v)/2) for u,v in zip(a,b)]
    pack[:,7]=h[8:mid:16]
    for ext,a in [('f64',h),('tail',t),('bank',pack)]:a.tofile(CACHE/f'k{k}.{ext}')
    file=CACHE/'control-grid.bin';subprocess.run([CACHE/'ddgrid',str(k),CACHE/'k64.f64',file],check=True)
    a=np.fromfile(file,'<f8');M=2*(len(a)-1);ny=M//32;g=int(guard*M/(n-1));norm=math.fsum(abs(h))/16
    allow=256*np.finfo(float).eps**2*(math.log2(M)+1)*norm+1e-32
    pb=bound(a[:ny-g+1],norm,np.pi*(n-1)/M,allow);sb=bound(a[ny+g:],norm,np.pi*(n-1)/M,allow)
    (D/'short-spec.json').write_text(json.dumps(dict(k=k,taps=n,beta=beta,guard=guard,pass_hz=24000-guard*SR/k,stop_hz=24000+guard*SR/k,pass_abs_bound=pb,stop_abs_bound=sb,stop_at_least_db=-20*np.log10(sb)),indent=2)+'\n')
    out=Table('short-control.csv',ID+MET+TIMES)
    for B in BANDS:
      for shape in ['pulse','asymmetric','edge-rich']:
        s=Signal(shape,B);features=s.features()
        for off in [0,44,128]:
            hi,lo=s.grid(1536,off)
            for kernel in ['wings','neon']:
                y=render(k,hi[::16],kernel);v=detail(s,features,kernel,k,off,hi,lo,y)
                v['eligible']=int(B<=24000-(guard+1)*SR/k);v['margin_hz']=24000-guard*SR/k-B;out.row(v)
if __name__=='__main__':run()
