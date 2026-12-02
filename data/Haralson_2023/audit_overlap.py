"""Screen original station identity and contemporaneous measurements, without deleting by proximity."""
import csv,json,math
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
points=list(csv.DictReader((HERE/'processed_haralson_2023.csv').open(encoding='utf-8')))
ids={r['site_id'] for r in points}
matches=[];id_hits=[];files=0;rows=0
def numeric(row,names):
    for name in names:
        try:return float(row.get(name,''))
        except (TypeError,ValueError):pass
    return None
for path in sorted(ROOT.glob('*/processed*.csv')):
    if path.parent==HERE:continue
    files+=1
    with path.open(encoding='utf-8-sig',errors='replace',newline='') as stream:
        for r in csv.DictReader(stream):
            rows+=1
            if ids.intersection(str(v) for v in r.values()):id_hits.append(dict(file=str(path.relative_to(ROOT)),row=r))
            dates=' '.join(str(v) for k,v in r.items() if 'date' in k.lower() or k.lower()=='year')
            if '2022' not in dates:continue
            lat=numeric(r,['lat','latitude','Latitude','LATITUDE']);lon=numeric(r,['lon','longitude','Longitude','LONGITUDE'])
            if lat is None or lon is None:continue
            for p in points:
                dlat=lat-float(p['lat']);dlon=(lon-float(p['lon']))*math.cos(math.radians(lat))
                distance=math.hypot(dlat,dlon)*111195
                if distance<=100:
                    matches.append(dict(candidate_station=p['site_id'],distance_m=round(distance,2),file=str(path.relative_to(ROOT)),row=r))
result=dict(processed_files=files,rows_screened=rows,exact_station_id_hits=id_hits,within_100m_same_year=matches,
            interpretation='Screen only. No rows removed by proximity; source date format/coordinates that are not normalized can escape this diagnostic.')
(HERE/'overlap_audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print({k:v for k,v in result.items() if k not in ['exact_station_id_hits','within_100m_same_year']},'ID hits',len(id_hits),'nearby2022',len(matches))
