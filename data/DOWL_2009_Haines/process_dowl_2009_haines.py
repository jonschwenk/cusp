"""
metadata_schema_version = 1
source_key = "DOWL_2009_Haines"
release_clearance = "needs_review"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = '''DOWL HKM (2009), Geotechnical Report: Haines Highway,
Mileposts 3.5 to 25.3, January 2009, Alaska DOT&PF Project 68606.
https://dot.alaska.gov/sereg/projects/haines_hwy/assets/GEOTECH_REPORT042114.pdf'''
processing_assumptions = [
  "The report explicitly says no permafrost was encountered in any test boring (PDF p15). Each actual boring log with a positive measured bottom therefore supports a bounded non-detection, not unlimited absence.",
  "Retain all 95 dated hollow-stem-auger logs supplied in Appendix B. Never assign the drilling bottom to thaw_depth or pf_depth. Convert reported feet exactly using 30.48 cm/ft, retain native station and offset.",
  "Seasonally frozen material in April logs is not relabelled permafrost; the original report's permafrost interpretation governs. Boulder refusal bounds the observation rather than excluding it.",
  "The 21 pit logs are separately audited: one is headed HOLE #138 but its method says Test Pit. The explicit no-permafrost summary refers to test borings, so it is not silently extended to pits.",
]
temporal_handling = ["Preserve the exact original drilling dates, 2005-2006. All extracted start/end dates agree; source report year is not substituted."]
spatial_handling = [
  "Eight native boring symbols on sheets 37-42 are recovered using an identifiable east-bank roof in georeferenced DGGS 2014 imagery, the original map's 400 ft/200 px scale and north axes, and shared labelled station matchlines. Preserve controls, independent roof checks, 75 m analyst uncertainty and CI/CF/FE.",
  "For the other 87 borings, native individual map positions are not yet recovered. Use explicitly named corridor representative support: Alaska DOT Haines Highway milepost 14, OBJECTID 3394, represents the report's entire MP3.5-25.3 corridor. CS/CI/CF and a 20 km support radius clearly distinguish this from individual hole coordinates. Do not interpret their shared location as co-located borings or mapped permafrost absence throughout that corridor.",
]
manual_steps = ["Extract actual dated profiles, bottoms, methods, station/offset and field notes from original Appendix B. Digitize eight original map symbols and north/scale/matchline controls. No complete copyrighted report is redistributed."]
known_limitations = [
  "The narrative says 43 Phase I plus 63 Phase II borings, but the actual supplied appendix contains 95 auger logs (43 from 2005 and 52 from 2006) plus 21 pits. Eleven narrative-only borings are not manufactured; actual raw log accounting is preserved.",
  "The source says hole positions were not surveyed. Eight recovered map locations are approximate; 87 records have corridor-level spatial support and cannot support fine-scale spatial analyses.",
  "Prior investigations cited in the report are not included as new observations. Only actual 2005/2006 logs are retained. Undrilled ND symbols and unexcavated NE pits are not records.",
  "No specific factual-extraction prohibition was identified in the public report, but no general open-data license is asserted. Release/permission clearance remains needs_review for maintainer decision. DGGS imagery terms apply only to the control imagery, not to the engineering report.",
]
external_dependencies = ["Python standard library; numpy; pyproj. Matplotlib/Pillow for separate review/control maps. Original PDF and DGGS WMS only needed to independently reproduce visual source checks."]
notes = "CUSP issue #72. Every retained observation is a bounded non-detection. Exact unknown permafrost/thaw depths remain empty. All 95 usable actual boring logs are represented; shared corridor support is explicit."
"""
import csv,json
import hashlib
import json
from pathlib import Path
import numpy as np
from pyproj import Transformer,Geod
HERE=Path(__file__).resolve().parent

def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)

