"""Fresh native replay of all one-section chips on matched archived feature observations."""
from base import *
from gauntlet_xi import runner,banks
from fixtures import init_large
import tempfile
def main():
    init_large();runner.candidates=lambda fs,b: banks(fs,False,2);case=('background',5000,768000,[160])
    for g in ('full','protected'):
        p=D/'observations'/g/'single-section'/'0'/'background-5000-768000.npz'
        with tempfile.TemporaryDirectory() as tmp:
            runner.arrays(case,protected=g=='protected',directory=Path(tmp))
            with np.load(Path(tmp)/p.name) as n,np.load(p) as old:
                lookup={tuple(k):i for i,k in enumerate(old['keys'])};indices=[lookup[tuple(k)] for k in n['keys']]
                for f in ('timing','wave','faults_clips'):np.testing.assert_allclose(n[f],old[f][indices],rtol=4e-13,atol=1e-85,equal_nan=True)
                print(g,len(indices),'observations reproduced')
if __name__=='__main__':main()
