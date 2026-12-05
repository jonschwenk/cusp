"""
metadata_schema_version = 1
source_key = "Palmtag_2022"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Palmtag et al. (2022). A high spatial resolution soil carbon and nitrogen dataset for the northern permafrost region based on circumpolar land cover upscaling. ESSD 14, 4095-4110. doi:10.5194/essd-14-4095-2022. Original pedon archive doi:10.17043/palmtag-2022-pedon-1. Original Herschel contributor: Siewert et al. (2021), doi:10.1594/PANGAEA.927861, linked to doi:10.1029/2020GB006659."
processing_assumptions = [
  "Process original field pedons, not modeled carbon rasters. Preserve all 651 inventory rows in a decision audit. Numeric Top Permafrost means an observed boundary in cm, corroborated by original sample intervals explicitly labeled cm. Depth frozen AL is a separate seasonal freezing front, not interchangeable with the permafrost boundary.",
  "The raw pedon file has two Top Permafrost columns. Retain their boundary when only one is populated or both agree; do not select a precedence for conflicting numeric/qualified values. Explicit original Major Unit=PF sample intervals can instead establish presence by a measured sample bottom, with UB and blank exact depths. Two qualified Herschel boundaries are recovered independently as pit-level presence bounds using the maximum of the original contributor's eleven explicitly defined permafrost-table depths. Generic harmonized sample PF=1 is not used alone because some seasonal-frost intervals also carry that code.",
  "Explicit no_pf is retained only with a positive measured collected-pedon depth, as LB/PB non-detection, never unlimited absence. Actual no_pf versus original Major Unit=PF contradictions remain for review, rather than silently selecting a state. Bedrock, stones, water and corer limits remain useful bounded non-detections with RO as applicable.",
  "Remove 50 proven Lena copies already retained in Veremeeva_etal_2025: exact normalized native event identity, same collection day, coordinates within 0.00002 degrees, same original-provider lineage PANGAEA.862959, and matching original thaw depth in the second Top Permafrost column. These are single original observations (NOBS=1), not nearby independent replicates. No other proximity-only removal.",
]
temporal_handling = [
  "Keep full reported day dates. For month/year or explicit date ranges, assign the full range midpoint and DA/DS; preserve earliest/latest bounds and original strings. Two-digit years are explicitly 2000s field campaigns, as established in article methods.",
  "For Herschel rows missing their year, original contributor PANGAEA.927861 identifies 2015. Preserve reported month/day; 17 wholly blank dates are bounded by the linked Yukon Coast Expedition 2015 (15 July-23 August, PANGAEA campaign catalog and Siewert2021 acknowledgments), with midpoint and DA/DS. ZK12-12 is explicitly depicted in the 2012 Zackenberg annual report's September soil/permafrost campaign section, supporting September2012 with DA/DS. No per-pit exact days are invented.",
  "Per issue54 maintainer decision https://github.com/jonschwenk/cusp/issues/54#issuecomment-7443193798, omit any otherwise supported row still limited to a full calendar year/year range. ZK12-5 remains held: its year2012 is known but its link to the September campaign is not individually demonstrated. Month/year and documented within-year campaign ranges remain eligible with full bounds and date-assigned/source-approximate flags.",
]
spatial_handling = ["Prefer source individual pedon decimal-degree coordinates. Recode Aktru degrees/decimal minutes and explicit native UTM zones; compilation UTM datum is unspecified, WGS84 assumed with CF.", "Recover 38 Herschel individual pits through exact original pedon IDs; the eleven constructed subpedon coordinates describe one physical pit. Their centroid supports that pit, not the study area; retain once with CS/CI.", "Hold 30 otherwise usable pedons without individual position support: 14 Abisko T11/T12 profiles, one unmatched Herschel profile, and all 15 Tulemalu profiles sharing an area coordinate. Study-area points cannot replace pedon positions. Audit all exclusions."]
manual_steps = ["Download unchanged archive and original Herschel contributor; pin checksums. Inspect original paper field methods, contributor dictionaries and raw AL/PF intervals. See source_evidence.json and README.md for the recovery trail."]
known_limitations = [
  "The audit separates genuine field-semantic contradictions from profiles with no recorded permafrost boundary, explicit state or usable PF interval. Seasonal freezing alone does not prove permafrost. No depths or dates are inferred from modeled soil carbon output.",
  "Retained date indices include month/year and bounded within-year campaign ranges; none retain year-only support. Held rows preserve missing-coordinate and date gaps. UTM datum remains a source limitation outside the explicitly documented Herschel contributor.",
  "Method pit summarizes the source's mixed excavated-pit/probe/core field protocol and is marked MU; original sample methods and notes remain available in the pinned archive. Neither a measured PF boundary nor a seasonal thaw front is automatically an annual maximum.",
]
external_dependencies = ["Python standard library and pyproj; pinned original archive, original Herschel table, and existing original ALLena raw table for native-identity checks. Shared review map/overlap scripts use matplotlib/scipy."]
notes = "Issue #54. Maintainer conditionally approved ingestion at https://github.com/jonschwenk/cusp/issues/54#issuecomment-7443193798; approved output excludes unsupported coordinates and unresolved year-only dates. Public archive reports ODC-By, original Herschel contributor CC BY4.0 and compilation article CC BY4.0. Maintainer authorization is recorded separately from these upstream terms; it does not create an upstream license."
"""
from collections import Counter,defaultdict
from datetime import date,datetime
import calendar
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import statistics
import zipfile
from pyproj import Transformer

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCE='Palmtag_2022'

