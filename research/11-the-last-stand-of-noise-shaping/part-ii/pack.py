"""Pack completed native result shards through Lab X's lossless, round-trip checked codec."""
from gauntlet import *
from archive import write_case
def main():
    tasks=json.loads((HERE/'schedule.json').read_text())
    for t in tasks:
        p=path_for(t);dest=p.with_suffix('.zst')
        if p.exists() and not dest.exists():write_case(p,dest)
    print(sum(path_for(t).with_suffix('.zst').exists() for t in tasks),'of',len(tasks),'packed')
if __name__=='__main__':main()
