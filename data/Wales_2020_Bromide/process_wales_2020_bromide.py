"""
metadata_schema_version = 1
source_key = "Wales_2020_Bromide"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Wales N; Newman B; Wilson C (2020): Subsurface Flow Across Polygonal Tundra Measured by Bromide Tracer, Utqiagvik (Barrow), Alaska, 2015-2016. Next-Generation Ecosystem Experiments (NGEE) Arctic. Dataset. doi:10.5440/1342954 https://data.ess-dive.lbl.gov/view/doi:10.5440/1342954"
processing_assumptions = ["Positive frost-table depth retained; zero depth reference is bottom of moss layer, not converted. V2 estimated positions/depths flagged."]
temporal_handling = ["Preserve actual measurement dates; seasonal measurements are not promoted to annual maximum ALT."]
spatial_handling = ["Seasonal frost table relative to bottom of moss; V2 readings are approximate before sampler installation."]
manual_steps = []
known_limitations = ["Seasonal frost table relative to bottom of moss; V2 readings are approximate before sampler installation."]
external_dependencies = ["Pinned original ESS-DIVE files, pandas, pyproj."]
notes = "Issue #76. Dataset-specific ESS-DIVE metadata declares CC BY 4.0. See overlap_review.json for comparison with 84,711 canonical records and native provenance; no proximity-only deletion."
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
    verify();d=read('1342954__Frost_Table_Depth_Ice-wedge_Polygons_Barrow_2015-2016_20190807.csv',[1]);assert len(d)==353
    valid=number(d.frost_table_depth)>0;d['decision']=valid.map({True:'retained_point',False:'missing_depth'});v=d.loc[valid].copy()
    lon,lat=utm(v.Easting_UTM.to_numpy(),v.Northing_UTM.to_numpy())
    out=base(v,number(v.frost_table_depth),v.date,v.sample_location,lat,lon)
    out['quality_flag_nonstandard_depth_reference']=True
    approx=v.frost_table_fl.eq('V2');out['quality_flag_coord_source_flagged']=approx;out['quality_flag_source_value_approximate']=approx
    out['coordinate_support']='dGPS sampler position; V2 readings taken near this point before installation'
    finish(out,d,351)

if __name__ == '__main__': main()
