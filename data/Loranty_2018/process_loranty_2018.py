"""
metadata_schema_version = 1
source_key = "Loranty_2018"
release_clearance = "deferred"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Loranty, Michael M. (2018). Larch understory vegetation and code, v2.0. Zenodo DOI 10.5281/zenodo.1146037; original GitHub mloranty/lichen_pft commit 67fb5286f3e20d983f9a97723fe79b1b963b60f8. Paper DOI 10.1371/journal.pone.0194014."
processing_assumptions = ["Extract 72 plot/date mean thaw depths from paired north/south readings, preserving individual plot identity and dates. The paired-probe summary itself is acceptable; each physical plot still needs a supported location. Write only deferred_observations.csv.", "The 15 missing flux-table depths remain missing. The 192 separate transect depths remain audited with unresolved calendar-year linkage."]
temporal_handling = ["Keep actual 2013 calendar dates from the flux table. The 192 separate transect depths have no date in their files. The paper says mid-July but does not explicitly assign a calendar year to that separate survey; audit them without inventing a date or transferring individual flux dates."]
spatial_handling = ["Remove the arbitrary midpoint of the 20 Webb companion-study sites. Those sites define a sampled envelope, not the flux-plot positions.", "Original Loranty Figure 1 marks one flux/soil-temperature stand. Methods section 2.2 describes15 separate0.25 square metre flux plots about 20 m from soil-temperature plots, but provides no per-plot positions, arrangement or bearings. A map of that stand does not reconstruct each flux plot. Canonical lat/lon stay blank; all 72 otherwise usable means are held."]
manual_steps = ["Checked original paper Figure 1 caption and section 2.2 plus pinned original repository files. Preserve prior Webb coordinate transcription as recovery evidence, never use its envelope center for observations."]
known_limitations = ["Revisit when individual flux-plot positions or mapped/documented geometry are recovered. Mapping the single yellow stand marker alone would still assign one representative point to 15 distinct plots.", "192 separate transect depths also require calendar-year linkage. This is independent of the coordinate failure; no publication year is assigned."]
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
 raw=list(csv.DictReader((HERE/'met.flux.csv').open(newline='')));assert len(raw)==87
 out=[];audit=[];keys=set()
 for i,r in enumerate(raw,2):
  missing=r['td']=='NA';day=datetime.strptime(r['date'],'%m/%d/%y').date().isoformat();assert day.startswith('2013-')
  audit.append(dict(source_file='met.flux.csv',source_row=i,site_id=r['plot'],date=day,thaw_depth_cm=r['td'],decision='missing_depth' if missing else 'held_missing_individual_plot_coordinate'))
  if missing:continue
  depth=float(r['td']);assert depth>0 and abs(depth-(float(r['td1'])+float(r['td2']))/2)<=0.05000001
  key=(r['plot'],day);assert key not in keys;keys.add(key)
  out.append(dict(source='Loranty_2018',site_id=r['plot'],date=day,lat='',lon='',pf_observed=1,thaw_depth=depth,pf_depth='',obs_limit='',method='tp',quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_summary_statistic=True,quality_flag_pf_state_assumed=True,source_row=i,source_td1_cm=r['td1'],source_td2_cm=r['td2'],source_vegetation_code=r['veg.type'],coordinate_support='individual flux-plot position unresolved; no coordinate assigned'))
 for j in range(1,5):
  rr=list(csv.DictReader((HERE/f'Thaw depth LT{j}').open()));assert len(rr)==48
  for i,r in enumerate(rr,2):audit.append(dict(source_file=f'Thaw depth LT{j}',source_row=i,site_id=r['transect']+'_'+r['distance'],date='',thaw_depth_cm=r['thaw_depth'],decision='unresolved_separate_survey_year'))
 assert len(out)==72 and len(audit)==279
 assert not list(HERE.glob('processed_*.csv')), 'Deferred source must not have build-discoverable output'
 for name,rows in [('deferred_observations.csv',out),('processing_audit.csv',audit)]:
  with (HERE/name).open('w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 print('Loranty_2018:0 eligible;72 paired-probe means held without individual plot coordinates;15 missing;192 separate transect depths audited with unresolved survey year')
if __name__=='__main__':main()
