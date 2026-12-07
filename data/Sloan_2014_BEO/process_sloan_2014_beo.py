r"""
metadata_schema_version = 1
source_key = "Sloan_2014_BEO"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Sloan_2014_BEO. Original dataset https://doi.org/10.5440/1121134; full citation in citation.bib; preserved original files and provider metadata in input_manifest.json."
processing_assumptions = ["Stage the source five-probe means around the margins of located 1 x 1 m vegetation plots. Retain source water status and polygon/plot identifiers.", "Exclude 60 missing -9999 and 2 malformed -99999 thaw values; do not turn missing into absence. All 1090 positive depths are in centimeters.", "Compared the current 84711-observation baseline: zero same-date observations within 10 m. Annual/synthesis points and separate seasonal plot visits are not merged; zero proven copies removed."]
temporal_handling = ["Preserve actual measurement dates. June 16,2012 rows precede package startJune 18. The September 29,2012 dGPS survey date is geometry metadata, not a thaw visit."]
spatial_handling = ["Mean the four surveyed corners of each 1 x 1 m physical plot in NAD83 UTM4N(EPSG26904), then transform to WGS 84. These are locally supported probe means, not polygon-area aggregates."]
manual_steps = ["Original files preserved byte-for-byte. Run this processor from the repository Python environment. Location recovery evidence is documented in LOCATION_RECOVERY.md."]
known_limitations = ["Positions support 1 m vegetation plots and nearby marginal probe replicates, not exact offsets of the five probes."]
external_dependencies = ["pandas, numpy;pyproj"]
notes = "Issue 82. ESS-DIVE CC BY 4.0. Ground reference is top of green moss; submerged soil surface is felt through water."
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
    from pyproj import Transformer
    verify_inputs()
    parts=[]
    for year in [2012,2013]:
        d=pd.read_csv(HERE/f'BEO_soil_temperature_moisture_thaw_depth_weekly_{year}.csv',skiprows=[1]);assert len(d)==576
        d['input_file']=f'BEO_soil_temperature_moisture_thaw_depth_weekly_{year}.csv';d['input_row']=d.index+3;parts.append(d)
    d=pd.concat(parts,ignore_index=True);good=d.thaw_depth.gt(0);assert good.sum()==1090
    corners=pd.read_csv(HERE/'BEO_soil_properties_vegetation_plot_locations.csv',skiprows=[1]);assert len(corners)==192
    assert corners.groupby('plot_ID').size().eq(4).all()
    positions=corners.groupby('plot_ID')[['easting','northing']].mean();assert len(positions)==48
    positions['lon'],positions['lat']=Transformer.from_crs(26904,4326,always_xy=True).transform(positions.easting,positions.northing)
    q=d.loc[good].copy();o=canonical(q,pd.to_datetime(q.measurement_date,format='%Y-%m-%d').dt.strftime('%Y-%m-%d'),q.plot_ID,q.thaw_depth)
    o['source_row']=q.input_row
    o['lat']=q.plot_ID.map(positions.lat);o['lon']=q.plot_ID.map(positions.lon)
    o['source_easting_plot_mean_m']=q.plot_ID.map(positions.easting);o['source_northing_plot_mean_m']=q.plot_ID.map(positions.northing)
    o['coordinate_support']='four surveyed corners of 1x1m plot; mean of five marginal probes'
    o['depth_reference']='top of green moss; submerged soil surface felt through water'
    o['quality_flag_coord_lookup_or_interpolated']=True;o['quality_flag_summary_statistic']=True
    o['disposition']='eligible';assert not o.duplicated(['site_id','date']).any()
    a=d.add_prefix('raw_');a['source_row']=d.input_row;a['decision']=np.where(good,'eligible_located_plot_five_probe_mean','excluded_negative_missing_sentinel')
    assert d.loc[~good,'thaw_depth'].value_counts().to_dict()=={-9999.0:60,-99999.0:2}
    finish(o,a,1152,1090,0)

if __name__=='__main__':main()
