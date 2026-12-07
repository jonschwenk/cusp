"""Reproduce #88–93 spatial comparisons against the frozen pre-batch baseline.

Run from the repository root after running each source processor.
"""
import csv,json,math,io,hashlib,argparse
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
keys=['IngemanNielsen_2026_Kangerlussuaq','Wilson_2024_Bethel','Wendt_2024_Adventdalen','Koch_2020_Ponds','Stantec_2023_Arctic_Bay','Stantec_2023_Gjoa_Haven']
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--baseline',type=Path,default=Path('data/cusp_observations.csv'),help='Pre-batch canonical build from commit3ecf62ea; rebuild that checkout or use its saved CSV.')
args=parser.parse_args();raw=args.baseline.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='bb1da06df3f8ed050b7f0ce0cc8ec25bfdcad4b23536ab2dcf3594646d6e05fc','Use the pre-batch84,711-row baseline, not a later working build.'
base=list(csv.DictReader(io.StringIO(raw.decode('utf-8'))));assert len(base)==84711
def xyz(rows):
    lat=np.radians([float(r['lat']) for r in rows]);lon=np.radians([float(r['lon']) for r in rows]);return np.column_stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
tree=cKDTree(xyz(base))
allsummary={}
for key in keys:
    p=Path('data')/key;rs=list(csv.DictReader(next(p.glob('processed_*.csv')).open(encoding='utf-8')))
    a=xyz(rs);nearest,index=tree.query(a);nearest=2*np.arcsin(np.minimum(nearest/2,1))*6371008.8
    near=tree.query_ball_point(a,2*math.sin(5000/6371008.8/2));same=[];sources={}
    for i,indices in enumerate(near):
        for j in indices:
            sources[base[j]['source']]=sources.get(base[j]['source'],0)+1
            if rs[i]['date']==base[j]['date']:
                dist=2*math.asin(min(np.linalg.norm(a[i]-tree.data[j])/2,1))*6371008.8
                same.append(dict(candidate_site=rs[i]['site_id'],baseline_source=base[j]['source'],baseline_site=base[j]['site_id'],date=rs[i]['date'],distance_m=dist,candidate_thaw=rs[i]['thaw_depth'],baseline_thaw=base[j]['thaw_depth'],candidate_pf=rs[i]['pf_depth'],baseline_pf=base[j]['pf_depth']))
    summary=dict(baseline_rows=len(base),retained_observations=len(rs),coordinate_pairs=len({(r['lat'],r['lon']) for r in rs}),date_min=min(r['date'] for r in rs),date_max=max(r['date'] for r in rs),presence=sum(r['pf_observed']=='1' for r in rs),absence=sum(r['pf_observed']=='0' for r in rs),minimum_baseline_distance_m=float(nearest.min()),nearby_baseline_sources_within_5km=sources,same_day_pairs_within_5km=len(same),same_day_pairs_within_10m=sum(r['distance_m']<=10 for r in same),depth_statistics={})
    for field in ['thaw_depth','pf_depth','obs_limit']:
        vals=[float(r[field]) for r in rs if r[field]];summary['depth_statistics'][field]=dict(count=len(vals),min_cm=min(vals) if vals else None,max_cm=max(vals) if vals else None)
    (p/'validation_statistics.json').write_text(json.dumps(summary,indent=2)+'\n');allsummary[key]=summary
    if same:
        with (p/'overlap_same_day.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,same[0],lineterminator='\n');w.writeheader();w.writerows(same)
    print(key,json.dumps(summary))