def key(value):
    """Token identity: ignore separators/case and numeric leading zeros only."""
    return tuple(str(int(t)) if t.isdecimal() else t.upper() for t in re.findall(r'[A-Za-z]+|\d+',value))

def number(value):
    try:
        if not re.fullmatch(r'\d+(?:\.\d+)?',value.strip()):return None
        return float(value)
    except (AttributeError,ValueError):return None

def table(text):
    return list(csv.reader(io.StringIO(text.split('*/\n',1)[1]),delimiter='\t'))

def read_archive():
    with zipfile.ZipFile(HERE/'palmtag-pedon.zip') as archive:
        def read(suffix):
            filename=next(n for n in archive.namelist() if n.endswith('/'+suffix))
            return list(csv.reader(io.StringIO(archive.read(filename).decode('utf-8-sig'))))
        return read('pedon-data-on-soil-carbon-and-nitrogen.csv'),read('additional-data-on-soil-carbon-and-nitrogen.csv'),read('sample-data-on-soil-carbon-and-nitrogen.csv')

def date_bounds(raw,area,site_id=''):
    raw=raw.strip()
    for fmt in ['%d/%m/%Y','%d.%m.%Y','%d.%m.%y']:
        try:
            day=datetime.strptime(raw,fmt).date()
            return day,day,'reported day'
        except ValueError:pass
    for fmt in ['%b-%y']:
        try:
            first=datetime.strptime(raw,fmt).date().replace(day=1)
            return first,first.replace(day=calendar.monthrange(first.year,first.month)[1]),'reported month/year'
        except ValueError:pass
    if raw=='24.06-06.07 2013':return date(2013,6,24),date(2013,7,6),'reported campaign range'
    if raw=='07-16 July 2013':return date(2013,7,7),date(2013,7,16),'reported campaign range'
    if raw=='7–15 August 2006':return date(2006,8,7),date(2006,8,15),'reported campaign range'
    if area=='HE':
        if raw:
            day=datetime.strptime(raw+'-2015','%d-%b-%Y').date()
            return day,day,'reported day/month; original contributor campaign year 2015'
        return date(2015,7,15),date(2015,8,23),'Yukon Coast Expedition 2015 bounds; representative date is not a field day'
    if area=='Zackenberg' and site_id=='ZK12-12' and raw=='2012':
        return date(2012,9,1),date(2012,9,30),'original Zackenberg 2012 annual report September campaign; exact site shown in Figure 6.12'
    if re.fullmatch(r'20\d{2}',raw):return date(int(raw),1,1),date(int(raw),12,31),'reported year only'
    raise ValueError('Unresolved date: '+repr(raw))

