"""
metadata_schema_version = 1
source_key = "Leffler_2025_Old_Chevak"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Leffler, A. Joshua; Beard, Karen; Kelsey, Katharine (2025). Soil pH, salinity, thaw depth, and respiration during summer 2023 near Old Chevak, Alaska. Arctic Data Center. https://doi.org/10.18739/A2DZ03380"
processing_assumptions = ["Average the two source rod-to-resistance thaw readings in each 1-square-metre plot, preserving both raw values and SS. These are seasonal thaw depths on the source-described permafrost plateau; no annual maximum or independently measured permafrost depth is assigned."]
temporal_handling = ["Use 2023-07-09: CSV date_collected agrees with the methods. This CSV field is missing from the EML attribute inventory."]
spatial_handling = ["Preserve each plot's geographic coordinates; CS identifies the shared position supporting the two within-plot readings."]
manual_steps = []
known_limitations = ["Rod resistance is the source operational thaw endpoint, not a thermal persistence measurement. No obstruction or cap code is supplied for these 54 plots.", "Overlap screening uses original campaign, date, plot identifiers and values. Whitley_2018 and Jones_2025 concern different 2016 and 2024 investigations; no proximity deduplication is applied. See overlap_review.csv for comparison against all baseline sources."]
external_dependencies = ["Python standard library; pinned upstream rapid_soils.csv and EML metadata.xml."]
notes = "Issue #64. CC BY 4.0 in the original EML; retain Leffler, Beard and Kelsey attribution. Not approved for release. Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/64#issuecomment-7443046623. No new release was authorized or created."
"""
import csv
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "Leffler_2025_Old_Chevak"


def main():
    for name, digest in json.loads((HERE / "input_sha256.json").read_text()).items():
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Upstream bytes changed: {name}")
    metadata=ET.parse(HERE/'metadata.xml').getroot()
    physical=next(e for e in metadata.findall('.//physical') if e.findtext('objectName')=='rapid_soils.csv')
    assert physical.find('authentication').get('method')=='MD5'
    assert hashlib.md5((HERE/'rapid_soils.csv').read_bytes()).hexdigest()==physical.findtext('authentication')
    raw = list(csv.DictReader((HERE / "rapid_soils.csv").open(newline="", encoding="utf-8-sig")))
    assert len(raw) == 54 and len({r["plot_id"] for r in raw}) == 54
    result = []
    for r in raw:
        a, b = [float(r[f"thawdepth{i}_cm"]) for i in (1, 2)]
        assert a > 0 and b > 0 and r["date_collected"] == "7/9/23"
        result.append(dict(source=SOURCE, site_id=r["plot_id"], date="2023-07-09",
                           lat=r["latitude"], lon=r["longitude"], pf_observed=1,
                           thaw_depth=(a+b)/2, pf_depth="", obs_limit="", method="tp",
                           quality_flag_summary_statistic=True, quality_flag_coord_site_level=True,
                           source_thawdepth1_cm=r["thawdepth1_cm"], source_thawdepth2_cm=r["thawdepth2_cm"],
                           source_site=r["site"], source_plot=r["plot"], source_condition=r["condition"],
                           source_date=r["date_collected"]))
    assert {r["source_condition"] for r in result} == {"D", "F", "U"}
    with (HERE / "processed_leffler_2025_old_chevak.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, result[0], lineterminator="\n"); w.writeheader(); w.writerows(result)
    print(f"{SOURCE}: 108 measurements -> 54 paired plot means, 0 exclusions")


if __name__ == "__main__":
    main()
