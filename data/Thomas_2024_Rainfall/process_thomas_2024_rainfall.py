"""
metadata_schema_version = 1
source_key = "Thomas_2024_Rainfall"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Thomas L; Thaler E; Renner C; Dillard S; Conroy N; Zhang Y; Harris R; Marina O (2024): Geochemistry, volumetric water content, and active layer depths from rainfall simulations at the Kougarok Fire Site, Seward Peninsula, Alaska, 2022. Next-Generation Ecosystem Experiments (NGEE) Arctic. Dataset. doi:10.15485/2341582 https://data.ess-dive.lbl.gov/view/doi:10.15485/2341582"
processing_assumptions = ["Average five within-plot thaw probes at each located 2 x 3 m simulation plot; preserve raw values and identifiers. Hold 14 July probes described only as nearby locations."]
temporal_handling = ["Preserve actual measurement dates; seasonal measurements are not promoted to annual maximum ALT."]
spatial_handling = ["Three local plot means from 15 probes; 14 nearby July probes remain held because their actual sampling footprint is not identified by a point or bounded small plot. Relative timing to rainfall manipulation is unknown."]
manual_steps = []
known_limitations = ["Three local plot means from 15 probes; 14 nearby July probes remain held because their actual sampling footprint is not identified by a point or bounded small plot. Relative timing to rainfall manipulation is unknown."]
external_dependencies = ["Pinned original ESS-DIVE files, pandas, pyproj."]
notes = "Issue #79. Dataset-specific ESS-DIVE metadata declares CC BY 4.0. See overlap_review.json for comparison with 84,711 canonical records and native provenance; no proximity-only deletion."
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
    verify();d=read('2341582__KG_Fire_Site_Thaw_Depths_2022.csv');assert len(d)==29
    d['decision']='held_unlocated_nearby_july_probes';d.loc[d.Plot.str.startswith('Simulation'),'decision']='contributes_to_local_plot_mean'
    rows=[]
    for (plot,date),v in d.loc[d.Plot.str.startswith('Simulation')].groupby(['Plot','Date'],sort=True):
        assert len(v)==5 and len(v[['Latitude','Longitude']].drop_duplicates())==1
        r=v.iloc[0];rows.append(dict(source=SOURCE,site_id=plot,date=date,lat=r.Latitude,lon=r.Longitude,pf_observed=1,thaw_depth=float(v.Active_layer_depth.mean()),pf_depth=None,obs_limit=None,method='tp',quality_flag_summary_statistic=True,quality_flag_coord_site_level=True,source_ids=';'.join(v.ID),source_depths_cm=';'.join(v.Active_layer_depth.astype(str)),replicate_count=5,source_file=r.source_file,coordinate_support='mean of five probes within located approximately 2 x 3 m rainfall plot',manipulation='rainfall simulation; relative measurement timing not established',source_notes=' | '.join(v.Notes.astype(str))))
    finish(pd.DataFrame(rows),d,3)

if __name__ == '__main__': main()
