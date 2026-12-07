"""Independent production-byte, packed-response, polyphase DC and copy audits."""
from transients import *
from derive import derive
from deployment_search import effective_delta
from scipy import fft
def run():
    rows=[];mismatches=0
    for f,choices in candidates().items():
      for b in sorted(set(choices.values())):
        h=taps(b,f);key=name(f,b);m=len(h)//2
        # Phase decomposition / reconstruction of the complete dense prototype.
        joined=np.empty_like(h)
        for p in range(f):joined[p::f]=h[p::f]
        assert joined.tobytes()==h.tobytes()
        master=taps(b,16).tobytes();raw,packed=derive(master,f)
        assert raw==(B/(key+'-bespoke.f64')).read_bytes()
        assert packed==(T/(key+'-rounded.packed')).read_bytes()
        for mode in ['direct','rounded']:
            d=np.load(T/(key+'-'+mode+'-delta.npy'))
            if mode=='rounded':assert np.array_equal(d,effective_delta(h,f))
            v=np.fromfile(gridfile(f,b),'<f8');M=(len(v)-1)*2;ny=M//(2*f);g=736
            z=np.zeros(M);z[:len(d)]=d/f
            v+=fft.rfft(np.roll(z,-m)).real
            # For each signed global grid extremum refine with independent MPFR plus dyadic packing delta.
            fn=lambda x,t:ev(h,len(h),f,x,t)+ev(d,len(d),f,x,0)
            extremes=[]
            for left,right,target in [(0,ny-g,1),(ny+g,M//2,0)]:
                for sign in [1,-1]:
                    j=left+np.argmax(sign*v[left:right+1])
                    err=abs(fn(j/M,target)-v[j])
                    assert err<1e-29,(key,mode,j,err)
                    a=max(j-1,left)/M;u=min(j+1,right)/M
                    x=optimize.minimize_scalar(lambda x:-sign*fn(x,target),bounds=(a,u),method='bounded',options={'xatol':1e-16}).x
                    extremes.append(sign*max(sign*fn(t,target) for t in [a,x,u,j/M]))
            phases=[math.fsum([*h[p::f],*d[p::f],-1]) for p in range(f)]
            dc=math.fsum(phases)/f
            x=np.array([0.,-0.,1.,-1.,2**-1022,-2**-1022]*8)
            y=render(f,b,mode,x);bad=np.count_nonzero(y[::f].view('u8')!=x.view('u8'))
            assert bad==0
            rows.append(dict(key=key,mode=mode,dc_mean_error=dc,dc_gain_minus_factor=f*dc,max_branch_dc=max(map(abs,phases)),phase_dc_errors=json.dumps(phases),
              impulse_center=h[m],delay_source=m/f,copy_bits_tested=len(x),copy_mismatches=bad,pass_max_refined=extremes[0],pass_min_refined=extremes[1],ripple_pp_refined=extremes[0]-extremes[1],stop_pos_refined=extremes[2],stop_neg_refined=extremes[3]))
    table('packed-audit',rows)
if __name__=='__main__':run()
