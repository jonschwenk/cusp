r"""
metadata_schema_version = 1
source_key = "Hollister_2022_ITEX"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Hollister_2022_ITEX. Original dataset https://doi.org/10.18739/A22J68580; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Extract all 27 annual originals:9312 rows. Preserve source identifiers, methods, dates and centimeter values outside build-discoverable outputs.", "Do not classify 88 zero depths as surface permafrost or 28 negative sentinels as measurements. The source gives no record-specific limit for values beyond 130 cm; do not cap or recode positive values based only on a general probe caveat.", "No rows removed as duplicates. Exact event/plot identity is preserved; geographic baseline screening at community anchors cannot establish republished identities."]
temporal_handling = ["Parse YYYYMMDD and M/D/YYYY explicitly. Preserve source year/Julian day/month and record discrepancies without silently replacing source dates."]
spatial_handling = ["All individual plot locations remain unresolved. EML whole-degree coordinates and 2020 paper community coordinates cannot locate 192 plots. Hollister 2003 Appendix A has numbered relative layouts and 10 m scale but lacks geographic control points and north orientation; the dry Barrow layout has 253/275 m discontinuities.", "Checked primary ADC latest community/phenology metadata, community supplement, BAID map-service inventory and source regional maps. None supplies an anchored plot-ID crosswalk. Do not translate or rotate layouts arbitrarily."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["All 9196 positive rows and 88 zero rows held for individual plot location recovery.88 zeros have additional endpoint ambiguity;28 -999.9 values are nonmeasurements. Rocks and over-probing are known study-wide caveats."]
external_dependencies = ["pandas, numpy"]
notes = "Issue 83. Whole source deferred for coordinates; ADC declares CC BY 4.0. Reuse does not cause the hold."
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

def parse_source_date(v):
    text=str(v)
    return pd.to_datetime(text,format='%m/%d/%Y' if '/' in text else '%Y%m%d').strftime('%Y-%m-%d')

def main():
    verify_inputs();parts=[]
    for p in sorted(HERE.glob('*_ITEX_Thaw_v1.csv')):
        d=pd.read_csv(p);d['input_file']=p.name;d['input_row']=d.index+2;parts.append(d)
    assert len(parts)==27;d=pd.concat(parts,ignore_index=True);assert len(d)==9312
    dates=d.strUTC.map(parse_source_date);good=d.numThaw.ge(0)
    a=d.add_prefix('raw_');a['date']=dates;a['decision']=np.select([d.numThaw.lt(0),d.numThaw.eq(0)],['excluded_negative_missing_sentinel','held_zero_endpoint_ambiguity_and_unlocated_plot'],default='held_unlocated_plot')
    a['date_metadata_discrepancy']=(pd.to_datetime(dates).dt.year.ne(d.numYear)|pd.to_datetime(dates).dt.dayofyear.ne(d.numJulian)|pd.to_datetime(dates).dt.month.ne(d.numMonth))
    assert d.numThaw.lt(0).sum()==28 and d.numThaw.eq(0).sum()==88
    q=d.loc[good];o=canonical(q,dates.loc[good],q.strIdLo,q.numThaw);o['disposition']='held';o['coordinate_support']='no individually anchored plot position; community coordinates not assigned'
    o.loc[q.numThaw.eq(0),['pf_observed','thaw_depth']]=np.nan
    o['source_row']=q.input_row;o['source_method']='metal probe; controls average1-4corners; warmed plot center'
    o['quality_flag_summary_statistic']=q.strTrea.eq('C')
    finish(o,a,9312,0,9284,{'source_date_min':dates.min(),'source_date_max':dates.max(),'date_metadata_discrepancies':int(a.date_metadata_discrepancy.sum()),'zero_values':88,'negative_sentinels':28,'positive_above130cm':int(d.numThaw.gt(130).sum()),'individual_plot_ids':int(d.strIdLo.nunique())})

if __name__=='__main__':main()
