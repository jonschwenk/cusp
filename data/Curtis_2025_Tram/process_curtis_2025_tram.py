"""
metadata_schema_version = 1
source_key = "Curtis_2025_Tram"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Curtis B; Chafe O; Peterson J; Torn M (2025): NGEE Arctic Tram: Periodic Soil Moisture, Temperature, and Thaw Depth Measurements across Polygonal Tundra, Utqiagvik (Barrow), Alaska, 2014-2015. Next-Generation Ecosystem Experiments (NGEE) Arctic. Dataset. doi:10.5440/1482177 https://data.ess-dive.lbl.gov/view/doi:10.5440/1482177"
processing_assumptions = ["Positive thaw depth retained; -9999 missing values are not absence. Standing water is a separate field."]
temporal_handling = ["Preserve actual measurement dates; seasonal measurements are not promoted to annual maximum ALT."]
spatial_handling = ["Published endpoints span approximately 61 m versus nominal 68 m track; positions are approximate linear reconstructions, not individually surveyed GPS. Station order follows west-to-east ruler in guide p3."]
manual_steps = []
known_limitations = ["Published endpoints span approximately 61 m versus nominal 68 m track; positions are approximate linear reconstructions, not individually surveyed GPS. Station order follows west-to-east ruler in guide p3."]
external_dependencies = ["Pinned original ESS-DIVE files, pandas, pyproj."]
notes = "Issue #75. Dataset-specific ESS-DIVE metadata declares CC BY 4.0. See overlap_review.json for comparison with 84,711 canonical records and native provenance; no proximity-only deletion."
"""

from pathlib import Path
import json, hashlib
import pandas as pd
from pyproj import Transformer, Geod
HERE = Path(__file__).resolve().parent
SOURCE = HERE.name

def read(name, skip=(), encoding="utf-8-sig"):
    d=pd.read_csv(HERE/name,skiprows=list(skip),encoding=encoding)
    d.columns=d.columns.str.strip()
    d['source_file']=name
    d['source_csv_row']=d.index+2+len(skip)
    return d

def number(s): return pd.to_numeric(s,errors='coerce')
def base(d, depth, date, site, lat, lon):
    out=d.add_prefix('raw_').copy()
    out['source']=SOURCE;out['site_id']=site.astype(str);out['date']=pd.to_datetime(date).dt.strftime('%Y-%m-%d')
    out['lat']=lat;out['lon']=lon;out['pf_observed']=1;out['thaw_depth']=depth;out['pf_depth']=None;out['obs_limit']=None;out['method']='tp'
    return out

def utm(e,n,crs=26904): return Transformer.from_crs(crs,4326,always_xy=True).transform(e,n)

def finish(out,audit,expected):
    assert len(out)==expected,(SOURCE,len(out),expected)
    assert out[['lat','lon','date','thaw_depth']].notna().all().all()
    assert out.lat.between(-90,90).all() and out.lon.between(-180,180).all() and (out.thaw_depth>0).all()
    out.to_csv(HERE/('processed_'+SOURCE.lower()+'.csv'),index=False,lineterminator='\n')
    audit.to_csv(HERE/'processing_audit.csv',index=False,lineterminator='\n')
    stats=dict(observations=len(out),coordinate_pairs=len(out[['lat','lon']].drop_duplicates()),date_min=out.date.min(),date_max=out.date.max(),dates=sorted(out.date.unique()),thaw_min_cm=float(out.thaw_depth.min()),thaw_median_cm=float(out.thaw_depth.median()),thaw_max_cm=float(out.thaw_depth.max()),audit_rows=len(audit),decisions=audit.decision.value_counts().to_dict())
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
    print(SOURCE,stats)

def verify():
    for x in json.loads((HERE/'input_manifest.json').read_text(encoding='utf-8')):
        assert hashlib.sha256((HERE/x['file']).read_bytes()).hexdigest()==x['sha256'],x['file']

def main():
    verify()
    d=read('1482177__NGA167_Tram_soil_temp_moist_thawdepth_20180723.csv',range(8),encoding='cp1252')
    d=d.loc[number(d.Position).notna()].copy();assert len(d)==1370
    d['decision']='missing_depth';valid=number(d.Thaw_depth)>0;d.loc[valid,'decision']='retained_point'
    v=d.loc[valid].copy(); pos=number(v.Position);assert pos.between(1,137).all()
    # Guide p3: straight track, distance ruler 0 west to 68 east. Methods paper: 137 stations at 0.5 m.
    # Interpolate anchor coordinates by station fraction; retain nominal and geodesic length discrepancy.
    f=(pos-1)/136;lat=71.2801917+f*(71.2802778-71.2801917);lon=-156.6090722+f*(-156.6073917+156.6090722)
    out=base(v,number(v.Thaw_depth),v.Date_sampled,'Tram_'+pos.astype(int).astype(str),lat,lon)
    out['quality_flag_coord_lookup_or_interpolated']=True;out['quality_flag_coord_source_flagged']=True
    out['coordinate_support']='station fraction along published west/east anchors; nominal 68 m, geodesic 61 m'
    finish(out,d,1232)

if __name__ == '__main__': main()
