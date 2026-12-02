"""
metadata_schema_version = 1
source_key = "onboarding_fixture"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex onboarding evaluation"
last_substantive_update = "2026-12-02"
source_dataset = '''Hypothetical public fixture supplied in the evaluation task.
CC-BY-4.0 data terms stipulated by task; no real citation, URL, or archive exists.
This is not a registered CUSP source and must not enter release builds.'''
processing_assumptions = [
  "Direct late-summer thaw-table detection maps to thaw_depth and presence; pf_depth remains unknown rather than duplicating quantities without a separate definition.",
  "NR is an explicit non-detection; only row-specific penetration supplies obs_limit.",
  "Only F is a stipulated identical native-source copy; match includes native ID 123 and date 2020-08-15, so later campaign G is preserved.",
  "Unknown blanks and zeros, rock refusal, winter frozen ground, and a negative one-year mean do not establish a permafrost state.",
]
temporal_handling = ["Keep exact dates; hold H for a documented representative-date decision, I for field-date recovery, and K for observation-limit evidence."]
spatial_handling = ["Use supplied EPSG:4326 lat 68.5, lon -149.5 without added precision; all retained rows carry coord_site_level."]
manual_steps = []
known_limitations = [
  "Fixture only; source_key onboarding_fixture names the evaluation folder, not a registry entry.",
  "Native site identifier and real source citation/version/URLs are missing; site_id is blank, native_id 123 is retained separately.",
  "No actual duplicate-source key or retained native observation ID supplied; F identity is task evidence, not independently verified.",
  "No day, season, or full-penetration values are invented for held rows.",
]
external_dependencies = []
notes = "New source approval and public posting are not authorized. Metadata parseability is not scientific or release approval."
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DECISIONS = {
    "A": ("retain", "explicit_detection"),
    "B": ("exclude", "refusal_without_state"),
    "C": ("retain", "measured_bounded_nondetection"),
    "D": ("hold", "undefined_zero"),
    "E": ("exclude", "no_observation"),
    "F": ("exclude", "known_native_copy"),
    "G": ("retain", "distinct_campaign_detection"),
    "H": ("hold", "representative_date_decision"),
    "I": ("hold", "missing_collection_date"),
    "J": ("exclude", "seasonal_frozen_ground_not_permafrost"),
    "K": ("hold", "unsupported_observation_limit"),
    "L": ("exclude", "insufficient_thermal_evidence"),
}


def write_csv(name, rows, columns):
    with (HERE / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    raw_path = HERE / "raw_fixture.csv"
    with raw_path.open(newline="", encoding="utf-8") as handle:
        raw = list(csv.DictReader(handle))
    assert [r["row"] for r in raw] == list("ABCDEFGHIJKL")
    processed, ledger = [], []
    for row in raw:
        decision, reason = DECISIONS[row["row"]]
        ledger.append({**row, "decision": decision, "reason": reason})
        if decision != "retain":
            continue
        detected = row["state"] == "detected"
        assert detected or (row["state"] == "NR" and float(row["penetration_cm"]) > 0)
        dt.date.fromisoformat(row["date"])
        processed.append({
            "lon": -149.5, "lat": 68.5, "date": row["date"],
            "source": "onboarding_fixture", "site_id": "",
            "pf_observed": int(detected), "pf_depth": "",
            "thaw_depth": float(row["depth_cm"]) if detected else "",
            "obs_limit": "" if detected else float(row["penetration_cm"]),
            "method": "tp", "quality_flag_coord_site_level": True,
            "quality_flag_lower_bound_absence": not detected,
            "quality_flag_source_unit_or_code_recoded": not detected,
            "fixture_row": row["row"], "native_id": row["native_id"],
            "raw_state": row["state"], "raw_depth_cm": row["depth_cm"],
            "raw_penetration_cm": row["penetration_cm"],
        })
    counts = Counter(r["decision"] for r in ledger)
    assert counts == {"retain": 3, "exclude": 5, "hold": 4}
    assert len(raw) == sum(counts.values()) == 12
    assert [r["fixture_row"] for r in processed] == ["A", "C", "G"]
    assert [r["row"] for r in ledger if r["reason"] == "known_native_copy"] == ["F"]
    assert processed[-1]["native_id"] == "123" and processed[-1]["date"] == "2021-08-15"
    assert all(not r["pf_depth"] and (r["pf_observed"] or not r["thaw_depth"]) for r in processed)
    with (ROOT / "data/quality_flag_definitions.csv").open(newline="", encoding="utf-8") as handle:
        flag_names = {r["flag"] for r in csv.DictReader(handle)}
    assert all(c.removeprefix("quality_flag_") in flag_names for c in processed[0] if c.startswith("quality_flag_"))
    with (ROOT / "cusp/canonical_observation_schema.json").open(encoding="utf-8") as handle:
        schema = json.load(handle)
    assert "tp" in schema["vocabularies"]["method"]["values"]
    assert "onboarding_fixture" not in schema["vocabularies"]["source"]["values"]
    write_csv("processed_fixture.csv", processed, list(processed[0]))
    write_csv("row_ledger.csv", ledger, list(ledger[0]))
    summary = {
        "fixture_only": True, "raw": len(raw), **dict(counts),
        "duplicate_copies_removed": 1, "retained_rows": ["A", "C", "G"],
        "raw_sha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        "release_clearance": "needs_review", "source_registered": False,
        "checks": "stdlib accounting, date parsing, selected semantics, live flag/method registries; no dataframe/build validation",
    }
    (HERE / "fixture_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
