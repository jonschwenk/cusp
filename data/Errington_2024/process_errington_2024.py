"""
metadata_schema_version = 1
source_key = "Errington_2024"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''
Errington, Ruth; Macdonald, Ellen; Bhatti, Jagtar (2024): Data from: Rate of
permafrost thaw and associated plant community dynamics in peatlands of
northwestern Canada. Dryad, version 2. https://doi.org/10.5061/dryad.g4f4qrfz5
'''
processing_assumptions = [
  "All 157 otherwise interpretable observations are deferred from current CUSP builds because their individual quadrat locations are unsupported. Preserve extraction in deferred_coordinate_evidence_errington_2024.csv; never emit processed_*.csv until defensible individual positions are available.",
  "Retain 94 records where deepest probe material is ice and measured frostd equals probed; copy this seasonal frost-table depth in centimetres to pf_depth and thaw_depth. Retain 63 first-period records where mineral was reached in CS quadrats as explicit non-detection with measured probed limit. Canonical depths are blank for these absences.",
  "Exclude from canonical output but preserve in audit: 110 T2 mineral records because 102 have probed equal to carried-forward or inferred peatd and eight lack numeric probed; 8 T1 mineral/Trans records because a single probe-point absence cannot establish absence for a spatially mixed quadrat; and 3 mixed ice/mineral records pending probe interpretation.",
  "Do not use adjfd=200 as a measured depth/limit or peatd=0 as a measured peat thickness. Keep the source classification and environmental context in all-fields output.",
  "Assign each year-only observation YYYY-09-01 and flags DA and DS; this is a representative date convention, not an exact measurement date. Coordinates are transect/site level (CS), repeated for quadrats; Dryad files do not specify their datum, so flag CF with the WGS84 interpretation pending review.",
  "Use quadratID in site_id to retain repeated quadrats across years; the site/transect/quadrat provenance remains in all-fields output. No cross-source overlap exclusions are applied by this processor; see README and source duplication notes for review status.",
]
temporal_handling = ["Use the source measurement year; assign September 1 as representative date and mark date_assigned and date_source_approximate because exact day is not supplied. Sampling occurred from late June to early September; frost depth is not claimed to be annual maximum thaw depth."]
spatial_handling = ["For deferred evidence only, join quadrats to env_transect.csv by exact source site and transesct fields and preserve representative transect coordinates. These do not locate individual quadrats and are not eligible CUSP positions. Source datum is unspecified. Do not infer point coordinates from dfc; no point-specific reconstruction has been validated."]
manual_steps = ["Download Dryad version 2 files env_quadrat.csv, env_transect.csv, and README.md from https://doi.org/10.5061/dryad.g4f4qrfz5; the README snapshot is stored as upstream_README.md. Replace pinned source snapshots only after updating checksum assertions and reviewing row accounting."]
known_limitations = ["110 T2 mineral records lack verified numeric penetration limits: 102 have probed equal to carried-forward or inferred peatd, and eight lack numeric probed. Eight T1 mineral/Trans absences and three mixed endpoint records are retained in audit only. Coordinates are site/transect level with unspecified datum. Exact measurement dates are absent. These interpretation choices require maintainer review.", "Cross-source screen compared 87,009 existing processed rows (39 without usable coordinates omitted) against all 18 transects and found 62 pairs within 4 km; no demonstrated copies were removed. Nearby FireALT/Talucci and Moore rows have distinct provider or campaign evidence. One nearby 2018 FireALT Holloway-attributed row has broad seasonal overlap but no demonstrated row identity. See overlap_review.md and overlap_review.csv.", "Source frost depths are seasonal frost-table observations, not necessarily maximum active-layer depths."]
external_dependencies = ["Python standard library; matplotlib for review map."]
notes = "Dryad version 2 metadata reports CC0-1.0, checked 2026-11-29. CUSP issue #48. Associated paper https://doi.org/10.1111/1365-2745.14339. Historical maintainer approval on 2026-11-29: https://github.com/jonschwenk/cusp/issues/48#issuecomment-7262277328. On 2026-12-05 the maintainer required individually supportable locations; all 157 rows are now deferred from current builds pending validated quadrat reconstruction. Historical v1.4 archives remain unchanged; upstream CC0 terms are unaffected."
"""

