"""Render the bandwidth/accuracy lookup table from the certified recipes."""
from common import *
def main():
    fr=read('frontier');index={(float(r['band']),int(r['target'])):r for r in fr}
    lines=['# Verified cost frontier','',
           'Cells give K, the non-copy taps per phase. Prototype length at any factor L is LK+1, and the useful folded stereo product count per input frame is K(L−1). All four packed factors passed at each reported point. The last two columns give the increase in folded work at fixed bandwidth.','',
           '| Preserved Nyquist | −300 dB | −310 dB | −320 dB | −325 dB | −330 dB | −300 → −320 | −320 → −330 |',
           '|---:|---:|---:|---:|---:|---:|---:|---:|']
    for band in BANDS:
        kk=[int(index[band,t]['k']) for t in TARGETS]
        lines.append('| '+f'{100*band:.4f}% | '+' | '.join(f'{k:,}' for k in kk)+f' | {(kk[2]/kk[0]-1)*100:.1f}% | {(kk[4]/kk[2]-1)*100:.1f}% |')
    lines+=['','Each cell is the shortest certified recipe recorded by the search at that point. A finer β or window-shape search could lower a cell, especially near −330 dB where FP64 rounding makes feasibility irregular. [Parameters and worst bounds](frontier.csv) · [All raw and direct-packed hashes](frontier-hashes.csv) · [Neighbor search](neighbors.csv)','']
    (D/'FRONTIER.md').write_text('\n'.join(lines))
if __name__=='__main__':main()
