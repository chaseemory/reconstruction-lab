"""Wholly in-band reconstruction, including the archived 141-case cohort."""
from run import *
def one(case):
    if not getattr(one,'ready',False):init_large();one.ready=True
    arrays(case,protected=True)
if __name__=='__main__':
    tasks=[]
    for (sh,b),offs in jobs().items():
        chosen=sorted(o for o in offs if is_history(sh,b,o) or sh.startswith('hold') or o==44)
        for fs in (705600,768000):tasks.append((sh,b,fs,chosen))
    tasks.sort(key=lambda z:(z[0]=='exact-edge',len(z[3])))
    with ProcessPoolExecutor(int(os.getenv('X_WORKERS','3'))) as pool:list(pool.map(one,tasks,chunksize=1))
