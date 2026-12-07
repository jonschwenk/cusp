"""
metadata_schema_version = 1
source_key = "Stantec_2023_Arctic_Bay"
release_clearance = "needs_review"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Geotechnical Evaluation and Drainage Planning in Arctic Bay, Nunavut https://downloads.cgs-pals.ca/arctic_bay/drainage_geotechs/drainage_geotech.pdf"
processing_assumptions = ["Three measured July 2022 thaw depths and twelve winter 2020 contextual permafrost-presence bounds. Winter frozen profiles are not annual thaw depths.", "Winter presence uses explicit report permafrost interpretation and ground-ice observations (PA/UB); each measured hole bottom is the observation limit, not the permafrost table."]
temporal_handling = ["Exact 15-16 November 2020 log dates. July 2022 hole-specific dates unavailable: assign campaign midpoint 19 July, DA/DS, preserve 16-22 July range."]
spatial_handling = ["Table 2-1 labels are reversed: 559000 values are easting and 8104000 values northing, confirmed by map grid. NAD83 UTM16N EPSG:26916."]
manual_steps = ["Transcribe factual observations and individual coordinates from cited original report pages. Original reports are not redistributed; their URL and SHA256 identify the reviewed copy."]
known_limitations = ["Air-blast drilling disturbed samples; core/airblast methods mapped to unknown/MU.", "No thermal proof of persistence for each winter profile; presence follows report context.", "Third-party use/reliance restrictions reported for maintainer; no full report redistributed."]
external_dependencies = ["Python standard library; pyproj."]
notes = "CUSP issue #92. Staged for maintainer review; no release approval or new version."
"""
import csv, hashlib, json
from pathlib import Path
from pyproj import Transformer
HERE=Path(__file__).resolve().parent
def main():
    meta=json.loads((HERE/'provenance.json').read_text())
    assert hashlib.sha256((HERE/'extracted_observations.csv').read_bytes()).hexdigest()==meta['extraction_sha256']
    rows=list(csv.DictReader((HERE/'extracted_observations.csv').open(encoding='utf-8')))
    transform=Transformer.from_crs(meta['source_crs'],4326,always_xy=True)
    out=[]
    for r in rows:
        lon,lat=transform.transform(float(r['easting']),float(r['northing']))
        assert -180<lon<180 and 65<lat<85
        thaw=float(r['thaw_m'])*100 if r['thaw_m'] else ''
        out.append(dict(source=HERE.name,site_id=r['site_id'],lat=lat,lon=lon,date=r['date'],pf_observed=1,thaw_depth=thaw,pf_depth='',obs_limit=float(r['bottom_m'])*100,method='unknown',quality_flag_method_approximate_or_unknown=True,quality_flag_pf_state_assumed=True,quality_flag_upper_bound_presence=not bool(thaw),quality_flag_date_assigned=r['date_start']!=r['date_end'],quality_flag_date_source_approximate=r['date_start']!=r['date_end'],source_date_start=r['date_start'],source_date_end=r['date_end'],source_pdf_pages=r['pdf_pages'],source_method=r['source_method'],source_evidence=r['evidence'],source_easting=r['easting'],source_northing=r['northing'],source_crs=meta['source_crs']))
    assert len(out)==15 and len({r['site_id'] for r in out})==15
    assert all(r['thaw_depth']=='' or 0<r['thaw_depth']<=r['obs_limit'] for r in out)
    with (HERE/('processed_'+HERE.name.lower()+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
    print(HERE.name,len(out),'observations')
if __name__=='__main__':main()
