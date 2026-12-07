# Verified cost frontier

Cells give K, the non-copy taps per phase. Prototype length at any factor L is LK+1, and the useful folded stereo product count per input frame is K(L−1). All four packed factors passed at each reported point. The last two columns give the increase in folded work at fixed bandwidth.

| Preserved Nyquist | −300 dB | −310 dB | −320 dB | −325 dB | −330 dB | −300 → −320 | −320 → −330 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 90.7029% | 224 | 232 | 240 | 246 | 256 | 7.1% | 6.7% |
| 92.0000% | 260 | 270 | 280 | 288 | 312 | 7.7% | 11.4% |
| 95.0000% | 416 | 432 | 446 | 458 | 506 | 7.2% | 13.5% |
| 97.0000% | 694 | 720 | 746 | 762 | 794 | 7.5% | 6.4% |
| 98.0000% | 1,040 | 1,078 | 1,116 | 1,142 | 1,190 | 7.3% | 6.6% |
| 99.0000% | 2,078 | 2,150 | 2,230 | 2,290 | 2,360 | 7.3% | 5.8% |
| 99.4385% | 3,702 | 3,830 | 3,972 | 4,088 | 4,542 | 7.3% | 14.4% |

Each cell is the shortest certified recipe recorded by the search at that point. A finer β or window-shape search could lower a cell, especially near −330 dB where FP64 rounding makes feasibility irregular. [Parameters and worst bounds](frontier.csv) · [All raw and direct-packed hashes](frontier-hashes.csv) · [Neighbor search](neighbors.csv)
