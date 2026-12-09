"""Attach an empirical projection-resolution scale to numerical ranking tables."""
from paths import D
from banks import table
import csv,numpy as np
def read(name):return list(csv.DictReader((D/name).open()))
def main():
    controls=read('meter-floor.csv');native=read('high-projection.csv');rows=[]
    for b in (24,32):
        for order,feature in [(0,'rise0'),(1,'peak'),(2,'slope')]:
            use=[r for r in controls if int(r['bits'])==b and int(r['derivative'])==order]
            discrepancy=max(float(r['discrepancy_rms']) for r in use)
            nr=[r for r in native if int(r['bits'])==b and r['feature']==feature]
            observed=max(float(r['absolute_difference']) for r in nr)
            # Empirical caution scale; extrapolation to other geometry is conditional.
            rows.append(dict(bits=b,derivative=order,largest_mixed_fixture_discrepancy=discrepancy,
                largest_native_fractional_discrepancy=observed,reference_scale=4*max(discrepancy,observed),
                worst_native_equivalent_seconds=max(float(r['equivalent_timing_difference_s']) for r in nr)))
    table('resolution.csv',rows)
    floors={(r['bits'],r['derivative']):r['reference_scale'] for r in rows}
    for filename in ('waveform-summary.csv','prediction-check.csv'):
        data=read(filename)
        for r in data:
            name=r['design'];deep=r['view'].startswith(('interior','protected'))
            m={'rise0':0,'peak':1,'slope':2}.get(r.get('feature',''),0)
            # Use the same absolute test scale at a given transport depth, deliberately conservative.
            scale=floors[int(r['bits']),m]
            val=float(r['normalized_observed_rms']) if filename=='prediction-check.csv' else 10**(float(r['equal_case_rms_dbfs'])/20)
            flag='above calibration scale'
            if name=='standard':flag='interpolation reference' if r.get('stage')=='total' else 'exact zero increment'
            elif deep and val<scale:flag='below calibration scale'
            elif not deep:flag='literal finite record'
            r['resolution']=flag;r['empirical_scale_fs_per_input_frame_power']=scale if deep and name!='standard' else ''
        table(filename,data)
if __name__=='__main__':main()
