"""
metadata_schema_version = 1
source_key = "Vaughn_2018_Radiocarbon"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Vaughn L; Torn M; Porras R; Curtis B; Chafe O (2018): Radiocarbon in Ecosystem Respiration and Soil Pore-Space CO2 with Surface Gas Flux, Air Temperature, and Soil Temperature and Moisture, Utqiagvik (Barrow), Alaska, 2012-2014. Next-Generation Ecosystem Experiments (NGEE) Arctic. Dataset. doi:10.5440/1364062 https://data.ess-dive.lbl.gov/view/doi:10.5440/1364062"
processing_assumptions = ["Only nine positive thaw-depth rows retained; flux and pore-gas depths are not thaw measurements. Guide defines moss surface or, if inundated, water surface; row-level inundation/water depth is absent, so retain reported values with nonstandard-reference flag and no invented subtraction. Thaw instrument is not specified: method unknown."]
temporal_handling = ["Preserve actual measurement dates; seasonal measurements are not promoted to annual maximum ALT."]
spatial_handling = ["UTM zone 4 is stated but datum omitted; WGS84 assumed; NAD83 alternative differs negligibly at source accuracy."]
manual_steps = []
known_limitations = ["UTM zone 4 is stated but datum omitted; WGS84 assumed; NAD83 alternative differs negligibly at source accuracy."]
external_dependencies = ["Pinned original ESS-DIVE files, pandas, pyproj."]
notes = "Issue #78. Dataset-specific ESS-DIVE metadata declares CC BY 4.0. See overlap_review.json for comparison with 84,711 canonical records and native provenance; no proximity-only deletion."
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
    verify();d=read('1364062__flux_CO2_CH4_Barrow_2012_2014.csv',[0,1,2,3,4,6]);d=d.loc[d.observation_date.notna()].copy()
    valid=number(d.thaw_depth)>0;d['decision']=valid.map({True:'retained_point',False:'missing_depth'});v=d.loc[valid].copy()
    lon,lat=utm(v.easting.to_numpy(),v.northing.to_numpy(),32604)
    out=base(v,number(v.thaw_depth),v.observation_date,v.plot_ID,lat,lon)
    out['quality_flag_coord_source_flagged']=True
    out['quality_flag_nonstandard_depth_reference']=True
    out['quality_flag_method_approximate_or_unknown']=True
    out['method']='unknown'
    out['depth_reference']='top of moss layer; water surface if inundated; row-level state not supplied'
    out['coordinate_support']='published plot UTM zone 4; WGS84 datum assumed, source does not specify datum'
    finish(out,d,9)

if __name__ == '__main__': main()
