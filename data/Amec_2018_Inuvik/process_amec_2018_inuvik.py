"""
metadata_schema_version = 1
source_key = "Amec_2018_Inuvik"
release_clearance = "approved"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''Amec Foster Wheeler (2018), Geotechnical Investigation Report,
Dempster Highway & Inuvik Airport Access Road, Task 1: Inuvik Airport Access Road
& Mackenzie Road. EG10422, 13 June 2018, original June 2017 field logs.
https://registry.mvlwb.ca/Documents/G24X003/GNWT-INF%20-%20Dempster%20Culverts%20km%20266.1%20-%20Design%20Memo%20-%20Jul12_24.pdf'''
processing_assumptions = [
  "Nine logs explicitly describe frozen material in a report interpreting June 2017 permafrost. Retain presence with PA/UB; do not turn sample interval edges into exact permafrost or thaw depths.",
  "BH17-T1-04A is entirely unfrozen to its measured 3.3 m bottom. Its uncertain refusal cause supports no claim below that bottom. Preserve a bounded non-detection with LB/PB/RO.",
  "Reported investigation bottoms are converted metres to centimetres and kept separate from any frozen boundary. Multiple attempts summarized in one native borehole log are not invented as separately located observations.",
]
temporal_handling = ["Keep exact drilling completion dates printed on the original logs, 13-15 June 2017."]
spatial_handling = ["Use the explicit NAD83 UTM zone 8 survey table (PDF p70), transformed EPSG:26908 to WGS84. The same numeric coordinates on logs have an inconsistent 3TM114 template label; that log label is not used."]
manual_steps = ["Transcribe ten coordinate-table entries and dated log bottoms from original PDF pp70 and 88-97 into extracted_boreholes.csv; original URL, digest and page references are preserved in README.md."]
known_limitations = [
  "Seasonal frozen material is assigned permafrost state from the report's interpretation (PA), not proof of two-year thermal persistence at each sample. Exact boundary depths remain unknown.",
  "Infrared sample temperatures are approximate, affected by auger heating and not equilibrated borehole temperatures; they are not used to derive permafrost persistence.",
  "Report terms reserve project/client reliance and give no explicit general redistribution license. This is recorded for maintainer review, not used to omit scientifically usable facts; no complete report PDF is redistributed.",
]
external_dependencies = ["Python standard library; pyproj. Matplotlib for separate review map."]
notes = "CUSP issue #70. All ten native holes retained; nine presence bounds and one profile-bottom non-detection. Release and permission review remain open. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/70#issuecomment-7442997113. No new release was authorized or created."
"""
import csv
import hashlib
import json
from pathlib import Path
from pyproj import Transformer
HERE=Path(__file__).resolve().parent

def main():
    for name,digest in json.loads((HERE/"input_sha256.json").read_text(encoding="utf-8")).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    rows=list(csv.DictReader((HERE/'extracted_boreholes.csv').open(encoding='utf-8')))
    assert len(rows)==10 and len({r['site_id'] for r in rows})==10
    t=Transformer.from_crs(26908,4326,always_xy=True); out=[]
    for r in rows:
        lon,lat=t.transform(float(r['easting_m']),float(r['northing_m']))
        state=int(r['pf_observed']); assert state in [0,1]
        bottom=round(float(r['observed_bottom_m'])*100,6); assert bottom>0
        assert r['date'] in ['2017-06-13','2017-06-14','2017-06-15']
        out.append(dict(source='Amec_2018_Inuvik',site_id=r['site_id'],lat=lat,lon=lon,date=r['date'],pf_observed=state,
            thaw_depth='',pf_depth='',obs_limit=bottom,method='aug',quality_flag_upper_bound_presence=state==1,
            quality_flag_lower_bound_absence=state==0,quality_flag_obs_limit_profile_bottom=state==0,
            quality_flag_pf_state_assumed=state==1,quality_flag_refusal_or_obstruction_note=r['refusal']=='Yes',
            source_easting_m=r['easting_m'],source_northing_m=r['northing_m'],source_crs='EPSG:26908',
            source_log_pdf_page=r['source_log_pdf_page'],source_coordinate_pdf_page=r['source_coordinate_pdf_page'],
            source_evidence=r['evidence'],source_observed_bottom_m=r['observed_bottom_m']))
    assert sum(r['pf_observed'] for r in out)==9
    with (HERE/'processed_amec_2018_inuvik.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,out[0],lineterminator='\n');w.writeheader();w.writerows(out)
    audit=[dict(r,decision='retained_presence_bound' if r['pf_observed']=='1' else 'retained_profile_bottom_nondetection') for r in rows]
    with (HERE/'processing_audit.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,audit[0],lineterminator='\n');w.writeheader();w.writerows(audit)
    print('Amec_2018_Inuvik: 10 holes; 9 presence bounds; 1 non-detection to 330 cm.')

if __name__=='__main__':main()
