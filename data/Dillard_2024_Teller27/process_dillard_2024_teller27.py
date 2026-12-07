r"""
metadata_schema_version = 1
source_key = "Dillard_2024_Teller27"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Dillard_2024_Teller27. Original dataset https://doi.org/10.15485/2425965; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Stage one local probe mean per located moisture sensor. Nineteen raw lists contain five probes andSM 4 D contains six(101 total). Guide says five; dictionary says seven. Recompute checks against actual listed replicates and preserve source means.", "Cobbles, rocky ground and bedrock-with-corer notes remain explicit. A corer obstruction is not reinterpreted as the thaw-probe endpoint. No threshold or maximum probe length is invented.", "Compared 84711 canonical observations including Ely_2024=58 and Moore_et_al_2025=20278: zero same-date observations within 10 m of any sensor. Preserve independent nearby visits; remove zero observations."]
temporal_handling = ["Use actual installation date 2022-07-04. Moisture logging through 2023 is not another thaw visit."]
spatial_handling = ["Use source-published sensor coordinates for local replicate means. KML is retained as companion evidence; no study-area centroid is used."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["Source means summarize five nearby probes; their individual endpoint locations are not supplied. Some field notes describe rocky ground."]
external_dependencies = ["pandas, numpy"]
notes = "Issue 81. ESS-DIVE declares CC BY 4.0. New source remains needs_review."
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
    verify_inputs()
    d=pd.read_csv(HERE/'TL27_SiteConditions_SMSensors.csv');assert len(d)==24
    good=d.Avg_Thaw_Depth.notna();q=d.loc[good].copy();assert len(q)==20
    for _,v in q.iterrows():
        values=[float(x.strip()) for x in v.Thaw_Depth.split(',')]
        assert len(values) in [5,6] and abs(np.mean(values)-v.Avg_Thaw_Depth)<0.051
    o=canonical(q,pd.to_datetime(q.Date,format='%Y-%m-%d').dt.strftime('%Y-%m-%d'),q.Instrument,q.Avg_Thaw_Depth)
    o['lat']=pd.to_numeric(q.Latitude);o['lon']=pd.to_numeric(q.Longitude)
    o['quality_flag_summary_statistic']=True
    o['quality_flag_refusal_or_obstruction_note']=q.Notes.fillna('').str.contains('rock|cobble|pebble|parent material',case=False,regex=True)
    o['coordinate_support']='published sensor position; local mean of five probes(six atSM4D)'
    o['replicate_count']=q.Thaw_Depth.map(lambda x:len(x.split(',')));assert o.replicate_count.value_counts().to_dict()=={5:19,6:1};o['disposition']='eligible'
    a=d.add_prefix('raw_');a['source_row']=d.index+2;a['decision']=np.where(good,'eligible_sensor_local_probe_mean','excluded_logger_no_thaw_measurement')
    finish(o,a,24,20,0)

if __name__=='__main__':main()
