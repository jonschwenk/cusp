"""
metadata_schema_version = 1
source_key = "Ely_2024"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = "Ely, Kim; Yang, Dedi; Anderson, Jeremiah; Serbin, Shawn; Rogers, Alistair (2024). Plant physiology, shrub size, thaw depth and soil water content, Seward Peninsula, Alaska, 2023. NGEE Arctic / ESS-DIVE. https://doi.org/10.15485/2341585"
processing_assumptions = ["Group only explicitly listed Co-locatedSamples within each measurement date; these copy one ground measurement across leaf samples. Verify group depths/site/date agree and retain one record.", "Dictionary defines 120 as greater than 120, not a measured boundary: represented as bounded non-detection with obs_limit=120, LB; exact depths blank.", "Exclude all rocky running-stream groups because resistance could be substrate; do not make them permafrost detections or absences.", "Retain four missing-GPS groups at a shared Teller_M27 representative position calculated from the median of surveyed sample positions explicitly labelled that same site. CS/CI/CF identify this fallback; no individual plant GPS or finite point-error bound is asserted."]
temporal_handling = ["Parse the covariate measurement date, not leaf gas-exchange or GPS observation time. Preserve GPS date separately."]
spatial_handling = ["Join sample IDs to the upstream dGPS table, using the first named colocated sample with surveyed coordinates. CS marks groups of colocated leaves/plants supported by one sample GPS. Preserve horizontal precision in metres and GPS date. Groups lacking a surveyed member use the same-site median with explicit coarse support, preserving missing individual GPS."]
manual_steps = []
known_limitations = ["Retained 2023 observations are a different campaign from Hanston 2022 and Moore's through-2022 synthesis; no proximity deduplication. See overlap_review.csv.", "Four groups have coarse same-site support instead of individual GPS; the three 120-cm rows remain non-detections, never exact thaw depths."]
external_dependencies = ["Python standard library and pinned original covariates, dGPS table, dictionaries and package metadata."]
notes = "Issue #65. CC BY 4.0 in ESS-DIVE package metadata. All original authors retained; scientific/release review pending."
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
    import statistics
    gps_sites={r['SampleID']:r['Site'] for r in raw}
    site_positions=defaultdict(list)
    for s,g in gps.items():
        if s in gps_sites:site_positions[gps_sites[s]].append(g)
    result=[]; audit=[]
    for (rawdate, ids), members in groups.items():
        assert {r['SampleID'] for r in members}==set(ids)
        assert len({(r['Date'],r['Site'],r['ThawDepth_cm']) for r in members})==1
        r=members[0]; depth=float(r['ThawDepth_cm']); assert 0<depth<=120
        available=[gps[s] for s in ids if s in gps]
        rocky=any('rock' in m['Notes'].lower() for m in members)
        decision='excluded_rocky_stream' if rocky else 'retained_bound' if depth==120 else 'retained_depth'
        a=dict(sample_ids=';'.join(ids),source_date=rawdate,source_site=r['Site'],source_thaw_cm=r['ThawDepth_cm'],leaf_rows=len(members),decision=decision,notes=r['Notes'])
        audit.append(a)
        if decision.startswith('retained'):
            coarse=not available
            if coarse:
                assert r['Site']=='Teller_M27'
                pp=site_positions[r['Site']];assert pp
                g={'Latitude':statistics.median(float(p['Latitude']) for p in pp),'Longitude':statistics.median(float(p['Longitude']) for p in pp),'SampleID':'','GPS Date':'','Horz Prec':''}
            else:g=available[0]
            result.append(dict(source='Ely_2024',site_id=';'.join(ids),date=datetime.strptime(rawdate,'%Y%m%d').date().isoformat(),
                               lat=g['Latitude'],lon=g['Longitude'],pf_observed=int(depth<120),thaw_depth=depth if depth<120 else '',
                               pf_depth='',obs_limit=120 if depth==120 else '',method='tp',quality_flag_lower_bound_absence=depth==120,
                               quality_flag_coord_site_level=coarse or len(members)>1,quality_flag_coord_lookup_or_interpolated=coarse,quality_flag_coord_source_flagged=coarse,
                               coordinate_support="same-site sample-coordinate median; individual position unknown" if coarse else "surveyed colocated sample",
                               source_sample_ids=';'.join(ids),source_site=r['Site'],source_date=rawdate,source_thaw_cm=depth,
                               source_gps_sample=g['SampleID'],source_gps_date=g['GPS Date'],horizontal_precision_m=g['Horz Prec'],leaf_rows=len(members)))
    print('Audit counts:',len(raw),len(groups),len(result), {d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})
    assert len(raw)==78 and len(groups)==67 and len(result)==62
    write('processed_ely_2024.csv',result); write('processing_audit.csv',audit)
    print('Ely_2024:',len(raw),'leaf rows ->',len(groups),'ground groups;',len(result),'retained;', {d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})


if __name__=='__main__': main()
