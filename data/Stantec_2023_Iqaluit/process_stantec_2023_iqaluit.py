"""
metadata_schema_version = 1
source_key = "Stantec_2023_Iqaluit"
release_clearance = "approved"
permission_basis = "needs_review"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''Stantec Consulting Ltd. (2023), Geotechnical Investigation,
Lift Station #1, Septage Receiving Station and Lower Iqaluit Sewer Upgrades,
Iqaluit, Nunavut. Project 1101000074, February 2023; fieldwork September 2022.
https://iqaluit.ca/sites/default/files/attachments/720060_-_lower_sewer_-_2024-rft-066_-_part_vi_-_reportspdf_0.pdf'''
processing_assumptions = [
  "Four eastern holes have no frozen ground in the report's explicit summary and full logs. Keep bounded non-detections to individual measured bottoms, not unlimited absence.",
  "BH22-05 deep profile, BH22-07 and BH22-08 explicitly log frost. Retain contextual permafrost presence (PA) with unknown exact boundary (UB); sample interval edges are not exact depths.",
  "BH22-06 only says possible/likely frost, so its state remains unresolved. The shallow BH22-05 print repeats the same ID and is audited rather than treated as a separate absence.",
]
temporal_handling = ["Only September 2022 is reported for drilling. Assign 15 September with DA/DS and preserve September 1-30 bounds; environmental visits are not substituted for drilling dates."]
spatial_handling = [
  "Digitize eight red borehole symbols from original PDF p22 rendered at 130 dpi (2210 by 1430 px). Fit an affine transform against four identifiable building centers on georeferenced Esri imagery; keep a fifth building as an independent check.",
  "Source image positions and public tile reference pixels, mosaic georeference, fit residuals, independent check and 25 m conservative analyst location uncertainty are preserved. Coordinates are approximate, not surveyed, with CI/CF/FE.",
]
manual_steps = ["Transcribe original profile bottoms and frost wording from PDF pp27-38; digitize original plan and reference imagery feature centers into compact CSV inputs. Full copyrighted reports/imagery are not redistributed; URLs and digests are preserved."]
known_limitations = [
  "Air-blast rotary drilling may melt frost and the method is mapped to unknown/MU. Frozen-ground observations rely on the report's permafrost setting; thermal persistence is not independently established.",
  "An exact permafrost-table or thaw depth cannot be recovered from mixed sample interval descriptions. Investigation depth is not interpreted as a boundary.",
  "Appendix A requires Stantec/client consent for third-party use. Stage scientific facts with needs_review and report this restriction to the maintainer; no report PDF is redistributed.",
]
external_dependencies = ["Python standard library; numpy; pyproj. Matplotlib/Pillow for separate map/control reproduction."]
notes = "CUSP issue #71. Seven retained native holes, one uncertain-state hole and one repeated shallow print audited. Permission and release decisions remain with maintainer. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/71#issuecomment-7442990674. No new release was authorized or created."
"""
import csv
import json
import hashlib
from pathlib import Path
import numpy as np
from pyproj import Transformer
HERE=Path(__file__).resolve().parent

def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)

def coordinates():
    controls=list(csv.DictReader((HERE/'coordinate_controls.csv').open(encoding='utf-8')))
    A=np.array([[1,float(r['source_x_px']),float(r['source_y_px'])] for r in controls]); refs=np.array([[float(r['reference_x_px']),float(r['reference_y_px'])] for r in controls])
    use=np.array([r['role']=='fit' for r in controls]); matrix=np.linalg.lstsq(A[use],refs[use],rcond=None)[0]
    geo=json.loads((HERE/'imagery_georeference.json').read_text()); t=Transformer.from_crs(3857,4326,always_xy=True)
    def project(x,y):
        a,b=np.array([1,float(x),float(y)])@matrix
        return t.transform(geo['mercator_left']+a*geo['pixel_size_mercator_m'],geo['mercator_top']-b*geo['pixel_size_mercator_m'])
    residuals=np.linalg.norm(A@matrix-refs,axis=1)*geo['pixel_size_mercator_m']*np.cos(np.deg2rad(63.7454))
    assert max(residuals[use])<2 and max(residuals[~use])<10
    report=dict(affine_source_pixels_to_reference_pixels=matrix.tolist(),fit_residual_ground_m=residuals[use].tolist(),independent_check_ground_m=residuals[~use].tolist(),analyst_horizontal_uncertainty_m=25,
                uncertainty_note='Conservative estimate including source imagery alignment, manual feature/symbol centers and approximate plan; not a survey confidence interval.')
    (HERE/'coordinate_fit.json').write_text(json.dumps(report,indent=2)+'\n')
    return project

def main():
    for name,digest in json.loads((HERE/"input_sha256.json").read_text(encoding="utf-8")).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    project=coordinates(); rows=list(csv.DictReader((HERE/'extracted_profiles.csv').open(encoding='utf-8'))); assert len(rows)==9
    out=[];audit=[]
    for r in rows:
        lon,lat=project(r['map_x_px'],r['map_y_px']); a=dict(r,lat=lat,lon=lon,estimated_horizontal_uncertainty_m=25);audit.append(a)
        if r['decision']!='retained':continue
        state=int(r['pf_observed']);bottom=float(r['bottom_m'])*100
        out.append(dict(source='Stantec_2023_Iqaluit',site_id=r['site_id'],lat=lat,lon=lon,date='2022-09-15',pf_observed=state,
            thaw_depth='',pf_depth='',obs_limit=round(bottom,6),method='unknown',quality_flag_upper_bound_presence=state==1,
            quality_flag_lower_bound_absence=state==0,quality_flag_obs_limit_profile_bottom=state==0,quality_flag_pf_state_assumed=state==1,
            quality_flag_date_assigned=True,quality_flag_date_source_approximate=True,quality_flag_coord_lookup_or_interpolated=True,
            quality_flag_coord_source_flagged=True,quality_flag_figure_extracted=True,quality_flag_method_approximate_or_unknown=True,
            quality_flag_refusal_or_obstruction_note=r['site_id'] not in ['BH22-01','BH22-02'],
            source_date_start='2022-09-01',source_date_end='2022-09-30',source_date_precision='month',source_profile_id=r['profile_id'],
            source_method='rotary air blast',source_log_pdf_pages=r['source_pdf_pages'],source_coordinate_pdf_page=22,
            estimated_horizontal_uncertainty_m=25,source_observed_bottom_m=r['bottom_m'],source_evidence=r['evidence']))
    assert len(out)==7 and sum(r['pf_observed'] for r in out)==3 and len({r['site_id'] for r in out})==7
    write('processed_stantec_2023_iqaluit.csv',out);write('processing_audit.csv',audit)
    print('Stantec_2023_Iqaluit: 7 retained holes; 3 presence bounds, 4 non-detections. One uncertain hole and one repeated shallow print audited.')

if __name__=='__main__':main()
