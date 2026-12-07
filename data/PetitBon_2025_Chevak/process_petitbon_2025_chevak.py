r"""
metadata_schema_version = 1
source_key = "PetitBon_2025_Chevak"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "PetitBon_2025_Chevak. Original dataset https://doi.org/10.18739/A2XW47Z2F; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Extract 798 numeric weekly thaw depths from 42 plot/treatment combinations. All held without observation locations. Preserve warming/flood treatment and block identifiers.", "Same-experiment 2024 functional-trait and greenhouse-gas companions were checked: identical geographic box, no plot locations or anchored layout. The 42 plots cannot be placed by spreading them inside that box.", "Different dates/experimental design from Leffler_2025_Old_Chevak storm snapshot; no proven copies removed."]
temporal_handling = ["Actual source dates cover 10 visits in 2022 and 9 in 2024. No 2023 thaw rows are invented from project-year coverage."]
spatial_handling = ["Provider geographic box is 61.436885--61.438581 N,-165.446697---165.442966 E. It is experiment-area support, not 42 plot GPS coordinates. Checked provider five-table inventory, same-experiment companions and investigator project methods/images."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["All 798 rows need a plot/block/treatment-to-location crosswalk or anchored labeled map. Flooded depth reference and endpoint protocol are less detailed than in BEO source and remain source limitations."]
external_dependencies = ["pandas, numpy"]
notes = "Issue 85. ADC CC 0-1.0. Whole source deferred because plot geometry is unresolved, not reuse."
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
    verify_inputs();d=pd.read_csv(HERE/'ThawDepth.txt',sep='\t');assert len(d)==798
    dates=pd.to_datetime(d.Date,format='%Y-%m-%d').dt.strftime('%Y-%m-%d')
    ids=d.Block.astype(str)+'_'+d.Trt_temp+'_'+d.Trt_flood
    assert ids.nunique()==42 and dates.nunique()==19 and d.ThawDepth.gt(0).all()
    o=canonical(d,dates,ids,d.ThawDepth);o['disposition']='held'
    o['coordinate_support']='provider experiment-area box only; no plot centroid assigned'
    a=d.add_prefix('raw_');a['source_row']=d.index+2;a['decision']='held_missing_individual_plot_position'
    finish(o,a,798,0,798,{'source_date_min':dates.min(),'source_date_max':dates.max(),'dates_by_year':{str(k):int(v) for k,v in dates.groupby(dates.str[:4]).nunique().items()},'plot_treatment_combinations':42})

if __name__=='__main__':main()
