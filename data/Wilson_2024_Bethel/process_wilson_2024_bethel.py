"""
metadata_schema_version = 1
source_key = "Wilson_2024_Bethel"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Wilson, P., Jones, B. and Kanevskiy, M. (2024). Synthesis of near surface permafrost borehole information from Bethel Geotechnical Reports (1967-2004). https://doi.org/10.18739/A2P55DJ80"
processing_assumptions = ["Use explicit source permafrost state:1 presence,0 bounded non-detection,999 unknown. Unknown is not absence.", "Frozen-ground top may include winter frost or discontinuous frozen sections; preserve native depths as provenance, not annual maximum thaw depths. Positive reported tops are retained as source-interpreted permafrost depth when presence=1. Surface-zero and missing tops remain presence bounds; no annual thaw maximum claimed.", "Total hole depth bounds non-detections (LB/PB). Positive source state is kept even if frozen depth detail is missing."]
temporal_handling = ["Parse source drilling date MM/DD/YYYY; two backslash-separated dates are unambiguous November1988 and normalized with RC. Do not use report year as sampling year."]
spatial_handling = ["Use each borehole native latitude/longitude from synthesis. EML methods: authors georeferenced original report maps to a basemap in ArcGIS Pro3.4. Individual locations qualify; unknown horizontal accuracy/datum, CI/CF."]
manual_steps = ["Read EML definitions and missing code999; preserve original fields and all excluded rows with reasons."]
known_limitations = ["Synthesis compiles historical original logs; its permafrost classifications are not independent modern thermal confirmation.", "Methods unavailable in synthesis; unknown/MU. Source frozen-bottom markers > and .> remain native text; do not manufacture bottom depths.", "CC0 per Arctic Data Center metadata; original reports may have their own terms."]
external_dependencies = ["Python standard library."]
notes = "CUSP issue #89. Staged for maintainer review; no release approval or new version."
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
    verify();rows=list(csv.DictReader((HERE/'bethel.csv').open(encoding='utf-8-sig')));assert len(rows)==762
    out=[];audit=[]
    for r in rows:
        state=r['Permafrost_Presence'];date=datetime.strptime(r['Drilling_D'].replace('\\','/'),'%m/%d/%Y').date().isoformat()
        lat=float(r['Latitude']);lon=float(r['Longitude']);bottom=float(r['Borehole_Depth_m'])*100
        assert 60<lat<62 and -163<lon<-160 and bottom>0
        if r['FID']=='688':bottom=30*30.48 # Original Table A-01 and log PDF32:30ft, not synthesis6.1m.
        reason='retained' if state in ['0','1'] else 'permafrost_state_unknown'
        audit.append(dict(r,decision=reason,parsed_date=date))
        if reason!='retained':continue
        state=int(state)
        top=float(r['Frozen_Ground_Depth_Top'])
        exact=state==1 and 0<top<999
        assert not exact or top*100<=bottom
        out.append(dict(source=HERE.name,site_id=r['Site_ID']+'__FID'+r['FID'],lat=lat,lon=lon,date=date,pf_observed=state,thaw_depth='',pf_depth=top*100 if exact else '',obs_limit=bottom,method='unknown',quality_flag_method_approximate_or_unknown=True,quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_pf_state_assumed=state==1,quality_flag_upper_bound_presence=state==1 and not exact,quality_flag_lower_bound_absence=state==0,quality_flag_obs_limit_profile_bottom=state==0,quality_flag_source_unit_or_code_recoded='\\' in r['Drilling_D'] or r['FID']=='688',source_synthesis_id=r['Site_ID'],source_fid=r['FID'],source_synthesis_bottom_m=r['Borehole_Depth_m'],source_borehole_id=r['Borehole_I'],source_report=r['Report_Nam'],source_report_year=r['Report_Yea'],source_project=r['Project_No'],source_agency=r['Agency'],source_frozen_ground_top_m=r['Frozen_Ground_Depth_Top'],source_frozen_ground_bottom_m=r['Frozen_Ground_Depth_Bottom'],source_talik_presence=r['Talik_Presence'],source_visible_ice_presence=r['Visible_Ice_Presence'],source_massive_ice_presence=r['Massive_Ice_Presence']))
    assert len(out)==683 and sum(r['pf_observed'] for r in out)==576 and len(audit)-len(out)==79
    write('processed_wilson_2024_bethel.csv',out);write('processing_audit.csv',audit);write('excluded_unknown_state.csv',[r for r in audit if r['decision']!='retained'])
    print(HERE.name,len(out),'rows:576 presence records,107 bounded non-detections,79 unknown excluded')
if __name__=='__main__':main()
