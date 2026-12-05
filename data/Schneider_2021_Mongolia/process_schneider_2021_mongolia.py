"""
metadata_schema_version = 1
source_key = "Schneider_2021_Mongolia"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Schneider, Florian; Klinge, Michael; Brodthuhn, Jannik; Peplau, Tino; Sauer, Daniela (2021). Hydrological soil properties control tree regrowth after forest disturbance in the forest steppe of central Mongolia. SOIL 7, 563-584. Table A1. https://doi.org/10.5194/soil-7-563-2021. Date recovery: original authors' conference study doi:10.5194/egusphere-egu2020-21125 and companion field methods doi:10.1002/esp.5116."
processing_assumptions = [
  "Use the 54 original Table A1 soil profiles once each, preserving Yes/No field permafrost labels and measured profile bottom in cm. The table caption explicitly equates the permafrost-table depth with profile depth when permafrost is present.",
  "For 22 Yes profiles, set thaw_depth and pf_depth to the reported boundary depth. These are field observations, not independently established annual maxima.",
  "For 32 No profiles, retain no-detection only to the measured profile bottom. Set obs_limit, leave both detected-depth fields blank, and mark lower_bound_absence and obs_limit_profile_bottom. Bedrock limits do not negate the value of an observed profile or establish absence below bedrock.",
]
temporal_handling = [
  "The paper/table omit profile dates. The original authors' EGU2020 abstract for the same soil-hydrology/regrowth study explicitly dates its two field campaigns to 2017 and 2018; the companion paper dates the same project soil-pit fieldwork to July/August. The earlier abstract has 57 profiles versus 54 in the final published selection; no per-profile year assignment was recovered.",
  "Use 2018-01-30, the exact midpoint of inclusive 2017-07-01 to 2018-08-31 bounds, solely as an assigned date index. DA and DS mark every row. This is not a winter field visit or a claim that every measurement was made in 2018. Preserve earliest/latest dates, possible years and actual July/August season in all-fields provenance. Do not interpret seasonal conditions or sample time-dependent covariates from the assigned month without considering those bounds.",
]
spatial_handling = ["Convert the published degrees/decimal-minute coordinates to WGS84 decimal degrees, preserving their original strings. RC marks the coordinate-format recoding. Do not add precision to the original thousandth-of-a-minute coordinate support."]
manual_steps = ["Original Table A1 workbook retrieved from the SOIL publisher; pinned SHA-256 is checked before processing. Source_evidence.json records the independent date-recovery trail."]
known_limitations = [
  "Individual collection year/month/day remain unknown within the documented two-campaign range. The representative date is an index, not a measured date; those rows must not be treated as January field observations.",
  "Reported No means no permafrost encountered within the actual excavated profile. It does not describe deeper ground. The original table's bedrock/parent-material and disturbance fields are preserved.",
  "Overlap is screened by profile identity, dated support and measurements against existing CUSP sources; no proximity-only removal is performed. See overlap_review.csv and README.md.",
]
external_dependencies = ["Python standard library, openpyxl, pinned Table A1 workbook. Matplotlib/scipy are used by the separate shared review-map and overlap scripts."]
notes = "Issue #55. CC BY 4.0 is stated for the original article/table. Reuse facts are reported for the maintainer's decision, not used to block scientifically supported processing.  Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/55#issuecomment-7443161384. No new release was authorized or created."
"""
import csv
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import openpyxl

HERE=Path(__file__).resolve().parent
SOURCE='Schneider_2021_Mongolia'


def coordinate(value):
    match=re.fullmatch(r'\s*(\d+)[∘°]\s*(\d+(?:\.\d+)?)[′\']\s*',value)
    if not match:raise ValueError(f'Unexpected degree/minute coordinate: {value!r}')
    degree,minute=map(float,match.groups())
    if not 0<=minute<60:raise ValueError(value)
    return degree+minute/60


