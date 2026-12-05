"""Screen source identities and nearby dated values; never delete by proximity.

Usage: python scripts/audit_source_overlap.py data/Source_Key [...]
Baseline inputs are only files tracked at v1.4 commit 4c27125. The screen reports
geographic proximity and exact dated-value coincidences as review leads, not proof of copying.
"""
import csv
import subprocess
import argparse
import math
from io import StringIO
from pathlib import Path
from collections import defaultdict
from scipy.spatial import cKDTree
import numpy as np

R=Path(__file__).resolve().parents[1]


def xyz(lat,lon):
    a,b=map(math.radians,(float(lat),float(lon)))
    return (math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a))


def read(path,baseline_ref=None):
    rr=[]
    if baseline_ref:
        name=path.relative_to(R).as_posix()
        data=subprocess.check_output(['git','show',f'{baseline_ref}:{name}'],cwd=R)
        stream=StringIO(data.decode('utf-8-sig'),newline='')
    else:
        stream=path.open(encoding='utf-8-sig',newline='')
    with stream as f:
        for r in csv.DictReader(f):
            try:
                p=xyz(r['lat'],r['lon'])
                if not all(math.isfinite(x) for x in p): continue
            except (KeyError,ValueError,TypeError):continue
            rr.append((r,p))
    return rr


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('directories',nargs='+',type=Path);args=p.parse_args()
    files=subprocess.check_output(['git','ls-tree','-r','--name-only','4c27125','data'],cwd=R,text=True).splitlines()
    baseline=[]
    for name in files:
        path=R/name
        if path.name.startswith('processed_') and path.suffix=='.csv':
            # Read the pinned baseline itself, even when its current source
            # extraction has subsequently been corrected or deferred.
            rr=read(path,baseline_ref='4c27125')
            if rr:baseline.append((name,rr,cKDTree(np.array([pt for _,pt in rr]))))
    for d in args.directories:
        candidates=read(next(d.glob('processed_*.csv')));points=np.array([pt for _,pt in candidates]);out=[];matches=[]
        for name,rr,tree in baseline:
            distances,indices=tree.query(points)
            nearby=tree.query_ball_point(points,5000/6371000)
            same_day=0;same_value=0;native=0
            baseline_ids={r.get('site_id','') for r,_ in rr}
            for (c,_),nn in zip(candidates,nearby):
                native+=int(c.get('site_id','') in baseline_ids and bool(c.get('site_id','')))
                for ix in nn:
                    b,_=rr[ix]
                    if c.get('date','')==b.get('date',''):
                        same_day+=1
                        def number(r,k):
                            try:return float(r.get(k,''))
                            except (ValueError,TypeError):return None
                        equal=number(c,'thaw_depth') is not None and number(c,'thaw_depth')==number(b,'thaw_depth')
                        same_value+=int(equal)
                        matches.append(dict(baseline_file=name,candidate_id=c['site_id'],date=c['date'],candidate_depth=c.get('thaw_depth',''),baseline_id=b.get('site_id',''),baseline_date=b.get('date',''),baseline_depth=b.get('thaw_depth',''),equal_depth=equal))
            out.append(dict(baseline_file=name,baseline_rows=len(rr),min_distance_m=round(float(min(distances))*6371000,3),candidate_rows_within_5km=sum(bool(n) for n in nearby),same_date_pairs_within_5km=same_day,equal_thaw_same_date_pairs_within_5km=same_value,matching_site_id_count=native))
        for filename,records in [('overlap_review.csv',out),('overlap_date_candidates.csv',matches)]:
            fields=list(records[0]) if records else ['baseline_file','candidate_id','date','candidate_depth','baseline_id','baseline_date','baseline_depth','equal_depth']
            with (d/filename).open('w',encoding='utf-8',newline='') as f:
                w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows(records)
        print(d.name,'baseline files',len(baseline),'nearby sources',[(r['baseline_file'],r['candidate_rows_within_5km'],r['same_date_pairs_within_5km'],r['equal_thaw_same_date_pairs_within_5km']) for r in out if r['candidate_rows_within_5km']])


if __name__=='__main__':main()
