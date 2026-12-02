"""
metadata_schema_version = 1
source_key = "Haralson_2023"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = '''
Haralson, M.D., Hubbard, T.D., Hoffman, H.A., and Montayne, Simone (2023).
2022 Arctic Strategic Transportation and Resources (ASTAR) project field station
location data and descriptions: Utqiagvik region (Barrow triangle), North Slope,
Alaska. DGGS Raw Data File 2023-12. https://doi.org/10.14509/31010
'''
processing_assumptions = [
  "Retain one ice-probe refusal depth per station only where refusal_type is Frozen ground (ice). The dictionary identifies the refusal_depth_cm instrument as an ice probe; the separate data_collection_method describes sediment sampling, not this measurement.",
  "Interpret the explicitly frozen endpoint in late July/August as a seasonal thaw-depth detection, flagged pf_state_assumed. Do not assert exact permafrost-table depth or annual maximum active-layer thickness: pf_depth remains blank.",
  "For Auger stations the methods specify the mean of three ice-probe refusals; retain the source mean and mark summary_statistic. The average may differ from sediment interval boundaries; those boundaries are not converted to additional thaw observations.",
  "Do not infer absence from Rock, Bedrock, Other, Unknown or blank refusal type. Exclude these 65 stations from canonical output, preserving all 92 in the audit and all 151 intervals in the unchanged original archive.",
]
temporal_handling = ["Preserve exact local field collection dates, 2022-07-28 through 2022-08-07, not companion laboratory dates."]
spatial_handling = ["Preserve station WGS84 coordinates from GPS-enabled tablets; source reports approximately 10 m horizontal error. Flag coord_source_flagged and preserve horizontal_uncertainty_m=10. Station-level probe means retain coord_site_level."]
manual_steps = ["Download the unchanged original ZIP and report from the URLs in REVIEW.md. ZIP SHA-256 is pinned in this processor."]
known_limitations = [
  "The original PDF abstract and methods both report 92 stations, agreeing with the actual table. The issue's initial 93-station narrative count is not supported by the publication.",
  "Frozen endpoint interpretation is a seasonal field proxy; no two-year temperature persistence is claimed. Station probe locations are not independently surveyed replicate coordinates.",
  "Overlap audit compares station IDs and contemporaneous coordinates/depths against existing processed sources. Independent dates and nearby stations are retained; no proximity-based deletions.",
]
external_dependencies = ["Python, openpyxl, original DGGS ZIP; matplotlib only for the separate review plotting script."]
notes = "CUSP issue #53. DGGS metadata declares open end-user terms requiring attribution, disclosure of modifications, and no implied State approval. CUSP filters frozen-endpoint stations, converts field dates, adds provenance/flags and outputs one probe observation per station; these modifications are CUSP's and are not State-approved. https://dggs.alaska.gov/webpubs/metadata/RDF2023-12.faq.html"
"""
from collections import Counter
import csv
import hashlib
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import openpyxl

HERE=Path(__file__).resolve().parent
SOURCE="Haralson_2023"
ZIP_SHA256="f50ac0909c4b907e2a293715e1a79c0de0d2cca3e5d35f6813edbc449c12b301"

def main():
    path=HERE/'rdf2023_012_2022-astar-field-station-data.zip'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==ZIP_SHA256, 'Upstream ZIP changed'
    with ZipFile(path) as archive:
        workbook=openpyxl.load_workbook(BytesIO(archive.read('data/rdf2023_012_field-station-interval-data.xlsx')),data_only=True)
    rows=list(workbook['ASTAR_intervals_2022'].values)
    raw=[dict(zip(rows[0],r)) for r in rows[1:] if r[0]]
    groups={}
    for r in raw:groups.setdefault(r['field_station_number'],[]).append(r)
    assert len(raw)==151 and len(groups)==92
    audit=[]
    station_fields=['latitude_wgs84','longitude_wgs84','collection_date','refusal_depth_cm','refusal_type','data_collection_method']
    for station,intervals in sorted(groups.items()):
        row=intervals[0]
        for field in station_fields:
            assert len({str(r[field]) for r in intervals})==1, (station,field)
        keep=row['refusal_type']=='Frozen ground (ice)'
        depth=float(row['refusal_depth_cm']) if keep else None
        if keep:assert depth>0
        date=row['collection_date']
        if hasattr(date,'date'):date=date.date().isoformat()
        else:raise ValueError(f'Unrecognized field date: {date}')
        audit.append(dict(source=SOURCE,site_id=station,lat=float(row['latitude_wgs84']),lon=float(row['longitude_wgs84']),date=date,
            pf_observed=1 if keep else None,thaw_depth=depth,pf_depth=None,obs_limit=None,method='tp',
            quality_flag_pf_state_assumed=keep,quality_flag_summary_statistic=keep and row['data_collection_method']=='Auger',
            quality_flag_coord_source_flagged=True,quality_flag_coord_site_level=True,
            upstream_refusal_type=row['refusal_type'],upstream_refusal_depth_cm=row['refusal_depth_cm'],
            upstream_sampling_method=row['data_collection_method'],upstream_interval_count=len(intervals),
            upstream_interval_labels=';'.join(str(r['interval_label']) for r in intervals),
            upstream_interval_descriptions=' | '.join(str(r['interval_desc'] or '') for r in intervals),
            horizontal_uncertainty_m=10,probe_replicate_count=3 if keep and row['data_collection_method']=='Auger' else None,
            decision='retained_frozen_probe' if keep else 'excluded_no_interpretable_frozen_endpoint'))
    retained=[r for r in audit if r['decision']=='retained_frozen_probe']
    assert len(retained)==27
    assert len({r['site_id'] for r in retained})==27
    assert min(r['thaw_depth'] for r in retained)==19 and max(r['thaw_depth'] for r in retained)==112
    for name,rs in [('processed_haralson_2023.csv',retained),('processing_audit.csv',audit)]:
        with (HERE/name).open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,list(audit[0]),lineterminator='\n');writer.writeheader();writer.writerows(rs)
    print(f'{SOURCE}: {len(raw)} intervals -> {len(audit)} stations -> {len(retained)} retained; {len(audit)-len(retained)} excluded.')
    print('Excluded refusal types:',dict(Counter(r['upstream_refusal_type'] for r in audit if r not in retained)))

if __name__=='__main__':main()
