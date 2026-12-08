from banks import *
def main():
    out=[]
    for prof,(k,b,cut) in {**vi.PROFILES, 'mixed-400':(1490,44.5625,.9809),'fixed-450':(1682,50.3125,.9809),'fixed-600':(2256,67.5625,.9809)}.items():
        for f in (2,4,8,16):
            for a,c in ((16,64),(24,64),(32,64),(56,64),(64,64),(64,88),(66,76),(66,88),(72,72),(64,96),(64,128),(80,80),(96,96),(128,128)):
                h=coeff(k,b,f,'fixed',c)
                unit=1<<(S-c+1);q=[int(v)//unit for v in h]
                # Phase zero is a separate exact copy, so unity needn't fit a signed fractional coefficient.
                l1=max(sum(abs(q[i]) for i in range(p,len(q),f)) for p in range(1,f))
                half=k//2;packed_peak=0;branch=merge=product=0
                for p in range(1,f//2+1):
                    pairs=[(q[j*f+p],q[(j+1)*f-p]) for j in range(half)]
                    u=[(l+r)//2 for l,r in pairs];w=[(r-l)//2 for l,r in pairs]
                    packed_peak=max(packed_peak,max(map(abs,u)),max(map(abs,w)))
                    branch=max(branch,max(sum(map(abs,u)),sum(map(abs,w)))<<a)
                    product=max(product,packed_peak<<a)
                    merge=max(merge,l1<<(a-1))
                out.append(dict(profile=prof,k=k,f=f,input_bits=a,coefficient_bits=c,active_coeff_max=max(abs(v) for i,v in enumerate(q) if i%f)/2**(c-1),packed_abs_max=packed_peak/2**(c-1),l1_max=l1/2**(c-1),pair_bits=a+1,product_bits=product.bit_length()+1,branch_bits=branch.bit_length()+1,output_acc_bits=merge.bit_length()+1,safe_bits=max(merge,branch).bit_length()+1))
    save('integer-bounds.csv',out)
if __name__=='__main__':main()
