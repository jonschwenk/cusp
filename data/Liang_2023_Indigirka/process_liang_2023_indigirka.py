r"""
metadata_schema_version = 1
source_key = "Liang_2023_Indigirka"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Liang_2023_Indigirka. Original dataset https://doi.org/10.1594/PANGAEA.961876; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Extract 212 factual S 4 records, retaining leveling/soil-column/published provenance, tree IDs and date ranges. No model-inserted paper values or separate GTN-P S 5 grid enter extraction.", "Source leveling measurements are spaced 5 m along transects. A site coordinate cannot locate those constituent points or the individual tree-soil columns.", "Retain 24 Shingubara 2019 published-data rows as attributed held evidence; no unsupported deduplication of repeated equal values or incompletely identified replicates."]
temporal_handling = ["Preserve source start and end dates. Ranges are not exact visit dates; retain original year."]
spatial_handling = ["Five site labels share four coordinate pairs. Original paper Figure 1 marks site areas; no labeled tree/transect-position geometry crosswalk is supplied. All 212 individual records held; source coordinates preserved only as contextual columns."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["Individual positions remain unsupported. The 15 soil-column observations need tree positions;173 leveling points need transect anchors and point order;24 published rows need original sampling-position linkage."]
external_dependencies = ["pandas, numpy"]
notes = "Issue 84. PANGAEA S 4 CC BY 4.0. Reuse is separate from coordinate hold. No interpolated/model depth ingested."
"""

from pathlib import Path
import hashlib,json,re,zipfile,io
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
SOURCE=HERE.name

def verify_inputs():
    for m in json.loads((HERE/'input_manifest.json').read_text(encoding='utf8')):
        assert hashlib.sha256((HERE/m['file']).read_bytes()).hexdigest()==m['sha256'],m['file']

def canonical(raw, dates, ids, depths):
    out=raw.add_prefix('source_').copy()
    out['source_row']=raw.index+2
    out['source']=SOURCE;out['site_id']=ids;out['date']=dates
    out['lat']=np.nan;out['lon']=np.nan
    out['pf_observed']=1;out['thaw_depth']=depths;out['pf_depth']=np.nan;out['obs_limit']=np.nan;out['method']='tp'
    return out

def finish(out,audit,expected_raw,eligible,held,extra=None):
    assert len(audit)==expected_raw
    assert audit['decision'].notna().all()
    retained=out[out['disposition']=='eligible'].drop(columns='disposition').copy()
    deferred=out[out['disposition']=='held'].drop(columns='disposition').copy()
    assert len(retained)==eligible,(len(retained),eligible)
    assert len(deferred)==held,(len(deferred),held)
    assert len(retained)+len(deferred)==len(out)
    if len(retained):
        retained['pf_observed']=retained.pf_observed.astype(int)
        assert retained.lat.between(-90,90).all() and retained.lon.between(-180,180).all()
        assert retained['date'].str.fullmatch(r'\d{4}-\d{2}-\d{2}').all()
        absent=retained.pf_observed.eq(0)
        assert retained.loc[absent,'obs_limit'].gt(0).all()
        assert retained.loc[absent,['thaw_depth','pf_depth']].isna().all().all()
        assert retained.loc[~absent,'thaw_depth'].ge(0).all()
        retained.to_csv(HERE/f'processed_{SOURCE.lower()}.csv',index=False,lineterminator='\n')
    else:
        assert not list(HERE.glob('processed_*.csv')),'Whole-held source must not be build discoverable'
    deferred.to_csv(HERE/'deferred_observations.csv',index=False,lineterminator='\n')
    audit.to_csv(HERE/'processing_audit.csv',index=False,lineterminator='\n')
    stats={'source':SOURCE,'raw_rows':expected_raw,'eligible_observations':len(retained),'held_observations':len(deferred),'eligible_coordinate_pairs':len(retained[['lat','lon']].drop_duplicates()),'decisions':{str(k):int(v) for k,v in audit.decision.value_counts().items()},'duplicate_rows_removed':0}
    if len(retained):
        stats.update(date_min=retained.date.min(),date_max=retained.date.max(),distinct_dates=retained.date.nunique(),presence_count=int(retained.pf_observed.eq(1).sum()),bounded_nondetection_count=int(retained.pf_observed.eq(0).sum()),thaw_depth_min_cm=float(retained.thaw_depth.min()),thaw_depth_max_cm=float(retained.thaw_depth.max()))
    if extra:stats.update(extra)
    (HERE/'processing_stats.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf8')
    print(json.dumps(stats))

def main():
    verify_inputs();p=HERE/'Thaw_depth_S4.tsv';text=p.read_text(encoding='utf8');skip=text[:text.index('*/')].count('\n')+1
    d=pd.read_csv(p,sep='\t',skiprows=skip);assert len(d)==212
    o=canonical(d,pd.to_datetime(d['Date/Time'],format='%Y-%m-%d').dt.strftime('%Y-%m-%d'),d.Site.astype(str)+'_row'+(d.index+1).astype(str),d['Thaw depth [cm]'])
    o['method']='unknown';o['quality_flag_method_approximate_or_unknown']=True
    o['quality_flag_date_source_approximate']=d['Date/time end'].notna()
    o['coordinate_support']='site-level coordinates retained in source fields only; constituent tree/transect positions unresolved'
    o['disposition']='held';a=d.add_prefix('raw_');a['decision']='held_missing_individual_tree_or_transect_position';a['source_row']=d.index+skip+2
    o['source_row']=a.source_row
    finish(o,a,212,0,212,{'source_date_min':o.date.min(),'source_date_max':o.date.max(),'source_site_coordinate_pairs':len(d[['Latitude','Longitude']].drop_duplicates()),'methods':{str(k):int(v) for k,v in d['Sample method'].value_counts().items()},'date_range_rows':int(d['Date/time end'].notna().sum()),'exactly_repeated_source_rows':int(d.duplicated().sum())})

if __name__=='__main__':main()
