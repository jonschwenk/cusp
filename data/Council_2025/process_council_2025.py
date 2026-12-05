"""
metadata_schema_version = 1
source_key = "Council_2025"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''
Kent, Kelcy; Trangmoe, Danielle; Lynoe, Kaj (2026): Ecological Survey of Thaw
Depth, Soil Organic Layer Thickness, Plant
Functional Types, and Vegetation Height around an Eddy Covariance Tower at a
Council, Alaska Tundra Site (June 2025). Arctic Data Center.
https://doi.org/10.18739/A2MW28H0H
'''
processing_assumptions = [
  "Retain all 40 numeric values labelled Thaw_Depth_cm by the provider as thaw_depth. The accompanying method says the probe was repeated to verify that resistance was non-penetrable ground rather than talik or a thin frozen ice layer. Set pf_state_assumed because the source does not provide an independent per-row frozen-ground state.",
  "Use no numeric absence records: there are no explicit non-detections or row-specific observation limits in the raw table. Leave pf_depth and obs_limit blank.",
  "Use tower coordinates and source meter markers on the four documented cardinal transects to reconstruct positions. Flag the inferred positions as coord_lookup_or_interpolated and coord_source_flagged; the source gives no point GPS.",
  "The EML temporalCoverage range says 2024, but the dataset title, abstract, field-file name, and thaw-file description independently specify the 2025 campaign. Treat the EML range as a metadata error and use 2025-06-27, midpoint of the documented 2025-06-24 through 2025-06-30 field period. This conflicting date metadata is retained in the audit and README.",
]
temporal_handling = [
  "Use 2025-06-27 as the midpoint of the repeatedly documented 2025-06-24 through 2025-06-30 field period. Mark date_assigned and date_source_approximate because individual observation dates are unavailable. The EML temporalCoverage year conflicts (2024) and is treated as an error because the title, abstract, child thaw-file name and child description all say 2025.",
]
spatial_handling = [
  "Use the EML tower coordinate 64.8618 N, -163.7008 E and the child dictionary definition of 10 m marker intervals beginning 10 m away from the tower and extending to 100 m, along the documented cardinal bearings. Positions are approximate reconstructions.",
]
manual_steps = []
known_limitations = [
  "The reported thaw depth is a June seasonal depth, not annual maximum active-layer thickness. Resistance was checked repeatedly, but point-specific lithology/permafrost confirmation is unavailable; numeric provider values are retained with pf_state_assumed for review.",
  "The source EML has a 2024 temporalCoverage year that conflicts with four independent references to the 2025 field campaign. The processor uses 2025 and preserves the discrepancy.",
  "Spatial overlap screen finds many historical Moore_et_al_2025 measurements near the reused NGEE tower; those are distinct campaigns (2013, 2017, and 2022), not copies of the 2025 survey. No cross-source records were removed.",
]
external_dependencies = ["Python standard library; pyproj; matplotlib; pinned Arctic Data Center CSV and EML files."]
notes = "Tracking issue #57. The EML states CC0 1.0. Raw CSV MD5 is checked against the EML.  Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/57#issuecomment-7443130307. No new release was authorized or created."
"""

import csv
import hashlib
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from pyproj import Geod

HERE = Path(__file__).resolve().parent
SOURCE = "Council_2025"
CSV_NAME = "Council_AK_June2025_Thaw_Depth.csv"
EML = "upstream_EML.xml"
EXPECTED_MD5 = "524f474d7a4ff4ecc6daa9152ab9490e"
EXPECTED_SHA256 = {
    CSV_NAME: "7324a9d13f7e322fe8d80d440de065dc47daf910ef950400f150027512f35544",
    EML: "48dfefeb0c8ba09e2c1012082b573bd03f8ef4bbdc47ca1491193428217f7630",
}
FIELDS = [
    "site_id", "date", "lon", "lat", "source", "method", "pf_observed",
    "thaw_depth", "pf_depth", "obs_limit", "quality_flag_date_assigned",
    "quality_flag_date_source_approximate",
    "quality_flag_coord_lookup_or_interpolated", "quality_flag_coord_source_flagged",
    "quality_flag_pf_state_assumed", "upstream_transect", "upstream_meter_m",
    "upstream_landscape_description", "upstream_thaw_depth_cm", "decision",
]


