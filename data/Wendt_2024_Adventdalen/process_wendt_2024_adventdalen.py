"""
metadata_schema_version = 1
source_key = "Wendt_2024_Adventdalen"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Wendt et al. (2024), Ground ice contents and InSAR displacements from Adventdalen, Svalbard. https://zenodo.org/records/11187360; associated methods https://doi.org/10.5194/tc-20-1179-2026"
processing_assumptions = ["Use observed September thaw depth, never subsidence-corrected ALT or April core lengths.", "Three sites are single core-position readings; nine are local replicate means centered on individually supplied coring stations (SS/CS). The paper specifies cardinal offsets 10 and 20 m from the core; these are not region centroids.", "Preserve workbook values even where sample count differs from nominal nine in paper; do not fabricate constituent readings."]
temporal_handling = ["Use Thaw depth date (10 or 13 September 2023), not Drill date."]
spatial_handling = ["Twelve individually located coring positions; WGS84 UTM33N EPSG:32633 to WGS84. Mean footprint extends up to20 m from located core, with unknown unavailable replicate-level values."]
manual_steps = ["Inspect Overview and methods section2.2; no manual numeric corrections."]
known_limitations = ["Permafrost state assigned from study context (PA). Only three records are individual readings; nine are local means with source precision retained.", "E3 mean implies more than nominal9 measurements; sample-level data are unavailable in workbook. Mean remains a source-reported station summary; no independent count inferred.", "CC BY4.0 according to Zenodo record."]
external_dependencies = ["openpyxl; pyproj; Python standard library."]
notes = "CUSP issue #90. Staged for maintainer review; no release approval or new version."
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
import openpyxl
from pyproj import Transformer
def main():
    verify();w=openpyxl.load_workbook(HERE/'wendt.xlsx',read_only=True,data_only=True)
    rows=list(w['Overview'].iter_rows(min_row=2,max_row=13,values_only=True));assert len(rows)==12
    t=Transformer.from_crs(32633,4326,always_xy=True);out=[]
    for r in rows:
        site,e,n,drill,depth,thaw,date,correction,alt=r[:9];lon,lat=t.transform(e,n)
        assert abs(thaw+correction-alt)<1e-8 and 0<thaw<250 and 78<lat<79 and 15<lon<17
        summary=site not in ['A1','A4','S5']
        out.append(dict(source=HERE.name,site_id=site,lat=lat,lon=lon,date=date.date().isoformat(),pf_observed=1,thaw_depth=thaw,pf_depth='',obs_limit='',method='tp',quality_flag_pf_state_assumed=True,quality_flag_summary_statistic=summary,quality_flag_coord_site_level=summary,source_core_date=drill.date().isoformat(),source_core_depth_cm=depth,source_subsidence_correction_cm=correction,source_corrected_alt_cm=alt,source_coordinate_easting=e,source_coordinate_northing=n,source_crs=32633,source_local_mean_radius_m=20 if summary else 0,source_nominal_probe_count=5 if site=='T7' else 9 if summary else 1))
    assert sum(r['quality_flag_summary_statistic'] for r in out)==9
    write('processed_wendt_2024_adventdalen.csv',out);print(HERE.name,len(out),'rows,9 local means and3 single readings')
if __name__=='__main__':main()
