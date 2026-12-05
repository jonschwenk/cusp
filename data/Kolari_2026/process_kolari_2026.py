"""
metadata_schema_version = 1
source_key = "Kolari_2026"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Kolari, Tiina Hilkka Maria and colleagues (2026). Bulk density and loss-on-ignition data for peat cores collected in 2023-2025 from the northwestern Hudson Bay Lowlands, Canada. PANGAEA. https://doi.org/10.1594/PANGAEA.997772"
processing_assumptions = ["Extract one observation per core event: 12 measured thaw depths, seven provider-classified non-permafrost cores bounded at penetration depth, and one explicit winter permafrost classification with unknown depth. Laboratory intervals are not permafrost replicates.", "Use seven explicit no-permafrost event classifications only to the observed core penetration (LB/PB); no absence below the mineral-soil/profile bottom is inferred. These preserve the provider classification, not an independent two-year thermal test. HLG-1 is a March18,2025 winter SIPRE core, No permafrost to52cm, not an observed summer thawed profile or independently confirmed mineral contact.", "Retain SKID1 explicit winter permafrost classification as presence only. Leave thaw_depth, pf_depth and obs_limit blank: the winter core supplies no summer thaw boundary or independently bounded persistent table depth.", "Recognize the original WAP34A Permaforst typo explicitly; retain raw comment and RC flag."]
temporal_handling = ["Preserve each event's actual collection date and verify all its laboratory-row dates agree."]
spatial_handling = ["Use the consistent laboratory-row geographic coordinate pair for each event, preserving its precision. Verify rounded header coordinates agree within 0.000006 degree; preserve both in audit. CS marks the event-level core position."]
manual_steps = []
known_limitations = ["Summer thaw depths are field observations, not annual maximum ALT. The canonical method is unknown with MU: combined metal-box/SIPRE collection is preserved verbatim but does not map exactly to an existing method code.", "The 2023-2025 campaigns postdate Palmtag 2022. No matching source event identity was found among baseline Canadian data; no proximity exclusions. See overlap_review.csv."]
external_dependencies = ["Python standard library and pinned PANGAEA text export."]
notes = "Issue #67; CC BY 4.0 in the original export. All 20 events audited and retained with their distinct measurement meanings. Needs scientific and release review. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/67#issuecomment-7443017713. No new release was authorized or created."
"""
import csv
import hashlib
import io
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def write(name, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)), lineterminator="\n")
        w.writeheader(); w.writerows(rows)


def main():
    p=HERE / "PANGAEA.997772.tab"
    assert hashlib.sha256(p.read_bytes()).hexdigest() == json.loads((HERE / "input_sha256.json").read_text())[p.name]
    text=p.read_text(encoding="utf-8"); metadata, table=text.split("*/\n", 1)
    raw=list(csv.DictReader(io.StringIO(table), delimiter="\t")); groups=defaultdict(list)
    for r in raw: groups[r["Event"]].append(r)
    pattern=r"(?:Event\(s\):\t|\n\t)(\S+) \([^\n]+?LATITUDE: ([\d.]+) \* LONGITUDE: (-?[\d.]+) \* DATE/TIME: (\S+) \* PENETRATION: (\d+) cm \* LOCATION: [^\n]+? \* METHOD/DEVICE: (.+?) \* COMMENT: ([^\n]+)"
    events=re.findall(pattern, metadata)
    assert len(raw)==1257 and len(events)==20 and len(groups)==20
    audit=[]; result=[]
    for event, hlat, hlon, timestamp, penetration, device, comment in events:
        coords={(r["Latitude"],r["Longitude"],r["Date/Time"]) for r in groups[event]}
        assert len(coords)==1
        lat,lon,date=coords.pop()
        assert date==timestamp[:10] and abs(float(lat)-float(hlat))<=0.000006 and abs(float(lon)-float(hlon))<=0.000006
        match=re.fullmatch(r"(?:Permafrost|Permaforst); thaw depth (\d+) cm",comment)
        decision="retained_explicit_thaw" if match else "retained_winter_presence" if comment.startswith("Permafrost;") else "retained_profile_bound"
        a=dict(site_id=event,date=date,lat=lat,lon=lon,header_lat=hlat,header_lon=hlon,
               source_penetration_cm=penetration,source_device=device,source_comment=comment,
               laboratory_rows=len(groups[event]),decision=decision)
        audit.append(a)
        assert match or comment=="No permafrost" or comment=="Permafrost; collected in winter, thus no thaw depth measurement", comment
        depth=int(match[1]) if match else ""
        if match: assert 0<depth<int(penetration)
        result.append(dict(source="Kolari_2026",site_id=event,date=date,lat=lat,lon=lon,
                           pf_observed=int(comment!="No permafrost"),thaw_depth=depth,pf_depth="",obs_limit=int(penetration) if comment=="No permafrost" else "",method="unknown",
                           quality_flag_lower_bound_absence=comment=="No permafrost",quality_flag_obs_limit_profile_bottom=comment=="No permafrost",
                           quality_flag_method_approximate_or_unknown=True,source_device=device,
                           quality_flag_coord_site_level=True,
                           quality_flag_source_unit_or_code_recoded="Permaforst" in comment,
                           source_comment=comment,source_penetration_cm=penetration))
    assert len(result)==20
    write("processed_kolari_2026.csv",result); write("processing_audit.csv",audit)
    print("Kolari_2026: 1257 lab rows -> 20 events; 12 thaw depths, 7 core-bottom bounds, 1 winter presence")


if __name__ == "__main__":
    main()