from collections import Counter
import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "Errington_2024"
EVIDENCE_FILENAME = "deferred_coordinate_evidence_errington_2024.csv"
HASHES = {
    "env_quadrat.csv": "7ae9411ecca5ad67ede8383b35f251810b35abc69a424045d79b01717c818ed4",
    "env_transect.csv": "95ce6bd8074010b8d29e30088a22f1ec14f62c4834601966e5f50b7538fa5a9f",
    "upstream_README.md": "b3dd02886d2bea0623f6af5378e12a3a83a6b2e4fac7ea3f0998f60e724ebb21",
}
AUDIT_FIELDS = ["quadratID", "site", "transesct", "yr", "tp", "type", "probe", "frostd", "probed",
                "peatd", "adjfd", "lon", "lat", "decision", "decision_reason"]
OUTPUT_FIELDS = ["source", "site_id", "date", "lon", "lat", "method", "pf_observed", "thaw_depth",
                 "pf_depth", "obs_limit", "quality_flag_lower_bound_absence", "quality_flag_date_assigned",
                 "quality_flag_date_source_approximate", "quality_flag_coord_site_level",
                 "quality_flag_coord_source_flagged", "upstream_quadrat_id", "upstream_site",
                 "upstream_transect", "upstream_transesct", "upstream_year", "upstream_period",
                 "upstream_type", "upstream_probe", "upstream_frostd_cm", "upstream_probed_cm",
                 "upstream_peatd_cm_or_code", "upstream_adjusted_frost_depth_cm", "decision"]


