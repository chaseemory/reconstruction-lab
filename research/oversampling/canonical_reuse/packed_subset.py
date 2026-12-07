"""All lower packed banks are literal column subsets at equal support."""
from summary import *
from derive import derive,select_packed
def run():
    rows=[]
    for beta in [36,36.03125,36.125]:
        raw=(B/(name(16,beta)+'-derived.f64')).read_bytes()
        direct=(B/(name(16,beta)+'-direct.packed')).read_bytes()
        for f in F:
            h,ordinary=derive(raw,f)
            ordinary_master=(B/(name(16,beta)+'-rounded.packed')).read_bytes()
            assert select_packed(ordinary_master,f)==ordinary
            for mode,file in [('rounded',ordinary),('direct',select_packed(direct,f))]:
                target=(B/(name(f,beta)+'-'+mode+'.packed')).read_bytes()
                assert file==target
                archived=''
                if f==4 and beta==36 and mode=='direct':
                    production=(R.parent.parent/'crates/contour-dsp/src/oversampling/kaiser36.bin').read_bytes()
                    assert production==file
                    archived=sha256(production).hexdigest()
                rows.append(dict(factor=f,beta=beta,mode=mode,bytes=len(file),mismatches=0,sha256=sha256(file).hexdigest(),production_sha256=archived))
    table('packed-subsets',rows)
if __name__=='__main__':run()