def coordinates(row,herschel):
    name,area=row[:2]
    if area=='HE':
        original=herschel.get(key(name))
        if original:
            return statistics.mean(float(x[14]) for x in original),statistics.mean(float(x[15]) for x in original),'original exact-pedon 11-subpedon centroid',{'coord_site_level','coord_lookup_or_interpolated'}
        return None  # Study-area coordinate cannot locate this individual pedon.
    if row[8] and row[9]:
        try:lat,lon=float(row[8]),float(row[9]);basis='source standardized coordinates';flags=set()
        except ValueError:
            def ddm(value):
                d,m=map(float,value.split());assert 0<=m<60
                return d+m/60
            lat,lon=ddm(row[8]),ddm(row[9]);basis='source degrees/decimal minutes recoded';flags={'source_unit_or_code_recoded'}
        if area=='Tulemalu lake, Canada':return None  # Repeated area coordinate has no individual pedon support.
        return lat,lon,basis,flags
    if row[5] and row[6] and row[7]:
        zone=int(re.search(r'\d+',row[5])[0])
        lon,lat=Transformer.from_crs(32600+zone,4326,always_xy=True).transform(float(row[6]),float(row[7]))
        return lat,lon,'source explicit native UTM zone; WGS84 datum assumed',{'source_unit_or_code_recoded','coord_source_flagged'}
    if area=='Abisko':
        return None  # Missing T11/T12 individual positions were not recovered from original pedon table.
    return None

def proven_copies(pedons):
    _,*raw=table((ROOT/'data/Veremeeva_etal_2025/Veremeeva_main_table.tab').read_text(encoding='utf-8'))
    by_id=defaultdict(list)
    for r in raw:by_id[key(r[0])].append(r)
    copies={};proof=[]
    for row in pedons:
        matches=by_id.get(key(row[0]),[])
        if not matches:continue
        if len(matches)!=1:raise ValueError('Ambiguous native event copy')
        native=matches[0];first,last,_=date_bounds(row[4],row[1])
        if not(row[1]=='Lena Delta' and first==last and first.isoformat()==native[3][:10]
               and abs(float(row[8])-float(native[7]))<.00002 and abs(float(row[9])-float(native[8]))<.00002
               and number(row[12])==number(native[15]) and native[20]=='1' and native[19]=='no'
               and '862959' in native[32]):raise ValueError('Changed native-provider copy evidence: '+row[0])
        copies[key(row[0])]=native[0]
        proof.append(dict(pedon_id=row[0],existing_source='Veremeeva_etal_2025',existing_native_event=native[0],date=first.isoformat(),
                          palmtag_lat=row[8],palmtag_lon=row[9],native_lat=native[7],native_lon=native[8],
                          palmtag_pf_column_1=row[11],palmtag_pf_column_2=row[12],native_thaw_cm=native[15],
                          native_nobs=native[20],native_averaged=native[19],original_provider=native[32]))
    if len(copies)!=50:raise ValueError('Expected 50 proven native Lena copies')
    return copies,proof

def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n');w.writeheader();w.writerows(rows)

