"""
metadata_schema_version = 1
source_key = "Ely_2024"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Ely, Kim; Yang, Dedi; Anderson, Jeremiah; Serbin, Shawn; Rogers, Alistair (2024). Plant physiology, shrub size, thaw depth and soil water content, Seward Peninsula, Alaska, 2023. NGEE Arctic / ESS-DIVE. https://doi.org/10.15485/2341585"
processing_assumptions = ["Group only explicitly listed Co-locatedSamples within each measurement date; verify group depths/site/date agree and retain one ground reading per physical colocated sample group.", "Dictionary defines 120 as greater than 120, represented as bounded non-detection with obs_limit=120, LB and exact depths blank.", "Exclude five rocky stream groups for unresolved depth reference. Hold four otherwise usable groups lacking any surveyed colocated member; a site median is not individual observation support."]
temporal_handling = ["Parse the covariate measurement date, not leaf gas-exchange or GPS observation time. Preserve GPS date separately."]
spatial_handling = ["Join exact sample IDs to the original dGPS table, using the first named colocated sample with surveyed coordinates. Preserve horizontal precision in metres and GPS date. Shared coordinates for explicitly colocated leaves are legitimate physical group support. Never substitute a site median."]
manual_steps = []
known_limitations = ["58 groups retained: 56 measured depths and two 120-cm bounds. Four missing-GPS groups held, including three bounds and one measured depth. Five rocky-stream groups excluded. The 2023 campaign is distinct from earlier Seward Peninsula campaigns; no proximity deletions."]
external_dependencies = ["Python standard library and pinned original covariates, dGPS table, dictionaries and package metadata."]
notes = "Issue #65. CC BY 4.0 in ESS-DIVE package metadata. All original authors retained. Maintainer approved ingestion on2026-12-07: https://github.com/jonschwenk/cusp/issues/65#issuecomment-7487487589. Exact decision: Approved for ingestion; do not include the four coordinate-held groups. The approved58 observations exclude those four groups and retain the five separate rocky-stream exclusions. No new CUSP version or release created."
"""
import csv
import hashlib
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HERE=Path(__file__).resolve().parent


def write(name, rows):
    with (HERE/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def write_statistics(rows, audit):
    from statistics import median
    stats=dict(retained=len(rows),coordinate_pairs=len({(r['lat'],r['lon']) for r in rows}),
               date_min=min(r['date'] for r in rows),date_max=max(r['date'] for r in rows),
               held_missing_individual_coordinate=4,
               bounded_nondetections=sum(r['pf_observed']==0 for r in rows),
               decisions={d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})
    for field in ['thaw_depth','pf_depth','obs_limit']:
        values=[float(r[field]) for r in rows if r[field]!='']
        stats[field]=dict(n=len(values),min_cm=min(values) if values else None,
                          median_cm=median(values) if values else None,max_cm=max(values) if values else None)
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')


def main():
    for n,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/n).read_bytes()).hexdigest()==digest, n
    raw=list(csv.DictReader((HERE/'covariates.csv').open(encoding='utf-8-sig',newline='')))
    positions=list(csv.DictReader((HERE/'positions.csv').open(encoding='utf-8-sig',newline='')))
    gps={r['SampleID']:r for r in positions}; assert len(gps)==len(positions)==68
    groups=defaultdict(list)
    for r in raw:
        ids=tuple(sorted(s.strip() for s in r['Co-locatedSamples'].split(';'))) if r['Co-locatedSamples']!='N/A' else (r['SampleID'],)
        assert r['SampleID'] in ids
        groups[(r['Date'],ids)].append(r)
    result=[]; audit=[]
    for (rawdate, ids), members in groups.items():
        assert {r['SampleID'] for r in members}==set(ids)
        assert len({(r['Date'],r['Site'],r['ThawDepth_cm']) for r in members})==1
        r=members[0]; depth=float(r['ThawDepth_cm']); assert 0<depth<=120
        available=[gps[s] for s in ids if s in gps]
        rocky=any('rock' in m['Notes'].lower() for m in members)
        decision='excluded_rocky_stream' if rocky else 'held_missing_individual_group_coordinate' if not available else 'retained_bound' if depth==120 else 'retained_depth'
        a=dict(sample_ids=';'.join(ids),source_date=rawdate,source_site=r['Site'],source_thaw_cm=r['ThawDepth_cm'],leaf_rows=len(members),decision=decision,notes=r['Notes'])
        audit.append(a)
        if decision.startswith('retained'):
            coarse=False
            g=available[0]
            result.append(dict(source='Ely_2024',site_id=';'.join(ids),date=datetime.strptime(rawdate,'%Y%m%d').date().isoformat(),
                               lat=g['Latitude'],lon=g['Longitude'],pf_observed=int(depth<120),thaw_depth=depth if depth<120 else '',
                               pf_depth='',obs_limit=120 if depth==120 else '',method='tp',quality_flag_lower_bound_absence=depth==120,
                               quality_flag_coord_site_level=coarse or len(members)>1,quality_flag_coord_lookup_or_interpolated=coarse,quality_flag_coord_source_flagged=coarse,
                               coordinate_support="surveyed colocated sample",
                               source_sample_ids=';'.join(ids),source_site=r['Site'],source_date=rawdate,source_thaw_cm=depth,
                               source_gps_sample=g['SampleID'],source_gps_date=g['GPS Date'],horizontal_precision_m=g['Horz Prec'],leaf_rows=len(members)))
    print('Audit counts:',len(raw),len(groups),len(result), {d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})
    assert len(raw)==78 and len(groups)==67 and len(result)==58
    write('processed_ely_2024.csv',result); write('processing_audit.csv',audit)
    write_statistics(result,audit)
    print('Ely_2024:',len(raw),'leaf rows ->',len(groups),'ground groups;',len(result),'retained;', {d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})


if __name__=='__main__': main()
