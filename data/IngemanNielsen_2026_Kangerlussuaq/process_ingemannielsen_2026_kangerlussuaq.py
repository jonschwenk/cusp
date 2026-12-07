"""
metadata_schema_version = 1
source_key = "IngemanNielsen_2026_Kangerlussuaq"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Ingeman-Nielsen,T., Abrahamsen,A.B. and Foged,N.N.(2026). Kangerlussuaq Historical Borehole Database,v1. https://doi.org/10.11583/dtu.33328359.v1"
processing_assumptions = ["Frost sheet explicitly defines From as frost table OR uppermost frozen sample; To is plotting extent often set to hole bottom and is never interpreted as frozen-boundary depth.", "Positive Exact readings in June-September retain observed thaw depth with PA. Winter/October and Not Exact observations retain presence with PA/UB at uppermost frozen observation, not exact permafrost-table depth or annual ALT.", "Do not infer absence from nd, blank, or no frost indicated. Only TP#1 explicitly says did not reach frost; retain bounded non-detection to its known pit bottom.", "Hold records whose notes doubt frost or only indicate possible ice at drilling refusal; no assumed correction of discrepancies between normalized numeric and free-text depths."]
temporal_handling = ["Use individual drilling start/end bounds. For multi-day ranges assign midpoint with DA/DS; do not present drilling start as exact thaw-measurement day. No publication dates substituted; winter frost is not summer ALT."]
spatial_handling = ["Use individual supplied Easting/Northing/EPSG; source says mapped, surveyed, or reconstructed using runway stationing/offsets. CI/CF acknowledge mixed source reconstruction. Six holes lack coordinates, all have unknown thermal state. Report section3.3 documents reconstruction and gives±2m for georeferenced maps specifically, not every source position."]
manual_steps = ["Read workbook Explanation definitions and notes; compare normalized depths with free-text notes. Maintainer supplied the blocked technical report. Read PDF17,26,51,55,63,68,101,103; compact report_interpretation.json records original SHA256 and row-specific overrides. Workbook itself is verified against Figshare MD5."]
known_limitations = ["Permafrost presence assigned from frozen-ground observations in source regional permafrost context (PA), not independent two-year thermal monitoring.", "Exact frost-table depth is not automatically permafrost-table depth or annual maximum thaw. Report confirms2016-02/03 frost tables, actual2005-01 observation date, and ice-free saline cryotic2005-04. Winter cases remain bounded presence only. Saline2005-04 has no physical thaw depth; preserve contextual cryotic presence with TI/PA/UB to assessed5m profile.", "CC BY4.0."]
external_dependencies = ["openpyxl; pyproj; Python standard library."]
notes = "CUSP issue #88. Staged for maintainer review; no release approval or new version."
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
    verify();w=openpyxl.load_workbook(HERE/'kangerlussuaq.xlsx',read_only=True,data_only=True)
    meta=json.loads((HERE/'kangerlussuaq.json').read_text());assert hashlib.md5((HERE/'kangerlussuaq.xlsx').read_bytes()).hexdigest()==meta['files'][0]['computed_md5']
    holes={r[0]:r for r in w['Borehole_Info'].iter_rows(min_row=2,max_row=161,values_only=True)};assert len(holes)==160
    frost={r[0]:r for r in w['Frost'].iter_rows(min_row=2,max_row=149,values_only=True) if r[0]};assert len(frost)==148
    out=[];audit=[]
    for site,b in holes.items():
        f=frost.get(site);reason='retained';d=f[1] if f else None;note=str(f[4]).strip() if f else '';text=str(f[5] or '') if f else '';date=b[16]
        if not isinstance(b[1],(int,float)) or not isinstance(b[2],(int,float)):reason='individual_coordinate_missing'
        elif not hasattr(date,'date'):reason='measurement_date_missing'
        elif site not in ['KAN2016-02','KAN2016-03'] and ('doubtful' in text.lower() or 'indications of ice' in text.lower()):reason='uncertain_frozen_detection'
        elif site!='TP#1' and (not isinstance(d,(int,float)) or d<=0):reason='no_positive_frozen_detection'
        elif site!='TP#1' and note not in ['Exact','Not Exact']:reason='unresolved_frost_code'
        audit.append(dict(site_id=site,frost_from_m=d if d is not None else '',frost_to_plotting_m=f[3] if f and f[3] is not None else '',frost_code=note,frost_notes=text,date=str(date),easting=b[1] or '',northing=b[2] or '',decision=reason))
        if reason!='retained':continue
        end=b[17] if hasattr(b[17],'date') else date
        assigned=end.date()!=date.date()
        observed_date=date.date()+(end.date()-date.date())//2
        if site=='KAN2005-01':observed_date=end.date();assigned=False # Report PDF26 and101 explicitly29July2005.
        lon,lat=Transformer.from_crs(int(b[3]),4326,always_xy=True).transform(b[1],b[2]);assert 66<lat<68 and -52<lon<-50
        absent=site=='TP#1';exact=not absent and ((note=='Exact' and 6<=date.month<=9) or site in ['KAN2016-02','KAN2016-03']) and site!='KAN2005-04'
        limit=float(b[12])*100 if absent else '' if exact else 500 if site=='KAN2005-04' else d*100
        assert not absent or limit>0
        out.append(dict(source=HERE.name,site_id=site,lat=lat,lon=lon,date=observed_date.isoformat(),quality_flag_date_assigned=assigned,quality_flag_date_source_approximate=assigned,source_date_start=date.date().isoformat(),pf_observed=0 if absent else 1,thaw_depth=d*100 if exact else '',pf_depth='',obs_limit=limit,method='pit' if str(b[15]).lower()=='pit' else 'unknown',quality_flag_method_approximate_or_unknown=str(b[15]).lower()!='pit',quality_flag_pf_state_assumed=not absent,quality_flag_upper_bound_presence=not absent and not exact,quality_flag_lower_bound_absence=absent,quality_flag_obs_limit_profile_bottom=absent,quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,quality_flag_temperature_inferred=site=='KAN2005-04',quality_flag_source_value_approximate=site in ['KAN2016-02','KAN2016-03'],quality_flag_refusal_or_obstruction_note=site in ['KAN2016-02','KAN2016-03'],source_report_pages='63;68' if site=='KAN2016-02' else '63' if site=='KAN2016-03' else '26;101' if site=='KAN2005-01' else '51;55;103' if site=='KAN2005-04' else '',source_frost_from_m=d if d is not None else '',source_frost_plotting_to_m=f[3] if f and f[3] is not None else '',source_frost_code=note,source_frost_note=text,source_drilling_method=b[15] or '',source_hole_bottom_m=b[12],source_original_reference=b[26],source_date_end=b[17].date().isoformat() if hasattr(b[17],'date') else '',source_crs=b[3]))
    assert len(out)+sum(r['decision']!='retained' for r in audit)==160
    assert len(out)==112 and sum(r['thaw_depth']!='' for r in out)==56
    write('processed_ingemannielsen_2026_kangerlussuaq.csv',out);write('processing_audit.csv',audit);write('held_observations.csv',[r for r in audit if r['decision']!='retained'])
    print(HERE.name,len(out),'rows;56 observed summer thaw depths;other detections bounded')
if __name__=='__main__':main()