def process():
    for filename,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        payload=(HERE/filename).read_bytes()
        # This pre-existing repository text input has platform-dependent checkout
        # newlines. Pin its LF representation without altering the baseline file.
        # New upstream inputs above remain byte-for-byte checksums.
        if filename=='../Veremeeva_etal_2025/Veremeeva_main_table.tab':
            payload=payload.replace(b'\r\n',b'\n')
        if hashlib.sha256(payload).hexdigest()!=digest:raise ValueError('Changed input '+filename)
    pedon_table,additional,samples=read_archive();pedons=pedon_table[2:]
    assert len(pedons)==651 and pedon_table[0][11]==pedon_table[0][12]=='Depth Top Permafrost'
    assert additional[2][12:14]==['cm','cm'] and pedon_table[1][38]=='cm'
    original=defaultdict(list)
    for r in additional[3:]:original[key(r[1])].append(r)
    herschel=defaultdict(list)
    for r in table((HERE/'herschel_927861.tab').read_text(encoding='utf-8'))[1:]:herschel[key(r[1])].append(r)
    assert len(herschel)==38 and all(len(rr)==11 for rr in herschel.values())
    copies,proof=proven_copies(pedons);retained=[];audit=[]
    for lineno,row in enumerate(pedons,3):
        name,area=row[:2];extra=original[key(name)]
        pf_intervals=[r for r in extra if r[25].strip().upper()=='PF' and number(r[12]) is not None and number(r[13]) is not None and 0<=float(r[12])<float(r[13])]
        raw_pf=row[11:13];values=[number(v) for v in raw_pf if number(v) is not None]
        negatives='no_pf' in [x.lower() for x in row[10:13]]
        uncertain=any('?' in x for x in raw_pf)
        conflict=len(set(values))>1 or uncertain
        base=dict(raw_row=lineno,site_id=name,source_study_area=area,source_collection_date=row[4],source_coordinate_system=row[5],
                  source_native_easting=row[6],source_native_northing=row[7],source_standard_lat=row[8],source_standard_lon=row[9],
                  source_frozen_active_layer_cm=row[10],source_top_pf_column_1_cm=row[11],source_top_pf_column_2_cm=row[12],
                  source_collected_pedon_cm=row[38],source_stop_reason=row[39],source_additional_pf_intervals=len(pf_intervals),
                  source_field_description=row[28],source_additional_notes=row[29],source_general_field_description=row[30])
        reason='';tier='';rec=None
        if key(name) in copies:reason='duplicate_original_native_event_already_in_ALLena'
        elif negatives and (values or pf_intervals):reason='review_conflicting_no_pf_and_original_PF_evidence'
        elif negatives:
            limit=number(row[38])
            if limit is None or limit<=0:reason='no_positive_observed_depth_for_explicit_no_pf'
            else:rec=dict(pf_observed=0,thaw_depth='',pf_depth='',obs_limit=limit);tier='explicit_no_pf_to_collected_pedon_bottom'
        elif values and not conflict:
            depth=values[0]
            thaw=number(row[10])
            rec=dict(pf_observed=1,pf_depth=depth,thaw_depth=thaw if thaw is not None and thaw<=depth else '',obs_limit='')
            tier='reported_permafrost_boundary'
        elif pf_intervals:
            selected=min(pf_intervals,key=lambda r:float(r[13]))
            rec=dict(pf_observed=1,pf_depth='',thaw_depth='',obs_limit=float(selected[13]))
            base.update(source_selected_pf_sample=selected[2],source_selected_pf_sample_rawrow=selected[0],source_selected_pf_top_cm=selected[12],source_selected_pf_bottom_cm=selected[13])
            tier='original_PF_sample_presence_bound'
        elif conflict and area=='HE' and key(name) in herschel:
            rr=herschel[key(name)]
            native_depths=[number(x[11]) for x in rr]
            if all(x is not None and x>0 for x in native_depths):
                rec=dict(pf_observed=1,pf_depth='',thaw_depth='',obs_limit=max(native_depths))
                base.update(source_original_pf_bounds_cm=';'.join(x[11] for x in rr),source_original_pf_bounds_doi='10.1594/PANGAEA.927861')
                tier='original_Herschel_PF_presence_bound'
            else:reason='review_original_Herschel_pf_depths'
        elif conflict:reason='review_qualified_or_conflicting_boundary_without_independent_PF_interval'
        elif any(x.startswith('>') for x in raw_pf):
            limits=[number(x[1:]) for x in raw_pf if x.startswith('>')]
            if len(limits)==1 and limits[0]>0:
                rec=dict(pf_observed=0,pf_depth='',thaw_depth='',obs_limit=limits[0]);tier='reported_lower_bound_no_boundary_reached'
            else:reason='review_unsupported_bound'
        else:reason='no_explicit_permafrost_state_or_boundary_in_field_pedon_or_original_unit_labels'
        pos=coordinates(row,herschel)
        if rec is not None and pos is None:reason='held_missing_individual_pedon_coordinate';rec=None
        if rec is not None:
            try:first,last,date_basis=date_bounds(row[4],area,name)
            except ValueError:reason='review_missing_collection_date_linkage';rec=None
            else:
                base.update(source_date_earliest=first.isoformat(),source_date_latest=last.isoformat(),source_date_basis=date_basis)
                if first.month==1 and first.day==1 and last.month==12 and last.day==31:
                    reason='held_year_only_or_year_range_after_date_recovery';rec=None
        if rec is not None:
            lat,lon,basis,flags=pos
            if not(49<lat<80 and -180<lon<180):raise ValueError('Unexpected coordinates '+name)
            day=first+(last-first)/2
            if not(2006<=day.year<=2019):raise ValueError('Unexpected campaign '+name)
            flags.add('method_approximate_or_unknown')
            if first!=last or area=='HE' and '/' not in row[4]:flags.update(['date_assigned','date_source_approximate'])
            if rec['pf_observed']==0:flags.add('lower_bound_absence')
            if tier=='explicit_no_pf_to_collected_pedon_bottom':flags.add('obs_limit_profile_bottom')
            if tier in ['original_PF_sample_presence_bound','original_Herschel_PF_presence_bound']:flags.add('upper_bound_presence')
            if re.search('bedrock|stone|wet|water|collapse|hard|pipe|RC length',row[39],re.I):flags.add('refusal_or_obstruction_note')
            rec.update(source=SOURCE,lat=lat,lon=lon,date=day.isoformat(),method='pit',**base,
                       source_field_season='late June to early September (article methods); row date bounds take precedence',
                       source_coordinate_basis=basis,source_evidence_tier=tier)
            for flag in sorted(flags):rec['quality_flag_'+flag]=True
            retained.append(rec);reason='retained_'+tier
        audit.append(dict(base,decision=reason))
    assert len({key(r['site_id']) for r in retained})==len(retained)
    assert len(retained)==270
    assert sum(r['decision']=='held_missing_individual_pedon_coordinate' for r in audit)==30
    assert sum(r['decision']=='held_year_only_or_year_range_after_date_recovery' for r in audit)==1
    return retained,audit,proof

def main():
    retained,audit,proof=process()
    write('processed_palmtag_2022.csv',retained);write('processing_audit.csv',audit);write('native_duplicate_proof.csv',proof)
    stats=dict(inventory=651,retained=len(retained),decisions=dict(Counter(r['decision'] for r in audit)),
               source_regions=dict(Counter(r['source_study_area'] for r in retained)),
               coordinate_bases=dict(Counter(r['source_coordinate_basis'] for r in retained)),
               unique_coordinate_pairs=len({(r['lat'],r['lon']) for r in retained}),
               assigned_dates=sum(r.get('quality_flag_date_assigned',False) for r in retained),
               date_bases=dict(Counter(r['source_date_basis'] for r in retained)),
               min_date=min(r['date'] for r in retained),max_date=max(r['date'] for r in retained))
    for field in ['pf_depth','thaw_depth','obs_limit']:
        values=[r[field] for r in retained if r[field]!=''];stats[field]=dict(n=len(values),min_cm=min(values) if values else None,max_cm=max(values) if values else None)
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(stats,indent=2))

if __name__=='__main__':main()