def read_csv(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, fields, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n", extrasaction="raise")
        w.writeheader()
        w.writerows(rows)


def main():
    for name, expected in HASHES.items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Pinned source checksum mismatch: {name} {actual}")
    transects = read_csv("env_transect.csv")
    key = lambda r: (r["site"].strip(), r["transesct"].strip())
    coord = {key(r): (r["long"], r["lat"]) for r in transects}
    if len(coord) != len(transects):
        raise ValueError("Transect coordinate keys are not unique")
    raw = read_csv("env_quadrat.csv")
    if len(raw) != 278 or len({r["quadratID"] for r in raw}) != 278:
        raise ValueError(f"Unexpected quadrat row/id count: {len(raw)}")
    if len(transects) != 18:
        raise ValueError(f"Unexpected transect count: {len(transects)}")
    audit, kept = [], []
    for r in raw:
        k = (r["site"].strip(), r["transesct"].strip())
        if k not in coord:
            raise ValueError(f"Missing transect coordinate for {k}")
        lon, lat = coord[k]
        probe, typ = r["probe"], r["type"]
        frostd, probed = r["frostd"], r["probed"]
        if probe == "ice" and frostd not in ("", "na") and frostd == probed:
            decision, reason = "retained_presence", "measured ice endpoint; frostd equals probed"
            observed, depth, limit = 1, float(frostd), ""
        elif probe == "mineral" and r["tp"] == "T1" and typ == "CS" and probed not in ("", "na"):
            decision, reason = "retained_bounded_absence", "T1 measured mineral endpoint in source-classified collapse scar"
            observed, depth, limit = 0, "", float(probed)
        elif probe == "mineral" and r["tp"] == "T2":
            decision, reason = "excluded_inferred_limit", "T2 penetration limit missing or inherited from carried-forward or inferred peatd"
            observed, depth, limit = "", "", ""
        elif probe == "mineral" and r["tp"] == "T1" and typ == "Trans":
            decision, reason = "excluded_mixed_support", "point non-detection in spatially mixed transitional quadrat"
            observed, depth, limit = "", "", ""
        elif probe == "ice/ mineral":
            decision, reason = "excluded_mixed_endpoint", "mixed probe endpoint requires interpretation"
            observed, depth, limit = "", "", ""
        else:
            raise ValueError(f"Unclassified raw record {r['quadratID']}: probe={probe}, type={typ}, tp={r['tp']}")
        item = {"quadratID":r["quadratID"], "site":r["site"], "transesct":r["transesct"], "yr":r["yr"],
                "tp":r["tp"], "type":typ, "probe":probe, "frostd":frostd, "probed":probed,
                "peatd":r["peatd"], "adjfd":r["adjfd"], "lon":lon, "lat":lat,
                "decision":decision, "decision_reason":reason}
        audit.append(item)
        if decision.startswith("retained"):
            kept.append({"source":SOURCE,"site_id":r["quadratID"],"date":f"{r['yr']}-09-01","lon":lon,"lat":lat,
                "method":"tp","pf_observed":observed,"thaw_depth":depth if observed else "",
                "pf_depth":depth if observed else "","obs_limit":limit,
                "quality_flag_lower_bound_absence":observed == 0,"quality_flag_date_assigned":True,
                "quality_flag_date_source_approximate":True,"quality_flag_coord_site_level":True,
                "quality_flag_coord_source_flagged":True,"upstream_quadrat_id":r["quadratID"],
                "upstream_site":r["site"],"upstream_transect":r["transesct"],"upstream_transesct":r["transesct"],
                "upstream_year":r["yr"],"upstream_period":r["tp"],"upstream_type":typ,"upstream_probe":probe,
                "upstream_frostd_cm":frostd,"upstream_probed_cm":probed,
                "upstream_peatd_cm_or_code":r["peatd"],"upstream_adjusted_frost_depth_cm":r["adjfd"],
                "decision":decision})
    counts = Counter(r["decision"] for r in audit)
    expected = {"retained_presence":94,"retained_bounded_absence":63,"excluded_inferred_limit":110,
                "excluded_mixed_support":8,"excluded_mixed_endpoint":3}
    if dict(counts) != expected or len(kept) != 157:
        raise ValueError(f"Unexpected row accounting {dict(counts)}")
    if any(not (-180 <= float(r["lon"]) <= 180 and -90 <= float(r["lat"]) <= 90) for r in audit):
        raise ValueError("Coordinate outside geographic bounds")
    if any(not (59 <= float(r["lat"]) <= 68 and -130 <= float(r["lon"]) <= -115) for r in audit):
        raise ValueError("Coordinate outside documented Mackenzie Valley study extent")
    detected = [float(r["frostd"]) for r in audit if r["decision"] == "retained_presence"]
    absence_limits = [float(r["probed"]) for r in audit if r["decision"] == "retained_bounded_absence"]
    if (len(detected) != 94 or min(detected) != 11.5 or max(detected) != 139
            or len(absence_limits) != 63 or min(absence_limits) != 117 or max(absence_limits) != 500):
        raise ValueError("Retained depth/limit range changed")
    if any(float(r["obs_limit"]) <= 0 for r in kept if r["pf_observed"] == 0):
        raise ValueError("Absence lacks positive observation limit")
    if any(r["pf_observed"] == 0 and (r["pf_depth"] or r["thaw_depth"]) for r in kept):
        raise ValueError("Absence has a depth value")
    write_csv("processing_audit.csv", AUDIT_FIELDS, audit)
    write_csv(EVIDENCE_FILENAME, OUTPUT_FIELDS, kept)
    # Clear only this processor's obsolete build input after preserving evidence.
    (HERE / "processed_errington_2024.csv").unlink(missing_ok=True)
    print(f"{SOURCE}: 0 build-eligible; {len(kept)} deferred coordinate evidence rows; audit={dict(counts)}; coords={len(coord)}")


if __name__ == "__main__":
    main()
