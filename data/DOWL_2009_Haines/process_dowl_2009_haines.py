"""
metadata_schema_version = 1
source_key = "DOWL_2009_Haines"
release_clearance = "approved"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''DOWL HKM (2009), Geotechnical Report: Haines Highway,
Mileposts 3.5 to 25.3, January 2009, Alaska DOT&PF Project 68606.
https://dot.alaska.gov/sereg/projects/haines_hwy/assets/GEOTECH_REPORT042114.pdf'''
processing_assumptions = [
  "The report explicitly says no permafrost was encountered in any test boring (PDF p15). Each actual boring log with a positive measured bottom therefore supports a bounded non-detection, not unlimited absence.",
  "Audit all 95 dated hollow-stem-auger logs supplied in Appendix B; retain the eight with individual map positions. Never assign the drilling bottom to thaw_depth or pf_depth. Convert reported feet exactly using 30.48 cm/ft, retain native station and offset.",
  "Seasonally frozen material in April logs is not relabelled permafrost; the original report's permafrost interpretation governs. Boulder refusal bounds the observation rather than excluding it.",
  "The 21 pit logs are separately audited: one is headed HOLE #138 but its method says Test Pit. The explicit no-permafrost summary refers to test borings, so it is not silently extended to pits.",
]
temporal_handling = ["Preserve the exact original drilling dates, 2005-2006. All extracted start/end dates agree; source report year is not substituted."]
spatial_handling = ["Retain eight individually mapped native boring symbols from original sheets37-42. Original north arrows,400 ft scale, labelled station matchlines and georeferenced historical DGGS roof controls support approximate positions, with 75 m analyst uncertainty and CI/CF/FE.", "Hold 87 otherwise usable dated borings without recovered individual positions. Preserve native station/offset and log evidence in audit. Do not use the report corridor, milepost14 or a modern road center as their coordinate."]
manual_steps = ["Extract actual dated profiles, bottoms, methods, station/offset and field notes from original Appendix B. Digitize eight original map symbols and north/scale/matchline controls. No complete copyrighted report is redistributed."]
known_limitations = ["The actual supplied appendix has95 auger logs and 21 test pits, not106 actual boring logs. Eleven narrative-only borings are not manufactured.21 pits remain excluded because the explicit no-permafrost summary addresses borings.", "Locations were not surveyed; the eight recovered map positions are eligible despite75 m uncertainty because each maps a specific native hole.87 held borings require further original-plan georeferencing; corridor support fails the individual-coordinate rule.", "Reuse evidence remains needs_review; raw report is not redistributed."]
external_dependencies = ["Python standard library; numpy; pyproj. Matplotlib/Pillow for separate review/control maps. Original PDF and DGGS WMS only needed to independently reproduce visual source checks."]
notes = "CUSP issue #72. Every retained observation is a bounded non-detection. Exact unknown permafrost/thaw depths remain empty. Eight individually mapped borings are retained;87 coordinate-held borings remain in audit. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/72#issuecomment-7442982949. No new release was authorized or created."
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

def write_statistics(rows, audit):
    from statistics import median
    stats=dict(retained=len(rows),coordinate_pairs=len({(r['lat'],r['lon']) for r in rows}),
               date_min=min(r['date'] for r in rows),date_max=max(r['date'] for r in rows),
               held_missing_individual_coordinate=87,
               bounded_nondetections=sum(r['pf_observed']==0 for r in rows),
               decisions={d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})
    for field in ['thaw_depth','pf_depth','obs_limit']:
        values=[float(r[field]) for r in rows if r[field]!='']
        stats[field]=dict(n=len(values),min_cm=min(values) if values else None,
                          median_cm=median(values) if values else None,max_cm=max(values) if values else None)
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')


def main():
    for name,digest in json.loads((HERE/"input_sha256.json").read_text(encoding="utf-8")).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    mapped=mapped_coordinates(); rows=list(csv.DictReader((HERE/'extracted_profiles.csv').open(encoding='utf-8')))
    assert len(rows)==116 and len({r['site_id'] for r in rows})==116
    out=[];audit=[]
    for r in rows:
        site=r['site_id'];is_boring=r['source_log_type']=='test_boring';a=dict(r,decision='excluded_test_pit' if not is_boring else 'retained_individually_mapped' if site in mapped else 'held_missing_individual_boring_coordinate');audit.append(a)
        if not is_boring:continue
        assert r['source_method']=='Hollow-Stem Auger' and float(r['bottom_ft'])>0
        point=mapped.get(site);precise=point is not None
        if not precise:continue
        out.append(dict(source='DOWL_2009_Haines',site_id=site,lat=point['lat'],lon=point['lon'],date=r['date'],pf_observed=0,
            thaw_depth='',pf_depth='',obs_limit=round(float(r['bottom_ft'])*30.48,8),method='aug',quality_flag_lower_bound_absence=True,
            quality_flag_obs_limit_profile_bottom=True,quality_flag_refusal_or_obstruction_note=r['refusal']=='True',
            quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_coord_site_level=not precise,
            quality_flag_figure_extracted=precise,source_bottom_ft=r['bottom_ft'],source_station=r['station'],source_offset=r['offset'],
            source_log_pdf_page=r['source_pdf_page'],source_plan_sheet=point['source_plan_sheet'],source_map_pdf_page=point['source_map_pdf_page'],
            coordinate_support='digitized native boring on original plan',
            estimated_horizontal_support_radius_m=75,
            source_seasonal_frozen_description=r['uppercase_frozen_description'],source_pf_statement_pdf_page=15))
    assert len(out)==8 and all(not r['quality_flag_coord_site_level'] for r in out)
    assert sum(r['decision']=='held_missing_individual_boring_coordinate' for r in audit)==87
    write('processed_dowl_2009_haines.csv',out);write('processing_audit.csv',audit)
    write_statistics(out,audit)
    print('DOWL_2009_Haines: 8 individually mapped bounded borehole non-detections; 87 held without individual coordinates. 21 pits separately audited.')

if __name__=='__main__':main()
