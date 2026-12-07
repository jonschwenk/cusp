"""
metadata_schema_version = 1
source_key = "Arendt_2022_Oxyanion"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Arendt C; Newman B; Heikoop J; Wilson C; Wales N; McCaully R; Perkins G; Wullschleger S (2022): Thaw Depth, Oxyanion Concentrations, and Soil Moisture from Elevated Microtopographic Polygonal Features, Utqiagvik (Barrow), Alaska, 2016 and 2017. Next-Generation Ecosystem Experiments (NGEE) Arctic. Dataset. doi:10.5440/1544779 https://data.ess-dive.lbl.gov/view/doi:10.5440/1544779"
processing_assumptions = ["Read misspelled Longtitude explicitly; chemistry detection-limit codes do not censor frost depths."]
temporal_handling = ["Preserve actual measurement dates; seasonal measurements are not promoted to annual maximum ALT."]
spatial_handling = ["Seasonal frost depth; handheld GPS accuracy approximately 3 m. One positive depth (BEO17_DTLB_N_12_0) lacks all source coordinates and is held; identifier resemblance alone cannot locate this point."]
manual_steps = []
known_limitations = ["Seasonal frost depth; handheld GPS accuracy approximately 3 m. One positive depth (BEO17_DTLB_N_12_0) lacks all source coordinates and is held; identifier resemblance alone cannot locate this point."]
external_dependencies = ["Pinned original ESS-DIVE files, pandas, pyproj."]
notes = "Issue #77. Dataset-specific ESS-DIVE metadata declares CC BY 4.0. See overlap_review.json for comparison with 84,711 canonical records and native provenance; no proximity-only deletion."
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
    verify();d=pd.concat([read('1544779__Barrow_Oxyanion_Hydrochemistry_Summer_'+str(y)+'.csv',[1]) for y in (2016,2017)],ignore_index=True);assert len(d)==71
    valid=number(d.Frost_Depth)>0;d['decision']=valid.map({True:'retained_point',False:'missing_depth'});d.loc[valid & (number(d.Latitude)<-90),'decision']='held_missing_individual_coordinate';v=d.loc[d.decision.eq('retained_point')].copy()
    out=base(v,number(v.Frost_Depth),v.Collection_Date,v.Sample_ID,number(v.Latitude),number(v.Longtitude))
    out['coordinate_support']='source sampling point GPS; guide accuracy approximately 3 m'
    finish(out,d,65)

if __name__ == '__main__': main()
