"""Check the evidence archive without native build dependencies."""
import csv
from itertools import product
import hashlib
import json
import math
from pathlib import Path
import re
import sys
P=Path(__file__).resolve().parent
def rows(name):
    with (P/name).open() as f:return list(csv.DictReader(f))
def must(ok,msg):
    if not ok:raise ValueError(msg)
def main(physical):
    info=json.loads((P/'provenance.json').read_text())
    for base,key in [(P.parent,'historical_sha256'),(P,'recipe_sha256')]:
        for n,digest in info[key].items():must(hashlib.sha256((base/n).read_bytes()).hexdigest()==digest,n)
    for fn in ['README.md','METHODS.md','REPRODUCE.md']:
        for link in re.findall(r'\]\(([^)]+)\)',(P/fn).read_text()):
            dest=link.split('#')[0]
            if dest and '://' not in dest:must((P/dest).exists(),(fn,link))
    for fn,count in [('endurance.csv',8),('endurance-bounded.csv',8),('endurance-free.csv',16),('endurance-overnight.csv',4),('endurance-free-overnight.csv',4)]:
        a=rows(fn);must(len(a)==count,fn)
        must(all(float(r['clips'])==float(r['faults'])==0 and float(r['seconds'])>=(28800 if fn=='endurance-overnight.csv' else 7200 if fn=='endurance-free-overnight.csv' else 1200) for r in a),fn)
    for fn in ['clip.csv','clip-free.csv']:
        must(all(int(r['right_changes'])==0 for r in rows(fn) if r['pattern']!='both'),fn)
    must(all(int(r['cold_start_different_codes'])==int(r['unaffected_different_codes'])==0 for r in rows('recovery-time.csv')),'reset equivalence')
    must(all(r['certified']=='True' for r in rows('invariant.csv') if r['ordering']=='original'),'original invariants')
    must(all(int(r['upper'])==int(r['lower'])+1 for r in rows('wide-input.csv')),'input limb thresholds')
    for r in rows('reference-meter.csv'):
        if r['target_dbfs']!='empty':must(abs(float(r['target_dbfs'])-float(r['measured_dbfs']))<.01,r)
    for r in rows('matched.csv'):
        must(float(r['clips'])==float(r['faults'])==0,r)
    for r in rows('free-bounds.csv'):
        must(r['guard_verified']==r['peak_verified']=='True' and float(r['guard_upper_db'])<=0 and float(r['peak_upper_db'])<=18,r)
    if physical:
        h=rows('hours.csv');must({(r['rate'],r['bits']) for r in h}=={('768000','32'),('705600','32'),('705600','24')} and len(h)==3,'completed trace cohort')
        for r in h:
            must(float(r['audio_seconds'])>=(3600 if r['bits']=='32' else 300) and int(r['blocks'])*2048==int(float(r['frames'])),r)
            for stage in ('fir','peq','quant'):
                z=[t for t in rows('hour-histograms.csv') if t['trial']==f"deep-{r['rate']}-{r['bits']}" and t['stage']==stage]
                must(sum(int(t['count']) for t in z)==int(r['blocks']),'timing histogram count')
        def cohort(filename, keys, expected):
            records=rows(filename)
            actual=[tuple(r[k] for k in keys) for r in records]
            must(len(actual)==len(expected) and set(actual)==expected,filename+' incomplete or duplicate cohort')
            return records
        for r in cohort('playback-durations.csv',['rate','bits'],set(product(['705600','768000'],['24','32']))):
            duration=float(r['audio_seconds'])
            must(duration>=3600 if r['bits']=='32' else 300<=duration<=600,r)
            must(r['work_trace']==str((r['rate'],r['bits'])!=('768000','24')),r)
        rates=['352800','384000','705600','768000']
        high=rates[2:]
        depths=['24','32']
        banks={f'{label}-{rate}-{depth}':(rate,depth)
               for label in ['deep','shelf18','bounded18n32','bounded18n48','free18n32','free18n48','lowgain']
               for rate,depth in product(high if label=='lowgain' else rates,depths)}
        fingerprints={(bank,signal) for bank,(rate,_) in banks.items()
                      for signal in ['dyadic',rate+'-multitone',rate+'-silence',rate+'-near-rail']+
                      (['music-0' if rate=='705600' else 'music-6'] if rate in high else [])}
        for r in cohort('identity.csv',['bank','input'],fingerprints):
            must(r['pi_sha']==r['mac_sha'] and r['match']=='True' and int(r['frames'])>0,r)
        cohort('worker.csv',['bank','paced'],set(product(banks,['0','1'])))
        layout_cases={(f,p,b,t) for f in high for p in ['deep','bounded18n32','lowgain','free18n32','free18n48']
                      for b in (['12','30'] if p in ('deep','bounded18n32') else ['30']) for t in ['0','1']}
        layouts=cohort('layouts.csv',['fs','bank','bands','together'],layout_cases)
        for r in layouts:
            if r['status']=='completed':
                must(float(r['frames'])/float(r['fs'])>=60 and r['exit_code']=='0',r)
            else:
                must(r['status']=='incomplete physical trial' and int(r['exit_code'])!=0,r)
        captures=set(product(['free18n32','free18n48','shelf18'],high,depths))
        for r in cohort('capture-accuracy.csv',['policy','fs','bits'],captures):
            must(int(r['different_words'])==0 and r['frames']=='262144',r)
        cohort('physical-captures.csv',['policy','fs','bits'],captures)
        merged=rows('cross-platform.csv')
        for r in merged:
            must(r['match']=='True' and r['pi_sha256']==r['m1_sha256'] and int(r['codes'])>0,r)
        for tag,columns,cases in [
            ('wide',['policy','bits','signal','mode'],set(product(['deep','bounded18n32','shelf18','shelf36'],depths,
                                                               ['dyadic','768000-near-rail','music-6'],['0','1','2']))),
            ('continuous',['policy','bits','arithmetic'],set(product(['deep','free18n32','free18n48'],depths,['split','DD'])))]:
            a=[tuple(r[k] for k in columns) for r in merged if r['trial']==tag]
            must(len(a)==len(cases) and set(a)==cases,'cross-platform '+tag)
        must(len(merged)==84,'cross-platform cohort')
        w=cohort('wide-perf.csv',['policy','fs','bits','mode'],set(product(
            ['deep','bounded18n32','free18n32','shelf18','shelf36'],['384000','768000'],depths,['0','1','2'])))
        must(all(float(r['cpu_pct'])>0 and int(r['stereo_frames'])==614400 for r in w),'Pi wide timings')
        for row in rows('hour-traces.csv'):
            must(len(row['sha256'])==64 and int(row['compressed_bytes'])>0,row)
        must(len(rows('hour-traces.csv'))==len(h),'raw trace manifest')
        points=rows('operating-points.csv')
        must(sum(bool(r['pi_cpu_pct']) for r in points)==len(banks),'paired cost and accuracy')
        must(sum(bool(r['pi_usb_word_131072_dbfs']) for r in points)==12,'paired hardware captures')
    print('Verified Part III archives'+(' and physical cohorts' if physical else ' (Mac cohort)'))
if __name__=='__main__':main('--physical' in sys.argv)