def mapped_coordinates():
    c=json.loads((HERE/'plan_coordinate_controls.json').read_text()); ref=c['reference_imagery'];bbox=ref['bbox_wgs84'];width,height=ref['dimensions_px']
    to=Transformer.from_crs(4326,26908,always_xy=True);back=Transformer.from_crs(26908,4326,always_xy=True)
    def ground(pixel):
        x,y=pixel;return np.array(to.transform(bbox[0]+x*(bbox[2]-bbox[0])/width,bbox[3]-y*(bbox[3]-bbox[1])/height))
    def project(sheet,base,origin,x,y):
        n=np.array(c['sheets'][str(sheet)]['north_axis_delta_px'],dtype=float);n/=np.linalg.norm(n);e=np.array([-n[1],n[0]])
        delta=np.array([float(x),float(y)])-origin
        return base+c['map_scale_metres_per_pixel']*np.array([delta@e,delta@n])
    bases={41:ground(c['anchor']['reference_pixel'])}; origins={41:np.array(c['anchor']['source_pixel'])};stations={}
    for sheet in [41,40,42,39,38,37]:
        s=c['sheets'][str(sheet)]
        if sheet!=41:bases[sheet]=stations[s['anchor_station']];origins[sheet]=np.array(s['anchor_pixel'])
        for key,xy in s.get('anchors',{}).items():stations[key]=project(sheet,bases[sheet],origins[sheet],*xy)
    checks=[]
    for r in c['independent_roof_checks']:
        sheet=r['plan_sheet'];pred=project(sheet,bases[sheet],origins[sheet],*r['source_pixel']);actual=ground(r['reference_pixel'])
        checks.append(dict(feature=r['feature'],residual_m=float(np.linalg.norm(pred-actual))))
    assert max(r['residual_m'] for r in checks)<25,checks
    (HERE/'coordinate_checks.json').write_text(json.dumps(dict(independent_roof_checks=checks,estimated_horizontal_uncertainty_m=c['analyst_horizontal_uncertainty_m'],station_matchline_wgs84={k:back.transform(*v) for k,v in stations.items()}),indent=2)+'\n')
    mapped={}
    for r in csv.DictReader((HERE/'digitized_boreholes.csv').open(encoding='utf-8')):
        sheet=int(r['plan_sheet']);lon,lat=back.transform(*project(sheet,bases[sheet],origins[sheet],r['map_x_px'],r['map_y_px']))
        mapped[r['site_id']]=dict(lon=lon,lat=lat,source_plan_sheet=sheet,source_map_pdf_page=r['source_pdf_page'])
    assert len(mapped)==8
    return mapped

def main():
    for name,digest in json.loads((HERE/"input_sha256.json").read_text(encoding="utf-8")).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    mapped=mapped_coordinates();support=json.loads((HERE/'corridor_representative.json').read_text());reference=support['feature']['geometry']; rows=list(csv.DictReader((HERE/'extracted_profiles.csv').open(encoding='utf-8')))
    assert len(rows)==116 and len({r['site_id'] for r in rows})==116
    out=[];audit=[]
    for r in rows:
        site=r['site_id'];is_boring=r['source_log_type']=='test_boring';a=dict(r);audit.append(a)
        if not is_boring:continue
        assert r['source_method']=='Hollow-Stem Auger' and float(r['bottom_ft'])>0
        point=mapped.get(site);precise=point is not None
        if not precise:point=dict(lon=reference['x'],lat=reference['y'],source_plan_sheet='',source_map_pdf_page='')
        out.append(dict(source='DOWL_2009_Haines',site_id=site,lat=point['lat'],lon=point['lon'],date=r['date'],pf_observed=0,
            thaw_depth='',pf_depth='',obs_limit=round(float(r['bottom_ft'])*30.48,8),method='aug',quality_flag_lower_bound_absence=True,
            quality_flag_obs_limit_profile_bottom=True,quality_flag_refusal_or_obstruction_note=r['refusal']=='True',
            quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_coord_site_level=not precise,
            quality_flag_figure_extracted=precise,source_bottom_ft=r['bottom_ft'],source_station=r['station'],source_offset=r['offset'],
            source_log_pdf_page=r['source_pdf_page'],source_plan_sheet=point['source_plan_sheet'],source_map_pdf_page=point['source_map_pdf_page'],
            coordinate_support='digitized native boring on original plan' if precise else support['support_name'],
            estimated_horizontal_support_radius_m=75 if precise else support['analyst_horizontal_support_radius_m'],
            source_seasonal_frozen_description=r['uppercase_frozen_description'],source_pf_statement_pdf_page=15))
    assert len(out)==95 and sum(not r['quality_flag_coord_site_level'] for r in out)==8
    assert sum(r['date'].startswith('2005') for r in out)==43
    write('processed_dowl_2009_haines.csv',out);write('processing_audit.csv',audit)
    print('DOWL_2009_Haines: 95 bounded borehole non-detections; 8 map positions and 87 explicit corridor positions. 21 pits separately audited.')

if __name__=='__main__':main()
