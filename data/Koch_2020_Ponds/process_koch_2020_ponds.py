"""
metadata_schema_version = 1
source_key = "Koch_2020_Ponds"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Koch,J.C.(2020), Descriptions, Depth to Refusal, and Field-Saturated Hydraulic Conductivity of Soils on the Arctic Coastal Plain of Alaska,2012-2016. https://doi.org/10.5066/P9US8C5X"
processing_assumptions = ["Depth to refusal is interpreted as thaw depth following source fine-grained-soil/no-rock-strikes explanation, PA. >120 is a bounded non-detection at120cm, not an exact depth.", "Permeameter screen depth is not probe observation limit. Missing refusal is not absence.", "Identical85cm refusal at same GPS/date/landscape with different permeameter test depths is one probe event; retain one and audit repeated field."]
temporal_handling = ["Exact source dates; eligible GPS readings2-4August2016. Chipp2012 rows are spatially deferred."]
spatial_handling = ["Horizontal-accuracy metadata explicitly distinguishes recreation-grade GPS CALON locations (metre scale) from unrecorded Chipp points represented by center of250x500m region. Keep CALON observations; hold every Chipp row.", "Generic attribute definitions say lake center, conflicting with explicit accuracy statement and distinct CALON coordinates by landscape; preserve this caveat for review. Do not relocate points or inventprecision for rounded RDC309."]
manual_steps = ["Read full FGDC horizontal-accuracy statement and inventory; inventory has data and metadata only, no individual Chipp map or crosswalk. Search quotedfilename and source/site names found no recoverable Chipp individual geometry."]
known_limitations = ["Refusal does not independently prove two-year frozen persistence.", "CALON location interpretation follows explicit accuracy section over generic lake-center attribute text; maintainer review needed.", "Chipp13rows cover unrecorded individual points across250x500m, cannot be assigned regionalcenter.", "CC0; no reuse veto."]
external_dependencies = ["Python standard library."]
notes = "CUSP issue #91. Staged for maintainer review; no release approval or new version."
"""
import csv,json,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def verify():
    for n,h in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/n).read_bytes()).hexdigest()==h,n
from datetime import datetime
def main():
    verify();rows=list(csv.DictReader((HERE/'soils_thawPonds_ACP_2012-2016_koch.csv').open(encoding='utf-8-sig')));assert len(rows)==27
    out=[];audit=[];seen=set()
    for i,r in enumerate(rows,1):
        depth=r['Depth to Refusal'];reason='retained'
        if r['Site'].startswith('Chipp'):reason='individual_coordinates_not_recorded'
        elif not depth:reason='refusal_depth_missing'
        identity=(r['Latitude'],r['Longitude'],r['Date'],r['Landscape'],depth)
        if reason=='retained' and identity in seen:reason='repeated_probe_result_at_different_permeameter_screen_depth'
        audit.append(dict(r,raw_row=i,decision=reason))
        if reason!='retained':continue
        seen.add(identity);bounded=depth.startswith('>');d=float(depth.lstrip('>'));date=datetime.strptime(r['Date'],'%m/%d/%Y').date().isoformat()
        out.append(dict(source=HERE.name,site_id=r['Site']+'__'+str(i),lat=r['Latitude'],lon=r['Longitude'],date=date,pf_observed=0 if bounded else 1,thaw_depth='' if bounded else d,pf_depth='',obs_limit=d if bounded else '',method='tp',quality_flag_coord_source_flagged=True,quality_flag_pf_state_assumed=not bounded,quality_flag_lower_bound_absence=bounded,source_raw_row=i,source_site=r['Site'],source_landscape=r['Landscape'],source_description=r['Description'],source_refusal_cm=depth,source_permeameter_screen_depth_cm=r['Test Depth']))
    assert len(out)==11 and sum(r['pf_observed']==0 for r in out)==1
    write('processed_koch_2020_ponds.csv',out);write('processing_audit.csv',audit);write('held_observations.csv',[r for r in audit if r['decision']!='retained'])
    print(HERE.name,len(out),'unique events;13unlocated Chipp rows;2missing refusal;1repeated probe')
if __name__=='__main__':main()
