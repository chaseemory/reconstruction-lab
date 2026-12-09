"""Losslessly pack each native result shard. No quantization of timestamps or residuals."""
import argparse, io, os, tempfile, zipfile, json
from compression import zstd
import numpy as np
from paths import D
def shuffled(a):
    a=np.ascontiguousarray(a)
    return a.view('u1').reshape(-1,a.itemsize).T.copy()
def predict(w,k,decoding=False):
    # XOR the total against the larger component to compress near-identical mantissas.
    q=w[:,0].copy();s=k[:,2]==0
    base=np.zeros((256,2,10,w.shape[2]))
    base[k[s,0],k[s,1]//8-3,k[s,4]]=w[s,1]
    ref=base[k[:,0],k[:,1]//8-3,k[:,4]]
    pred=np.where((q[:,0]>=ref[:,0])[:,None],q,ref)
    pred[s]=0
    w[:,1].view('u8')[:]^=pred.view('u8')
def write_case(src,target):
    with np.load(src) as f:data={k:f[k] for k in f.files}
    w=data['wave'];k=data['keys'];t=data['timing']
    predict(w,k);t[:,:,1].view('u8')[:]^=t[:,:,0].view('u8')
    descriptions={};out=io.BytesIO()
    for key,a in data.items():
        b=shuffled(a.T);out.write(b.tobytes());descriptions[key]=[a.shape,a.dtype.str]
    meta=json.dumps(descriptions).encode()
    payload=len(meta).to_bytes(4,'little')+meta+out.getvalue()
    target.parent.mkdir(exist_ok=True,parents=True)
    temp=target.with_suffix('.pending');temp.write_bytes(zstd.compress(payload,7));temp.replace(target)
    restored=read_case(target)
    with np.load(src) as first:
        assert all(np.ascontiguousarray(first[k]).tobytes()==np.ascontiguousarray(restored[k]).tobytes() for k in first)
def read_case(p):
    buf=memoryview(zstd.decompress(p.read_bytes()));n=int.from_bytes(buf[:4],'little')
    meta=json.loads(bytes(buf[4:4+n]));i=4+n;data={}
    for key,(shape,fmt) in meta.items():
        dtype=np.dtype(fmt);count=int(np.prod(shape));length=count*dtype.itemsize
        arr=np.frombuffer(buf[i:i+length],'u1').reshape(dtype.itemsize,count).T.copy().reshape(-1).view(dtype)
        data[key]=arr.reshape(tuple(reversed(shape))).T.copy();i+=length
    assert i==len(buf)
    predict(data['wave'],data['keys'],True);t=data['timing'];t[:,:,1].view('u8')[:]^=t[:,:,0].view('u8')
    return data
def main():
    parser=argparse.ArgumentParser();parser.add_argument('mode',choices=['pack','unpack']);a=parser.parse_args()
    for group in ('cases','protected'):
        raw=D/group;archive=D/'records'/group
        if a.mode=='pack':
            for src in sorted(raw.glob('*.npz')):
                dest=archive/(src.stem+'.zst')
                if not dest.exists() or dest.stat().st_mtime<src.stat().st_mtime:write_case(src,dest)
        else:
            raw.mkdir(exist_ok=True)
            for src in sorted(archive.glob('*.zst')):np.savez_compressed(raw/(src.stem+'.npz'),**read_case(src))
if __name__=='__main__':main()
