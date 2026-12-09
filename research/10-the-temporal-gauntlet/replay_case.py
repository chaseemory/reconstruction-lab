"""Fresh native replay compared with losslessly archived measurements."""
from tempfile import TemporaryDirectory
from pathlib import Path
import numpy as np
from archive import read_case
from run import arrays, init_large, D


def main():
    init_large()
    case = ('background',5000,768000,[160])
    for protected in (False, True):
        group = 'protected' if protected else 'cases'
        name = 'background-5000-768000'
        source = read_case(D/'records'/group/(name+'.zst'))
        with TemporaryDirectory() as tmp:
            arrays(case, protected=protected, directory=Path(tmp))
            with np.load(Path(tmp)/(name+'.npz')) as result:
                keys = source['keys']
                indices = {tuple(v):i for i,v in enumerate(keys)}
                index = [indices[tuple(v)] for v in result['keys']]
                for field in ('wave','timing','faults_clips'):
                    observed = result[field]
                    expected = source[field][index]
                    assert np.array_equal(np.isnan(observed), np.isnan(expected)), (group,field)
                    np.testing.assert_allclose(observed,expected,rtol=3e-13,atol=1e-85,equal_nan=True)
                print(group, len(index), 'native observations reproduced')
if __name__=='__main__':
    main()
