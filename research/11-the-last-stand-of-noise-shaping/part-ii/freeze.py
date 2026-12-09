from four import *
from shelf_search import sections
from shared import order
from paths import IX,V
def main():
    one=json.loads((XI/'one-section.json').read_text())
    humps=json.loads((XI/'frozen-banks.json').read_text())
    targets=table(XI/'absolute-targets.csv')
    expected={705600:'e0ef24e3d3eea59550741b432724fd4be53294f5a5ea7bed59461ca715e805a6',768000:'cf15f277e62674fd9c6772212980266c26cf0448fc0a0662e42f00cd853135c6'}
    rows=[]
    for fs in RATES:
        for bits in (24,32):
            for name in PROFILES:
                recipe=None
                if name=='TPDF':
                    ident='flat'; s=np.empty((0,4));src='Lab IX/kernel.cpp';path=IX/'kernel.cpp'
                elif name=='Deep':
                    ident='source-absolute-330'
                    row,=[r for r in targets if (int(r['fs']),int(r['bits']),r['band'],int(r['target_dbfs']))==(fs,bits,'source',-330)]
                    recipe=[fs,int(row['order']),float(row['center_hz']),float(row['k']),float(row['depth']),0]
                    s=sections(*recipe);src='Lab XI/absolute-targets.csv';path=XI/'absolute-targets.csv'
                else:
                    gentle=name=='Gentle'; ident='one_relaxed' if gentle else 'hump2'
                    row,=[r for r in (one if gentle else humps) if r['fs']==fs and r['name']==ident]
                    s=np.array(row['sos'])
                    assert checksum(s)==row['sha256']==('3849bfd6ab8794d1ede7ce769c9150685114bf1c551969724dec41a37a0c0ede' if gentle else expected[fs])
                    path=XI/('one-section.json' if gentle else 'frozen-banks.json');src='Lab XI/'+path.name
                packed=s.copy();packed[:,:2]-=s[:,2:]
                rows.append(dict(profile=name,id=ident,source_hz=fs//16,output_hz=fs,factor=16,bits=bits,order=order(s),sections=len(s),source=src,source_sha256=digest(path),recipe=recipe,nominal=s.tolist(),packed=packed.tolist(),nominal_sha256=checksum(s),packed_sha256=checksum(packed),packed_hex=[[float(v).hex() for v in row] for row in packed]))
    state=dict(nominal_fields=['b1','b2','a1','a2'],packed_fields=['fl(b1-a1)','fl(b2-a2)','a1','a2'],direct_terms=[1,1],arithmetic='Lab IX mode 4 split FP64 stereo, ordered monic SOS error feedback, full non-subtractive TPDF',standard_sha256=digest(V/'banks/9808/L16.packed'),kernel_sha256=digest(IX/'kernel.cpp'),digest_convention='SHA-256 of contiguous little-endian binary64 words in row order',configurations=rows)
    (HERE/'implementation/banks.json').write_text(json.dumps(state,indent=2)+'\n')
if __name__=='__main__':main()
