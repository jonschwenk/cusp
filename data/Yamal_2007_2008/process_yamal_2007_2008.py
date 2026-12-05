"""
metadata_schema_version = 1
source_key = "Yamal_2007_2008"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''
Walker, Donald A.; Epstein, Howard E.; Leibman, Marina O.; Moskalenko,
Nataliya G.; Orekhov, Pavel; Kuss, Patrick; Matyshak, George V.; Kaarlejärvi,
Elina; Forbes, Bruce C.; Barbour, E. M.; Gobroski, K. (2009): (Table 22)
Vegetation, soil and site characteristics of all relevés sampled along the
Yamal Transect, 2007-2008 [dataset]. PANGAEA. https://doi.org/10.1594/PANGAEA.842691
'''
processing_assumptions = [
  "Retain each positive numeric thaw depth from the provider's two same-named columns as a separate source summary. The PANGAEA note identifies rows 40-44 as NSC/Inter means; do not average the paired values.",
  "Exclude five explicit 0.0 values because the original report's Table 20 lists positive means for the same relevés and the conflict cannot be resolved from the dataset. Exclude 11 rows with both thaw-depth fields blank. No permafrost-depth or observation-limit values are supplied.",
  "Use the reported relevé coordinates and exact observation date. The original report describes active-layer thaw probing with a 2 m steel probe; dataset units are cm.",
  "A spatial screen against the existing CALM Nadym grid found nearby points but no event-level duplicate: those are separate relevé locations or distinct dates. Preserve observations and flag shared monitoring-area context for review.",
]
temporal_handling = ["Use the exact date reported for each relevé. Input dates span 2007-08-06 through 2008-08-23; retained positive observations span 2007-08-08 through 2008-08-23."]
spatial_handling = ["Use PANGAEA's per-relevé latitude and longitude as reported; no coordinate reconstruction is performed."]
manual_steps = []
known_limitations = [
  "The five zero values in PANGAEA Table 22 conflict with positive values in Walker et al. (2009), Table 20, for the same relevés; they are excluded pending maintainer review.",
  "The four relevés with paired values are retained as separate NSC and Inter summary records at the shared source location. They are summaries for different microsite classes, not replicate point measurements to average.",
  "PANGAEA declares CC BY 3.0. The cited expedition report is used as a methodological reference; this source package does not copy the report. Source rows remain subject to maintainer review; release clearance is needs_review.",
]
external_dependencies = ["Python standard library; pinned PANGAEA TSV; matplotlib; numpy."]
notes = "Tracking issue #58. Raw PANGAEA TSV SHA-256 and MD5 are asserted by the processor. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/58#issuecomment-7443097345. No new release was authorized or created."
"""

import csv
import hashlib
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "pangaea_842691.tab"
SHA256 = "402aa571c64a8675ffa347020b5aaa86ad4400fc798089306ed4cfc51c0b30ea"
MD5 = "9a864621ec79657d95902fbbdaa956a4"
FIELDS = [
    "site_id", "date", "lon", "lat", "source", "method", "pf_observed",
    "thaw_depth", "pf_depth", "obs_limit", "quality_flag_summary_statistic",
    "quality_flag_coord_site_level", "quality_flag_possible_duplicate_or_overlap",
    "upstream_event", "upstream_location",
    "upstream_site", "upstream_sample_id", "upstream_thaw_depth_field",
    "upstream_microsite_class", "upstream_thaw_depth_cm", "decision",
]


