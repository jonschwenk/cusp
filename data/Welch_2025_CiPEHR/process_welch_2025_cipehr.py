r"""
metadata_schema_version = 1
source_key = "Welch_2025_CiPEHR"
release_clearance = "needs_review"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Welch_2025_CiPEHR. Original dataset https://doi.org/10.6073/pasta/b802cef9820b9d929e93d382419561e3; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Use source weekly plot means, each averaging two nearby probes. Match all 48 plots by block/fence/plot to original 2017 dGPS survey BNZ730; no EML centroid is assigned.", "Preserve source numeric means and source notes. The 17 record-level greater-depth notes bound two-probe means, not each constituent probe. Hold these mean bounds pending a maintainer representation decision; do not stage them as per-probe non-detection limits or assume a fixed rod maximum.", "Hold both conflicting 2020-06-01 A/fence 1/plot 1 values; hold zero, suspect, rock/gravel/uncertain endpoint, talik, lost-probe, conflicting 103 cm and unexplained 247-note records. Do not guess frozen endpoints or silently repeat a source typo correction.", "Older 2009-2018 on-plot rows were compared with native Natali/ViPER Healy/EML transects and Moore 2025 CiPEHR surrounding-landscape transects. Different physical supports/IDs, no same-date baseline point within 10 m; no proven republished copies removed. Do not claim whole archive novelty merely from place name."]
temporal_handling = ["Preserve source dates 2009-05-07 to 2025-10-23.2019-2025 is the priority recent component; original treatments and grouping retained, with warming ending 2022 recorded as history rather than fabricated continuing treatment."]
spatial_handling = ["Read original GPS shapefile, whose GRS80 transverse-Mercator parameters match NAD83 Alaska Zone 4(EPSG26934); transform to WGS 84. Survey points are 20 cmN/E of SW corners of 0.6 m plots. Repeated dates and local two-probe means legitimately share this plot position."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["Horizontal survey is from 2017, not each thaw visit; centimeter precision of stored coordinates is not a claim about individual probe offsets.", "Subsidence changes surface reference through time. No correction to an original surface or carbon-thaw penetration is made. Mixed frozen layers/taliks and ambiguous obstruction records are held rather than forced into seasonal-active-layer depth."]
external_dependencies = ["pandas, numpy;geopandas,pyproj"]
notes = "Issue 87. BNZ/Schuur policy asks notification, citation and coordination of publication/collaboration; no contact made or agreement accepted. Complete scientific extraction; clearance needs_review, maintainer decides reuse."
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

def classify_note(depth,note,conflict=False):
    text=str(note).lower()
    if conflict:return 'held_conflicting_same_plot_date'
    if depth<=0:return 'held_zero_endpoint_ambiguity'
    if any(x in text for x in ['rock','gravel','suspect','talik','lost half','too thick','to thick','probably deeper than','could be permafrost','maybe it is permafrost','same as last week','deeper then last week']):return 'held_endpoint_or_value_ambiguity'
    if text.strip()=='247':return 'held_unexplained_numeric_note'
    if 'greater than the recorded' in text or '>length of probe' in text or '> length of probe' in text:return 'held_mean_bound_representation_review'
    return 'eligible_reported_plot_mean'

def main():
    import geopandas as gpd
    verify_inputs();d=pd.read_csv(HERE/'480_EML_AK_CiPEHR_thaw_depth_data_2009-2025.csv');assert len(d)==15903
    # GeoPandas reads the immutable original zip directly; no manual geometry edits.
    gps=gpd.read_file('zip://'+(HERE/'730_EML_AK_CiPEHR_GPS_Plot_Locations.zip').as_posix()+'!EML_AK_CiPEHR_GPS_Plot_Locations/EML_AK_CiPEHR_GPS_Plot_Locations.shp')
    assert len(gps)==48 and gps.exp.eq('CiPEHR').all()
    # Provider projection has GRS80, origin54N/150W, k0.9999, false easting500000m: NAD83 Alaska Zone4.
    gps=gps.set_crs(26934,allow_override=True).to_crs(4326);gps['lat']=gps.geometry.y;gps['lon']=gps.geometry.x;gps.block=gps.block.str.upper()
    assert not gps.duplicated(['block','fence','plot']).any()
    assert d.id.eq('plot').all()
    d['input_row']=d.index+2;d=d.merge(gps[['block','fence','plot','lat','lon','WW','SW']],on=['block','fence','plot'],how='left',validate='many_to_one')
    assert d.lat.notna().all()
    assert (d.ww.str.lower()==d.WW.str.lower()).all() and (d.sw.str.lower()==d.SW.str.lower()).all()
    dates=pd.to_datetime(d.date,format='%Y-%m-%d').dt.strftime('%Y-%m-%d')
    ids=d.block+'_F'+d.fence.astype(str)+'_P'+d['plot'].astype(str)
    o=canonical(d,dates,ids,d.td);o['source_row']=d.input_row;o['lat']=d.lat;o['lon']=d.lon
    conflict=d.duplicated(['date','block','fence','plot'],keep=False);assert conflict.sum()==2
    decisions=pd.Series([classify_note(v,n,c) for v,n,c in zip(d.td,d.notes.fillna(''),conflict)],index=d.index)
    bounds=decisions.eq('held_mean_bound_representation_review')
    o['source_mean_lower_bound_cm']=np.where(bounds,d.td,np.nan)
    o['quality_flag_summary_statistic']=True;o['quality_flag_coord_lookup_or_interpolated']=True;o['quality_flag_lower_bound_absence']=False
    o['quality_flag_method_approximate_or_unknown']=d.notes.fillna('').str.contains('new technique',case=False)
    o['coordinate_support']='2017 plot dGPS20cmN/E of SW corner; local two-probe mean'
    o['depth_reference']='current ground/moss surface; not corrected for subsidence'
    o['warming_history']='experimental warming ended2022; source treatment codes preserved as experimental history'
    o['disposition']=np.where(decisions.str.startswith('eligible'),'eligible','held')
    held_mask=o.disposition.eq('held')
    o.loc[held_mask,['pf_observed','thaw_depth','pf_depth','obs_limit']]=np.nan
    # Held records preserve raw source means and explicit mean bounds, never proposed canonical outcomes.
    a=d.drop(columns=['lat','lon','WW','SW']).add_prefix('raw_');a['source_row']=d.input_row;a['decision']=decisions
    n=int(o.disposition.eq('eligible').sum());h=int(o.disposition.eq('held').sum())
    assert (n,h)==(15816,87),(n,h)
    finish(o,a,15903,n,h,{'held_source_mean_bounds':int(bounds.sum()),'recent2019_2025_raw_rows':int(d.date.ge('2019-01-01').sum()),'recent2019_2025_eligible_rows':int((d.date.ge('2019-01-01')&o.disposition.eq('eligible')).sum()),'earlier2009_2018_eligible_rows':int((d.date.lt('2019-01-01')&o.disposition.eq('eligible')).sum()),'held_reasons':{str(k):int(v) for k,v in decisions[~decisions.str.startswith('eligible')].value_counts().items()}})

if __name__=='__main__':main()
