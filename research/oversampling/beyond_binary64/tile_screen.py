"""Select the native digit panel size on the same input frames."""
from hardware7 import *
def main():
    rows=[]
    for k,b in [(1236,36.90625),(1682,50.3125),(2256,67.5625)]:
        for xb in (24,56,64,72,80,96,128):
            for mode in ('fastA','fast','fastB','fastC'):
                for rep in range(2):
                    rows.append(bench(k,b,mode+str(xb),256,80,False,rep))
        save('tile-screen.csv',rows)
if __name__=='__main__':main()
