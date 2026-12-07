from experiment import *
def run():
    tab=Table('edge-detail.csv',ID+MET+TIMES)
    for b in [23850,23860,23865,23870,23875,23880,23885,23895,23980,23985,23991,23992,23993,23995,23997]:
        s=Signal('edge-burst',b);feat=s.features()
        off=44;h,l=s.grid(s.L*16,off)
        for k in [4096,65536]:
            y=render(k,h[::16],'wings');tab.row(detail(s,feat,'wings',k,off,h,l,y))

def sweep_shifts():
    table=Table('edge-shifts.csv',ID+MET+TIMES)
    signal=Signal('edge-burst',23900)
    features=signal.features()
    high,low=signal.grid(signal.L*256,0)
    for off in range(0,256,2):
        ix=(np.arange(signal.L*16)*16-off)%len(high)
        h,l=high[ix],low[ix]
        for k in (4096,65536):
            y=render(k,h[::16],'wings')
            table.row(detail(signal,features,'wings',k,off,h,l,y))

if __name__=='__main__':
    run()
    sweep_shifts()
