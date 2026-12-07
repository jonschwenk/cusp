"""Check same-date, nearby observations across the20 newly reviewed source families.

Distance alone is a screening criterion, never an automatic deletion rule.
"""
import csv,json,math
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.spatial import cKDTree

KEYS=['Rogers_2024_Warming','Curtis_2025_Tram','Wales_2020_Bromide','Arendt_2022_Oxyanion','Vaughn_2018_Radiocarbon','Thomas_2024_Rainfall','Santos_2026_Respiration','Dillard_2024_Teller27','Sloan_2014_BEO','Hollister_2022_ITEX','Liang_2023_Indigirka','PetitBon_2025_Chevak','Boyd_2026_FuelTreatments','Welch_2025_CiPEHR','IngemanNielsen_2026_Kangerlussuaq','Wilson_2024_Bethel','Wendt_2024_Adventdalen','Koch_2020_Ponds','Stantec_2023_Arctic_Bay','Stantec_2023_Gjoa_Haven']
def main():
    dates=defaultdict(list);counts={}
    for key in KEYS:
        paths=list((Path('data')/key).glob('processed_*.csv'));assert len(paths)<=1
        rows=list(csv.DictReader(paths[0].open(encoding='utf-8'))) if paths else [];counts[key]=len(rows)
        for r in rows:dates[r['date']].append(r)
    pairs=[]
    for date,rows in sorted(dates.items()):
        if len({r['source'] for r in rows})<2:continue
        lat=np.radians([float(r['lat']) for r in rows]);lon=np.radians([float(r['lon']) for r in rows]);xyz=np.column_stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
        for i,j in sorted(cKDTree(xyz).query_pairs(2*math.sin(10/6371008.8/2))):
            a,b=rows[i],rows[j]
            if a['source']==b['source']:continue
            distance=2*math.asin(min(np.linalg.norm(xyz[i]-xyz[j])/2,1))*6371008.8
            pairs.append(dict(date=date,source_a=a['source'],site_a=a['site_id'],source_b=b['source'],site_b=b['site_id'],distance_m=distance,thaw_a=a['thaw_depth'],thaw_b=b['thaw_depth'],pf_a=a['pf_depth'],pf_b=b['pf_depth']))
    out=Path('docs/research/2026-12-07-ingestion-review')
    (out/'cross_source_overlap.json').write_text(json.dumps(dict(observations=sum(counts.values()),source_counts=counts,date_count=len(dates),same_date_cross_source_pairs_within10m=len(pairs),note='Screen only; spatial proximity does not establish duplicate provenance.'),indent=2)+'\n')
    if pairs:
        with (out/'cross_source_nearby_pairs.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,pairs[0],lineterminator='\n');w.writeheader();w.writerows(pairs)
    print(sum(counts.values()),'new observations;',len(pairs),'same-date cross-source pairs within10m')
if __name__=='__main__':main()
