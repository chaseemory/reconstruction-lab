"""Export raw/compact subsets for the selected operating points and portable benchmark."""
from kernel import *
from reference import mp
import json,math,hashlib,shutil
def profiles():
    data=read('frontier')
    out=[]
    for label,band in zip(('minimum','general','wide'),(BANDS[0],.95,.98)):
        r=next(r for r in data if float(r['band'])==band and int(r['target'])==320)
        out.append((label,band,int(r['k']),float(r['beta']),float(r['shape'])))
    return out+[('guarded',BANDS[0],256,36.6875,0.),('reference',1-23/4096,4096,36.,0.)]
def export():
    packdir=T/'hardware';packdir.mkdir(exist_ok=True)
    for name in ['bench.cpp','hardware.py','streaming.py']:shutil.copyfile(D/name,packdir/name)
    shutil.copyfile(T/'kernel.cpp',packdir/'kernel.cpp');shutil.copy2(T/'bench',packdir/'bench')
    rows=[];sha=[];BANK.mkdir(exist_ok=True)
    for label,band,k,b,a in profiles():
        data=design(k,b,a);m=8*k
        assert data[0][m]==1 and np.count_nonzero(data[0][::16])==1
        assert np.array_equal(data[0].view('u8'),data[0][::-1].view('u8'))
        # Compare shared positions and every folded word against independent high-precision
        # arithmetic on the saved 224-bit prototype's two limbs.
        for f in FACTORS:
            h,q,hi,lo,c=subsets(data,f)
            assert np.array_equal(h.view('u8'),data[0][::16//f].view('u8'))
            for p in range(1,f//2):
                for j in range(k//2):
                    i=j*f+f-p;ii=j*f+p
                    u=mp.mpf(float(h[i]))+float(q[i]);v=mp.mpf(float(h[ii]))+float(q[ii])
                    assert float(u+v)==c[j,2*p-2] and float(u-v)==c[j,2*p-1]
            # Independent analytical samples include endpoints, near center and all phases.
            sinc=lambda j:mp.sincpi(mp.mpf(j)/f) if j%f else mp.mpf(j==0)
            for j in [0,1,k*f//2,*range(k*f//2-f,k*f//2),*range(1,min(2*f,k*f//2))]:
                x=mp.mpf(j)/(k*f//2);v=sinc(j)*(1+a*x*x)*mp.besseli(0,b*mp.sqrt(1-x*x))/mp.besseli(0,b)
                assert h[k*f//2-j]==float(v)
            dc=[math.fsum([*hi[p::f],*lo[p::f],-1]) for p in range(f)]
            for suffix,values in [('f64',h),('packed',c)]:
                if label!='reference':
                    path=BANK/f'{label}-L{f}.{suffix}';values.tofile(path)
                    sha.append(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  banks/{path.name}')
                else:
                    path=R/'03-one-prototype-for-2x-4x-8x-and-16x/banks'/f'L{f}-B36-{"derived.f64" if suffix=="f64" else "direct.packed"}'
                    assert values.tobytes()==path.read_bytes()
            lanes(c,f).tofile(packdir/f'{k}-{f}.lanes')
            rows.append(dict(profile=label,k=k,beta=b,shape=a,band=band,factor=f,n=f*k+1,branch_taps=k,delay_frames=k//2,dc_gain_error=math.fsum(dc)/f,max_phase_dc_error=max(map(abs,dc)),products_input_stereo=k*(f-1),compact_bytes=c.nbytes,lane_bytes=lanes(c,f).nbytes,history_stereo_bytes=16*k))
    table('structure',rows)
    (D/'banks.sha256').write_text('\n'.join(sha)+'\n')
    (packdir/'profiles.json').write_text(json.dumps({p[0]:p[2] for p in profiles()}))
if __name__=='__main__':export()