def main():
    raw_bytes = RAW.read_bytes()
    sha = hashlib.sha256(raw_bytes).hexdigest()
    md5 = hashlib.md5(raw_bytes).hexdigest()
    if (sha, md5) != (SHA256, MD5):
        raise ValueError(f"Pinned source checksum mismatch: sha256={sha}, md5={md5}")
    lines = raw_bytes.decode("utf-8").splitlines()
    header_i = next(i for i, line in enumerate(lines) if line.startswith("Event\tSample ID"))
    reader = csv.reader(lines[header_i:], delimiter="\t")
    header = next(reader)
    table = list(reader)
    if len(table) != 49:
        raise ValueError(f"Expected 49 source rows, found {len(table)}")
    depth_idxs = [i for i, key in enumerate(header) if key.startswith("Thaw depth")]
    if len(depth_idxs) != 2:
        raise ValueError(f"Expected the two provider thaw-depth fields, got {depth_idxs}")
    output, audit = [], []
    counts = Counter()
    for row in table:
        item = dict(zip(header, row))
        sample = item["Sample ID (relevee)"].strip()
        vals = [row[i].strip() for i in depth_idxs]
        date_text = item["Date/Time"].strip().split()[0]
        obs_date = date.fromisoformat(date_text).isoformat()
        lat, lon = float(item["Latitude"]), float(item["Longitude"])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError(f"Invalid coordinates for sample {sample}")
        numeric = []
        for i, value in enumerate(vals):
            if not value:
                audit.append({"sample_id": sample, "date": obs_date, "depth_field": f"Thaw depth field {i + 1}", "value_cm": "", "microsite_class": "", "decision": "excluded_blank_field", "reason": "This provider thaw-depth field is blank."})
                continue
            depth = float(value)
            if depth == 0:
                counts["excluded_zero"] += 1
                audit.append({"sample_id": sample, "date": obs_date, "depth_field": header[depth_idxs[i]], "value_cm": value, "decision": "excluded_zero_conflicts_with_table_20", "reason": "Table 20 reports positive thaw-depth means for same relevés; do not infer zero/non-detection."})
            elif depth > 0:
                numeric.append((i, depth))
            else:
                raise ValueError(f"Unexpected negative depth for sample {sample}: {value}")
        if not vals[0] and not vals[1]:
            counts["excluded_missing"] += 1
            audit.append({"sample_id": sample, "date": obs_date, "depth_field": "both", "value_cm": "", "decision": "excluded_missing", "reason": "Both thaw-depth fields are blank."})
        for i, depth in numeric:
            paired = bool(vals[0] and vals[1])
            microsite = ("NSC" if i == 0 else "Inter") if paired else ""
            suffix = f"_{microsite}" if microsite else ""
            rec = {
                "site_id": f"Yamal_{sample}{suffix}", "date": obs_date,
                "lon": f"{lon:.6f}", "lat": f"{lat:.6f}",
                "source": "Yamal_2007_2008", "method": "tp", "pf_observed": 1,
                "thaw_depth": f"{depth:g}", "pf_depth": "", "obs_limit": "",
                "quality_flag_summary_statistic": True,
                "quality_flag_coord_site_level": True,
                "quality_flag_possible_duplicate_or_overlap": item["Event"].startswith("Nadym2") or item["Event"].startswith("VaskinyDachi"),
                "upstream_event": item["Event"], "upstream_location": item["Location"],
                "upstream_site": item["Site"], "upstream_sample_id": sample,
                "upstream_thaw_depth_field": f"Thaw depth field {i + 1}",
                "upstream_microsite_class": microsite,
                "upstream_thaw_depth_cm": f"{depth:g}",
                "decision": "retained_positive_summary",
            }
            output.append(rec)
            audit.append({"sample_id": sample, "date": obs_date, "depth_field": f"Thaw depth field {i + 1}", "value_cm": f"{depth:g}", "microsite_class": microsite, "decision": "retained_positive_summary", "reason": "PANGAEA field is a positive thaw-depth summary; paired rows retain separate NSC/Inter means."})
            counts["retained_positive"] += 1
    if (counts["retained_positive"], counts["excluded_zero"], counts["excluded_missing"]) != (37, 5, 11):
        raise ValueError(f"Unexpected row accounting: {counts}")
    if len({r["site_id"] for r in output}) != len(output):
        raise ValueError("Output site IDs are not unique")
    audit_fields = ["sample_id", "date", "depth_field", "value_cm", "microsite_class", "decision", "reason"]
    for name, fields, rows in [("processed_yamal_2007_2008.csv", FIELDS, output), ("review_plot_data.csv", FIELDS, output), ("processing_audit.csv", audit_fields, audit)]:
        with (HERE / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
            writer.writeheader(); writer.writerows(rows)
    print(f"raw_rows={len(table)} retained_positive_values={counts['retained_positive']} excluded_zero_values={counts['excluded_zero']} excluded_missing_rows={counts['excluded_missing']}")
    print(f"depth_cm min={min(float(r['thaw_depth']) for r in output):g} max={max(float(r['thaw_depth']) for r in output):g}")


if __name__ == "__main__":
    main()
