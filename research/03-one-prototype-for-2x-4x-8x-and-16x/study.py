"""Fixed-support, equal-bandwidth beta sweep and high precision response metrics."""
from build import D,R,T
import csv,math,subprocess,sys,json
import numpy as np
from scipy import optimize,signal
sys.path.insert(0,str(R/'02-what-a-million-taps-bought'))
from tightbands import bound
sys.path.insert(0,str(R/'01-from-pre-echo-to-a-pi-filter/filter-design'))
from validate import ev
F=(2,4,8,16)
K=4096
BETAS=(34,34.5,35,35.25,35.5,35.75,35.875,35.9375,35.96875,36,36.015625,36.03125,36.046875,36.0625,36.09375,36.125,36.25,36.5,37,38)
B=D/'banks'
def table(name,rows):
    with (D/(name+'.csv')).open('w') as out:
        w=csv.DictWriter(out,rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
def stem(beta):return f'B{float(beta):.10g}'
def master(beta):
    prefix=T/stem(beta)
    subprocess.run([T/'gen',str(K),str(prefix)+'.raw',str(prefix)+'.pack',str(beta),str(prefix)+'.tail'],check=True)
def taps(beta,f,tail=False):
    return np.fromfile(str(T/stem(beta))+('.tail' if tail else '.raw'),'<f8')[::16//f].copy()
def response(h,f,key):
    path=T/(key+'.h');h.tofile(path);out=T/(key+'.grid')
    subprocess.run([T/'grid',str((len(h)-1)//f),path,out,str(f)],check=True)
    return np.fromfile(out,'<f8')
def enclosed(v,h,f,M):
    norm=math.fsum(abs(h))/f
    return bound(v,norm,np.pi*(len(h)-1)/M,256*np.finfo(float).eps**2*(np.log2(M)+1)*norm+1e-32)
def ref_extreme(h,f,e,start,stop,target,sign,M):
    section=sign*e[start:stop+1];j=start+int(np.argmax(section))
    a,b=max(start,j-1)/M,min(stop,j+1)/M
    point=optimize.minimize_scalar(lambda x:-sign*ev(h,len(h),f,x,target),bounds=(a,b),method='bounded',options={'xatol':1e-16}).x
    return max([(sign*ev(h,len(h),f,x,target),x*f) for x in [a,b,point,j/M]])
def spectrum(h,f,e,guard,refine=False):
    M=(len(e)-1)*2;ny=M//(2*f);g=math.floor(guard*M/(len(h)-1))
    pb,sb=e[:ny-g+1],e[ny+g:];ap=enclosed(pb,h,f,M);ast=enclosed(sb,h,f,M)
    fold=abs((np.arange(len(e))+ny)%(2*ny)-ny);image=(np.arange(len(e))>ny)&(fold<=ny-g)
    lobes=signal.find_peaks(pb)[0];seps=np.diff(lobes)*48000*f/M
    r=dict(guard=guard,pass_fraction=1-2*guard/K,pass_bound=ap,stop_bound=ast,stop_db=-20*np.log10(ast),pass_grid=max(abs(pb)),ripple_pp_grid=np.ptp(pb),stop_grid=max(abs(sb)),pass_input_image_grid=max(abs(e[image])),stop_energy_norm=np.trapezoid(sb**2,dx=1/M),peak_spacing_median_hz=np.median(seps),ripple_peak_count=len(lobes))
    if refine:
        for name,left,right,t,sign in [('pass_pos',0,ny-g,1,1),('pass_neg',0,ny-g,1,-1),('stop_pos',ny+g,M//2,0,1),('stop_neg',ny+g,M//2,0,-1)]:
            mag,freq=ref_extreme(h,f,e,left,right,t,sign,M);r[name]=sign*mag;r[name+'_input_cycles']=freq
        r['dc_mean_error']=ev(h,len(h),f,0,1)
    return r
def scan():
    rows=[]
    for beta in BETAS:
        master(beta)
        for f in F:
            h=taps(beta,f);e=response(h,f,stem(beta)+f'-{f}')
            for guard in [11.5,20]:
                rows.append(dict(beta=beta,factor=f,**spectrum(h,f,e,guard)))
        table('sweep',rows)
    winners={str(f):min([r for r in rows if r['factor']==f and r['guard']==11.5],key=lambda r:(r['pass_bound'],r['stop_bound']))['beta'] for f in F}
    (D/'winners.json').write_text(json.dumps(winners,indent=2)+'\n')
if __name__=='__main__':scan()