def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        writer.writeheader();writer.writerows(rows)


def main():
    hashes=json.loads((HERE/'input_sha256.json').read_text(encoding='utf-8'))
    for filename,digest in hashes.items():
        if hashlib.sha256((HERE/filename).read_bytes()).hexdigest()!=digest:raise ValueError('Original workbook bytes changed')
    workbook=openpyxl.load_workbook(HERE/'table_a1.xlsx',read_only=True,data_only=True)
    allrows=list(workbook.active.values);raw=allrows[3:]
    if len(raw)!=54 or [r[1] for r in raw]!=list(range(1,55)):raise ValueError('Unexpected profile inventory')
    earliest=date(2017,7,1);latest=date(2018,8,31);assigned=earliest+(latest-earliest)/2
    assert assigned.isoformat()=='2018-01-30'
    result=[];audit=[]
    for row in raw:
        category,profile,north,east,elev,incline,aspect,bedrock,sediment,pendants,bottom,state,fire,logging,soil=row
        if state not in ('Yes','No') or not isinstance(bottom,(int,float)) or bottom<=0:raise ValueError(f'Unsupported profile {profile}')
        lat,lon=coordinate(north),coordinate(east)
        if not(48<lat<49 and 98<lon<99):raise ValueError('Unexpected study position')
        present=state=='Yes'
        provenance=dict(source_profile_id=profile,source_vegetation_category=category,source_latitude=north,source_longitude=east,
                        source_profile_bottom_cm=bottom,source_permafrost_label=state,source_bedrock=bedrock,source_sediment=sediment,
                        source_disturbance_fire=fire,source_disturbance_logging=logging,source_soil_type=soil,
                        source_date_earliest=earliest.isoformat(),source_date_latest=latest.isoformat(),source_possible_campaign_years='2017;2018',
                        source_field_season='July;August',date_basis='Assigned midpoint of two-campaign uncertainty range; not a winter visit')
        record=dict(source=SOURCE,site_id=f'{category}_{profile:02d}',lat=lat,lon=lon,date=assigned.isoformat(),pf_observed=int(present),
                    thaw_depth=bottom if present else '',pf_depth=bottom if present else '',obs_limit='' if present else bottom,method='pit',
                    quality_flag_lower_bound_absence=not present,quality_flag_obs_limit_profile_bottom=not present,
                    quality_flag_refusal_or_obstruction_note=(not present and 'bedrock' in str(sediment).lower()),
                    quality_flag_date_assigned=True,quality_flag_date_source_approximate=True,quality_flag_source_unit_or_code_recoded=True,**provenance)
        result.append(record);audit.append(dict(provenance,decision='retained_reported_boundary' if present else 'retained_no_detection_to_profile_bottom'))
    if sum(r['pf_observed'] for r in result)!=22:raise ValueError('Permafrost-label counts changed')
    write('processed_schneider_2021_mongolia.csv',result);write('processing_audit.csv',audit)
    depths=[r['thaw_depth'] for r in result if r['pf_observed']];limits=[r['obs_limit'] for r in result if not r['pf_observed']]
    stats=dict(retained=len(result),detections=22,non_detections=32,unique_coordinate_pairs=len({(r['lat'],r['lon']) for r in result}),
               date_index=assigned.isoformat(),actual_campaign_years=[2017,2018],actual_campaign_months=['July','August'],
               earliest_possible_date=earliest.isoformat(),latest_possible_date=latest.isoformat())
    for field in ['pf_depth','thaw_depth','obs_limit']:
        values=[float(r[field]) for r in result if r[field]!=''];stats[field]=dict(n=len(values),min_cm=min(values),max_cm=max(values))
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
    print(f'{SOURCE}:54 profiles;22 detections ({min(depths)}–{max(depths)}cm),32 no-detections to profile bottom ({min(limits)}–{max(limits)}cm). Assigned date is only a two-campaign index.')


if __name__=='__main__':main()
