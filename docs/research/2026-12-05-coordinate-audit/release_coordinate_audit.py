"""Read-only release comparisons; writes only its own JSON evidence file."""
import csv
import ast
import hashlib
import json
import re
import subprocess
import tomllib
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent

def git_text(tag, file):
    return subprocess.check_output(["git", "show", f"{tag}:{file}"], cwd=ROOT).decode("utf-8-sig")

def source_vocab(tag):
    schema = json.loads(git_text(tag, "cusp/canonical_observation_schema.json"))
    return set(schema["vocabularies"]["source"]["values"])

def references(tag):
    text = git_text(tag, "data/cusp_sources_bibtex.csv")
    return {r["source"]: r for r in csv.DictReader(text.splitlines())}

def rows(version):
    path = ROOT / "exports" / "archived" / version / f"cusp_{version}.csv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        records = list(csv.DictReader(stream))
    return records, hashlib.sha256(path.read_bytes()).hexdigest()

report = {"head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip(), "comparisons": []}
for previous, current in [("v1.2", "v1.3"), ("v1.3", "v1.4")]:
    old, old_sha = rows(previous)
    new, new_sha = rows(current)
    old_by_id = {r["cusp_obs_id"]: r for r in old}
    new_by_id = {r["cusp_obs_id"]: r for r in new}
    assert len(old_by_id) == len(old) and len(new_by_id) == len(new)
    additions = [r for r in new if r["cusp_obs_id"] not in old_by_id]
    source_counts = Counter(r["source"] for r in additions)
    bib = lambda version: set(re.findall(r"@\w+\s*\{\s*([^,]+)", (ROOT / "exports" / "archived" / version / f"cusp_sources_{version}.bib").read_text(encoding="utf-8-sig")))
    old_ref, new_ref = references(previous), references(current)
    detail = {}
    for source, count in sorted(source_counts.items()):
        selected = [r for r in additions if r["source"] == source]
        detail[source] = {"rows": count, "site_ids": len({r["site_id"] for r in selected}),
                          "coordinate_pairs": len({(r["lat"], r["lon"]) for r in selected}),
                          "dates": len({r["date"] for r in selected}),
                          "presence": sum(r["pf_observed"] == "1" for r in selected),
                          "non_detections": sum(r["pf_observed"] == "0" for r in selected),
                          "reference": new_ref.get(source)}
    report["comparisons"].append({"previous": previous, "current": current,
        "old_rows": len(old), "new_rows": len(new), "old_sha256": old_sha, "new_sha256": new_sha,
        "removed_ids": sorted(old_by_id.keys() - new_by_id.keys()),
        "changed_old_rows": sum(old_by_id[k] != new_by_id[k] for k in old_by_id.keys() & new_by_id.keys()),
        "added_rows": len(additions), "sources": detail,
        "vocabulary_added": sorted(source_vocab(current) - source_vocab(previous)),
        "references_added": sorted(new_ref.keys() - old_ref.keys()),
        "bibliography_added": sorted(bib(current) - bib(previous))})
    comparison = report["comparisons"][-1]
    assert not comparison["removed_ids"] and comparison["changed_old_rows"] == 0
    assert set(source_counts) == set(comparison["vocabulary_added"]) == set(comparison["references_added"]) == set(comparison["bibliography_added"])
    expected = {"Yukon_Permafrost_Database": 973} if current == "v1.3" else {
        "MyThaw_2026": 4399, "Sannel_2020": 24, "Zastruzny_2024": 68,
        "Sjoberg_2026_Two_Boat_Lake": 1225, "Errington_2024": 157}
    assert source_counts == expected

report["source_evidence"] = {}
for folder, filename, tag in [
    ("Yukon_Permafrost_Database", "yukon_permafrost_database", "v1.3"),
    ("MyThaw_2026", "mythaw_2026", "v1.4"),
    ("Sannel_2020", "sannel_2020", "v1.4"),
    ("Zastruzny_2024", "zastruzny_2024", "v1.4"),
    ("Sjoberg_2026_Two_Boat_Lake", "sjoberg_2026_two_boat_lake", "v1.4"),
    ("Errington_2024", "errington_2024", "v1.4"),
]:
    processor = f"data/{folder}/process_{filename}.py"
    current = (ROOT / processor).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    historical = git_text(tag, processor).replace("\r\n", "\n")
    deferred = folder in {"MyThaw_2026", "Errington_2024"}
    source_file = ROOT / f"data/{folder}/{'deferred_coordinate_evidence' if deferred else 'processed'}_{filename}.csv"
    with source_file.open(encoding="utf-8-sig", newline="") as f:
        processed = list(csv.DictReader(f))
    metadata = tomllib.loads(ast.get_docstring(ast.parse(current)))
    item = {"processor_matches_introduction_tag": current == historical,
            "source_evidence_file": source_file.relative_to(ROOT).as_posix(),
            "current_release_clearance": metadata["release_clearance"],
            "current_build_eligible_rows": 0 if deferred else len(processed),
            "processed_rows": len(processed)}
    released = [r for r in rows(tag)[0] if r["source"] == folder]
    def spatial_key(r):
        return r["site_id"], r["date"], Decimal(r["lat"]), Decimal(r["lon"])
    item["released_spatial_rows_match_processed"] = Counter(map(spatial_key, released)) == Counter(map(spatial_key, processed))
    processed_by_site_date = {(r["site_id"], r["date"]): r for r in processed}
    if len(processed_by_site_date) == len(processed):
        item["max_coordinate_serialization_difference_degrees"] = max(
            abs(Decimal(r[f]) - Decimal(processed_by_site_date[(r["site_id"], r["date"])][f]))
            for r in released for f in ("lat", "lon"))
        item["max_coordinate_serialization_difference_degrees"] = str(item["max_coordinate_serialization_difference_degrees"])
        assert Decimal(item["max_coordinate_serialization_difference_degrees"]) <= Decimal("1e-12")
    if deferred:
        assert metadata["release_clearance"] == "deferred"
        assert not list((ROOT / f"data/{folder}").glob("processed_*.csv"))
        tagged_processed = list(csv.DictReader(git_text(tag, f"data/{folder}/processed_{filename}.csv").splitlines()))
        assert processed == tagged_processed, "Deferred extraction must preserve published-source proof"
    else:
        assert item["processor_matches_introduction_tag"]
    item["published_example"] = released[0]
    if folder == "Yukon_Permafrost_Database":
        item["tiers"] = dict(Counter(r["ingestion_tier"] for r in processed))
        geotech = [r for r in processed if r["ingestion_tier"] != "two_year_temperature_bound"]
        item["coordinate_sources"] = dict(Counter(r["coordinate_source"] for r in geotech))
        item["geotech_acquisition"] = dict(Counter(json.loads(r["native_location"])["COORD_ACQ"] for r in geotech))
        item["thermal_location_accuracy"] = dict(Counter(json.loads(r["native_location"])["LOCATION_ACCURACY"] for r in processed if r["ingestion_tier"] == "two_year_temperature_bound"))
    if folder == "MyThaw_2026":
        item["site_counts"] = dict(Counter(r["upstream_site"] for r in processed))
        item["summary_rows"] = sum(r["quality_flag_summary_statistic"] == "True" for r in processed)
        with ZipFile(ROOT / "data/MyThaw_2026/pangaea_annual_exports.zip") as z:
            item["raw_members"] = z.namelist()
            for member in z.namelist():
                raw = z.read(member).decode("utf-8-sig")
                metadata = raw.split("*/", 1)[0]
                item.setdefault("raw_spatial_metadata", {})[member] = [line for line in metadata.splitlines() if any(s in line.lower() for s in ["latitude", "longitude", "transect", "point", "geocod"]) ]
    if folder == "Sannel_2020":
        with ZipFile(ROOT / "data/Sannel_2020/tavvavuoma_snow_and_thaw.xlsx") as z:
            ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
            strings = ["".join(e.itertext()) for e in ET.fromstring(z.read("xl/sharedStrings.xml"))]
            item["raw_workbook_spatial_strings"] = [s for s in strings if any(t in s.lower() for t in ["25", "cable", "coord", "latitude", "longitude", "thaw depth", "mean", "triplic", "t1", "t4"])]
    report["source_evidence"][folder] = item

out = HERE / "release_coordinate_audit.json"
out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