def verify_inputs():
    for name, expected in EXPECTED_SHA256.items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Source SHA-256 mismatch for {name}: {actual}")
    actual_md5 = hashlib.md5((HERE / CSV_NAME).read_bytes()).hexdigest()
    if actual_md5 != EXPECTED_MD5:
        raise ValueError(f"Provider CSV MD5 mismatch: {actual_md5}")


def main():
    verify_inputs()
    with (HERE / CSV_NAME).open(encoding="utf-8-sig", newline="") as f:
        raw = list(csv.DictReader(f))
    if len(raw) != 40:
        raise ValueError(f"Expected 40 raw rows, got {len(raw)}")
    bearings = {"N": 0, "E": 90, "S": 180, "W": 270}
    geod = Geod(ellps="WGS84")
    tower_lon, tower_lat = -163.7008, 64.8618
    audit, kept = [], []
    for r in raw:
        transect = r["Transect"]
        marker = int(r["Meter_Marker"])
        if transect not in bearings or marker not in range(10, 101, 10):
            raise ValueError(f"Unexpected transect/marker: {r}")
        depth = float(r["Thaw_Depth_cm"])
        if not 0 < depth <= 200:
            raise ValueError(f"Implausible reported thaw depth: {r}")
        lon, lat, _ = geod.fwd(tower_lon, tower_lat, bearings[transect], marker)
        site_id = f"{transect}_{marker:03d}m"
        decision = "retained_numeric_thaw_depth"
        kept.append({
            "site_id": site_id, "date": "2025-06-27",
            "lon": f"{lon:.8f}", "lat": f"{lat:.8f}", "source": SOURCE,
            "method": "tp", "pf_observed": 1, "thaw_depth": depth, "pf_depth": "",
            "obs_limit": "", "quality_flag_date_assigned": True,
            "quality_flag_date_source_approximate": True,
            "quality_flag_coord_lookup_or_interpolated": True,
            "quality_flag_coord_source_flagged": True,
            "quality_flag_pf_state_assumed": True,
            "upstream_transect": transect, "upstream_meter_m": marker,
            "upstream_landscape_description": r["Landscape_Description"].strip(),
            "upstream_thaw_depth_cm": depth, "decision": decision,
        })
        audit.append({
            "site_id": site_id, "transect": transect, "meter_marker_m": marker,
            "landscape_description": r["Landscape_Description"].strip(),
            "thaw_depth_cm": depth, "lon_reconstructed": f"{lon:.8f}",
            "lat_reconstructed": f"{lat:.8f}", "decision": decision,
            "reason": "Provider reports numeric thaw depth after repeating probe tests to verify non-penetrable endpoint.",
        })
    counts = Counter(x["decision"] for x in audit)
    if len(kept) != 40 or counts != {"retained_numeric_thaw_depth": 40}:
        raise ValueError(f"Unexpected row accounting: {counts}")
    if len({r["site_id"] for r in kept}) != 40:
        raise ValueError("Repeated site IDs")
    for name, fields, rows in [
        ("processed_council_2025.csv", FIELDS, kept),
        ("processing_audit.csv", list(audit[0]), audit),
        ("review_plot_data.csv", FIELDS, kept),
    ]:
        with (HERE / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fields, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    depths = [float(r["thaw_depth"]) for r in kept]
    print(f"raw={len(raw)} retained={len(kept)} excluded=0")
    print(f"depth_cm_min={min(depths):g} max={max(depths):g}")
    print("date=2025-06-27; coordinate range",
          min(float(x["lat"]) for x in kept), max(float(x["lat"]) for x in kept),
          min(float(x["lon"]) for x in kept), max(float(x["lon"]) for x in kept))
    print("date metadata: EML coverage says 2024; title/abstract/thaw entity description say 2025")


if __name__ == "__main__":
    main()
