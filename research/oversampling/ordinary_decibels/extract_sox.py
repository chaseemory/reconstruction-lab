"""Recover both pre-rounding stage banks from the installed SoX static library."""
from filters import *
def main():
    prefix=Path(subprocess.check_output(['brew','--prefix','sox'],text=True).strip())
    dylib=prefix/'lib/libsox.dylib'
    deps=[s.strip().split(' (')[0] for s in subprocess.check_output(['otool','-L',dylib],text=True).splitlines()[2:]]
    deps=[s for s in deps if s.startswith('/opt/')]+['-lz','-framework','CoreAudio']
    subprocess.run(['cc','-O2','-I'+str(prefix/'include'),D/'sox_stages.c',prefix/'lib/libsox.a',*deps,'-o',W/'extract-sox'],check=True)
    run=subprocess.run([W/'extract-sox'],check=True,capture_output=True)
    a=np.frombuffer(run.stdout,'<f8');assert len(a)==1242
    np.savez(D/'sox-stages.npz',first=a[:1105]*4,second=a[1105:]*4)
    (D/'sox-stage-parameters.txt').write_bytes(run.stderr)
if __name__=='__main__':main()
