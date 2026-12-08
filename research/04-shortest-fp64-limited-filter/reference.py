"""Load the existing timing, oracle and enclosure implementations against this build."""
from common import *
try: import mpmath as mp
except ImportError:
    sys.path.append('/opt/homebrew/lib/python3.10/site-packages')
    import mpmath as mp
sys.path.insert(0,str(R/'02-what-a-million-taps-bought'))
import setup
setup.CACHE=T
import lab
from tightbands import bound
oracle=ct.CDLL(str(T/'response.so')).error_at
oracle.argtypes=[A,ct.c_size_t,ct.c_int,ct.c_double,ct.c_int]
oracle.restype=ct.c_double
