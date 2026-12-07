r"""
metadata_schema_version = 1
source_key = "Boyd_2026_FuelTreatments"
release_clearance = "deferred"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Boyd_2026_FuelTreatments. Original dataset https://doi.org/10.6073/pasta/56a006a80a4a7a990d772b2d34a7d499; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Extract 966 source records without changing source Year/Date.sampled conflicts.522 rows have consistent 2018 dates;194 early rows report 2007/2008 despite 2012-2013 campaign label.", "Per-row evidence separates 53 exact 200 cm notes and one exact 200 cm water-table note from greater-than 150/200 cm bounds.66 numeric 200 cm values must not all become censored absence. Dense-mineral and water notes are preserved and not automatically treated as frozen ground.", "No observations removed as proven copies. Contributor/site audit distinguishes Boyd/Melvin fuel experiments from Pastick/NRCS and FireALT supplier identities; point-level overlap cannot be resolved until locations are recovered."]
temporal_handling = ["Parse actual source Date.sampled; preserve source Year and a date_conflict indicator. Do not silently correct 2007/2008 dates to 2012/2013 or infer exact early campaign dates."]
spatial_handling = ["20-row coordinate companion describes treatment sites and paired stands. Source 18 sites/25 subsite codes and individual 20 m/7 m transect offsets cannot be joined to endpoints/bearings from that table.", "Checked original Boyd 2023 paper methods, regional site map and published companion metadata. Paper says GPS was used to relocate transects, but the released table omits transect GPS anchors and unmanaged-stand crosswalk. All 966 constituent points remain held."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["Needs transect endpoint/bearing coordinates and explicit site/subsite/treated/unmanaged join;194 early records additionally require date resolution. Bound interpretations are proposals in held extraction, never observations at site centroids."]
external_dependencies = ["pandas, numpy"]
notes = "Issue 86. Public BNZ repository has citation, acknowledgement and notification obligations; no explicit CC measurement-data license found. Source deferred for coordinates; reuse remains maintainer decision."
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

def proposed_depth_fields(depth,note):
    text=str(note).lower()
    # Literal per-row greater-depth evidence overrides the numeric entry (including numeric150 with note>200).
    match=re.search(r'(?:greater than|>)\s*(150|200)',text)
    if match:return (0,np.nan,float(match.group(1)),'reported_lower_bound')
    if 'dense' in text or 'water table' in text:return (np.nan,np.nan,np.nan,'ambiguous_obstruction_or_water_endpoint')
    return (1,float(depth),np.nan,'reported_numeric_thaw')

def main():
    verify_inputs();d=pd.read_csv(HERE/'862_Melvin_Boyd_SoilThaw_GC.csv');assert len(d)==966
    dates=pd.to_datetime(d['Date.sampled'],format='%m/%d/%Y').dt.strftime('%Y-%m-%d')
    ids=d.Subsite+'_'+d['Treatment.Type']+'_'+d['Sample.Name']+'_T'+d['Transect..'].astype(str)+'_L'+d['Sampled.Location.on.Transect..m.'].astype(str)
    o=canonical(d,dates,ids,d['Thaw.depth..cm.']);o['disposition']='held'
    states=[proposed_depth_fields(v,n) for v,n in zip(d['Thaw.depth..cm.'],d.Notes.fillna(''))]
    o['pf_observed']=[x[0] for x in states];o['thaw_depth']=[x[1] for x in states];o['obs_limit']=[x[2] for x in states];o['proposed_interpretation']=[x[3] for x in states]
    o['coordinate_support']='treatment-site reference lacks point-specific transect anchors; canonical coordinates blank'
    o['date_conflict']=d.Year.eq('2012-2013')&~dates.str[:4].isin(['2012','2013'])
    o['quality_flag_lower_bound_absence']=o.proposed_interpretation.eq('reported_lower_bound')
    a=d.add_prefix('raw_');a['source_row']=d.index+2;a['date']=dates;a['date_conflict']=o.date_conflict;a['proposed_interpretation']=o.proposed_interpretation
    a['decision']=np.where(o.date_conflict,'held_unlocated_transect_point_and_conflicting_date','held_unlocated_transect_point')
    assert o.date_conflict.sum()==194
    finish(o,a,966,0,966,{'clear2018_rows':int(d.Year.eq('2018').sum()),'early_campaign_rows':int(d.Year.eq('2012-2013').sum()),'date_conflicts':int(o.date_conflict.sum()),'source_date_min':dates.min(),'source_date_max':dates.max(),'numeric200_rows':int(d['Thaw.depth..cm.'].eq(200).sum()),'proposed_interpretations':{str(k):int(v) for k,v in o.proposed_interpretation.value_counts().items()}})

if __name__=='__main__':main()
