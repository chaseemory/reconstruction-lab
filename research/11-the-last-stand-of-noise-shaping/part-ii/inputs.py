"""Hash public analytical and private FP64 inputs without publishing sample material."""
from delivered import *
def main():
    p=argparse.ArgumentParser();p.add_argument('--music');opt=p.parse_args();init_large();rows=[]
    for fs in RATES:
        for bits in (24,32):
            for name,kind,x,warm in fixtures(fs,bits,opt.music):
                tail=8192 if 'music' in kind else 0
                rows.append(dict(fs=fs,bits=bits,fixture=name,kind=kind,channels=2,frames=len(x),front_crop=warm,tail_crop=tail,word_layout='row-major little-endian FP64 stereo',source_sha256=checksum(x),measured_input_sha256=checksum(x[warm:len(x)-tail])))
    save('inputs.csv',rows)
if __name__=='__main__':main()
