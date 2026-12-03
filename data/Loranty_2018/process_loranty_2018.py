"""
metadata_schema_version = 1
source_key = "Loranty_2018"
release_clearance = "needs_review"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = "Loranty, Michael M. (2018). Larch understory vegetation and code, v2.0. Zenodo DOI 10.5281/zenodo.1146037; original GitHub mloranty/lichen_pft commit 67fb5286f3e20d983f9a97723fe79b1b963b60f8. Paper DOI 10.1371/journal.pone.0194014."
processing_assumptions = ["Retain 72 plot-date mean thaw depths from paired north/south metal-rod readings in met.flux.csv; SS marks those source means. Verify each mean against the two original readings. Do not duplicate the same observations from workbook met sheet.", "The paper describes firm rod resistance and continuous-permafrost study context; PA preserves this frozen-front interpretation without independently testing two-year persistence. No annual maximum or persistent permafrost-table depth is assigned."]
temporal_handling = ["Keep actual 2013 calendar dates from the flux table. The 192 separate transect depths have no date in their files. The paper says mid-July but does not explicitly assign a calendar year to that separate survey; audit them without inventing a date or transferring individual flux dates."]
spatial_handling = ["Use a coarse Y4 watershed representative coordinate, the center of the published 20-site latitude/longitude envelope in Webb et al. 2017 Table 1 (DOI 10.5194/bg-14-4279-2017), explicitly cited for this watershed in the Loranty paper. Loranty Figure 1 and methods place all flux plots in one Y4 stand. CS/CI/CF mark watershed-level support; this is neither a flux-plot GPS position nor the Cherskii town coordinate.", "Preserve every published control point in y4_published_sites.csv. The sample envelope is not a surveyed watershed boundary or guaranteed error bound. No 30-m position or reconstructed individual plot position is claimed."]
manual_steps = ["Transcribe 20 original Webb Table 1 coordinate pairs from the publisher PDF, checked against the published table; the processor calculates the envelope center reproducibly. Inspect original Loranty Figure 1 to verify Y4 identity, but do not claim an unverified image registration."]
known_limitations = ["All retained records share coarse watershed support; plot IDs and vegetation groups remain distinct. Do not treat the map point as a surveyed stand position.", "192 transect depths remain in the audit because their separate survey calendar year is not established, despite inspection of repository files, paper methods/results and figure caption. This is a temporal evidence gap, not a reuse veto.", "FireALT's other Loranty campaign at approximately 69.47 N,162.1 E is distinct. Compare all baseline data by dated position and original campaign identity; no proximity-only deletion."]
external_dependencies = ["Python standard library; pinned original source files and coordinate transcription. Separate map/overlap checks use repository helpers."]
notes = "Issue #73. Zenodo labels the archived software release other-open without a specific measurement-data license. Paper is CC BY and explicitly links this repository. Report that distinction for the maintainer's reuse decision; it does not block extraction or staging. No upstream analysis software or full copyrighted report is copied."
"""
from pathlib import Path
import csv,hashlib,json
from datetime import datetime
HERE=Path(__file__).resolve().parent
def main():
 for n,h in json.loads((HERE/'input_sha256.json').read_text()).items():assert hashlib.sha256((HERE/n).read_bytes()).hexdigest()==h,n
 pp=list(csv.DictReader((HERE/'y4_published_sites.csv').open()));assert len(pp)==20
 lat=(min(float(p['latitude']) for p in pp)+max(float(p['latitude']) for p in pp))/2
 lon=(min(float(p['longitude']) for p in pp)+max(float(p['longitude']) for p in pp))/2
 raw=list(csv.DictReader((HERE/'met.flux.csv').open(newline='')));assert len(raw)==87
 out=[];audit=[];keys=set()
 for i,r in enumerate(raw,2):
  missing=r['td']=='NA';day=datetime.strptime(r['date'],'%m/%d/%y').date().isoformat();assert day.startswith('2013-')
  audit.append(dict(source_file='met.flux.csv',source_row=i,site_id=r['plot'],date=day,thaw_depth_cm=r['td'],decision='missing_depth' if missing else 'retained_mean'))
  if missing:continue
  depth=float(r['td']);assert depth>0 and abs(depth-(float(r['td1'])+float(r['td2']))/2)<=0.05000001
  key=(r['plot'],day);assert key not in keys;keys.add(key)
  out.append(dict(source='Loranty_2018',site_id=r['plot'],date=day,lat=lat,lon=lon,pf_observed=1,thaw_depth=depth,pf_depth='',obs_limit='',method='tp',quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_summary_statistic=True,quality_flag_pf_state_assumed=True,source_row=i,source_td1_cm=r['td1'],source_td2_cm=r['td2'],source_vegetation_code=r['veg.type'],coordinate_support='Y4 watershed representative; individual stand/plot position unknown'))
 for j in range(1,5):
  rr=list(csv.DictReader((HERE/f'Thaw depth LT{j}').open()));assert len(rr)==48
  for i,r in enumerate(rr,2):audit.append(dict(source_file=f'Thaw depth LT{j}',source_row=i,site_id=r['transect']+'_'+r['distance'],date='',thaw_depth_cm=r['thaw_depth'],decision='unresolved_separate_survey_year'))
 assert len(out)==72 and len(audit)==279
 for name,rows in [('processed_loranty_2018.csv',out),('processing_audit.csv',audit)]:
  with (HERE/name).open('w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 print('Loranty_2018:72 measured paired-probe means;15 missing;192 separate transect depths audited with unresolved survey year')
if __name__=='__main__':main()
