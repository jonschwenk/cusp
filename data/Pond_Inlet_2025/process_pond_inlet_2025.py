"""
metadata_schema_version = 1
source_key = "Pond_Inlet_2025"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''
Kent, Kelcy; Trangmoe, Danielle; Murphy, Patrick (2025): Ecological Survey of
Thaw Depth, Soil Organic Layer Thickness, Plant Functional Types, and
Vegetation Height around a Tower near Mittimatalik (Pond Inlet), Nunavut.
Arctic Data Center. https://doi.org/10.18739/A2VM4304T
'''
processing_assumptions = [
  "Retain the 36 numeric thaw-depth measurements in cm as thaw_depth and pf_observed=1. The provider defines these as thaw depth and explicitly identifies four NA results as gravel, rock, or hard ground not believed to be the permafrost table; those four are excluded from canonical observations and retained in the audit.",
  "Set pf_state_assumed because the provider's thaw-depth measurements are used to represent permafrost state, but no separate row-level frozen-ground confirmation is present. Keep pf_depth blank; the reported quantity is seasonal thaw depth, not an independently reported permafrost depth.",
  "Use the tower location and cardinal transect bearing with each documented meter marker to reconstruct positions along straight transect axes. Flag these coordinates as coord_lookup_or_interpolated and coord_source_flagged because no point GPS is supplied and the tower coordinate is rounded to four decimals.",
]
temporal_handling = [
  "Use 2025-08-02, midpoint of the EML field period 2025-07-30 through 2025-08-04, as the representative date and set date_assigned and date_source_approximate. Exact observation dates are not supplied.",
]
spatial_handling = [
  "Use the EML tower coordinate 72.6695 N, -77.9981 E and geodesic offsets 10 through 100 m on the four cardinal bearings. Transects are described as extending cardinally from the tower; reconstructed positions remain approximate.",
]
manual_steps = []
known_limitations = [
  "The survey is a single late-season campaign, not an annual-maximum active-layer measurement. Four NA probes were excluded because the provider says obstruction/hard ground was not believed to be the permafrost table.",
  "CUSP spatial overlap screening found no existing observation within 5 km of the tower in the v1.4 processed source files. No cross-source removals were made.",
]
external_dependencies = ["Python standard library; pyproj; matplotlib; pinned Arctic Data Center ODS and EML files."]
notes = "Tracking issue #56. The EML states CC0 1.0. Raw ODS MD5 is checked against the EML.  Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/56#issuecomment-7443148175. No new release was authorized or created."
"""

import csv
import hashlib
import math
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

from pyproj import Geod

HERE = Path(__file__).resolve().parent
SOURCE = "Pond_Inlet_2025"
ODS = "Pond_Inlet_NU_July2025_Thaw_Depth_ODS.ods"
EML = "upstream_EML.xml"
EXPECTED_MD5 = "dab3ccfea267d87b66a90a16bfd824b7"
EXPECTED_SHA256 = {
    ODS: "ed4822921ccd9cfcc76e550d06eb5ee4ed3797d3c185568369bbbc33daf2ef34",
    EML: "097d08e890f7261ef54c64f1bc04a474c68a421b5cb1b4f59ecb76b8599c71f2",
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
    actual_md5 = hashlib.md5((HERE / ODS).read_bytes()).hexdigest()
    if actual_md5 != EXPECTED_MD5:
        raise ValueError(f"Provider ODS MD5 mismatch: {actual_md5}")


def read_ods():
    ns = {
        "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
        "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    }
    with zipfile.ZipFile(HERE / ODS) as archive:
        root = ET.fromstring(archive.read("content.xml"))
    sheets = root.findall(".//table:table", ns)
    if len(sheets) != 1:
        raise ValueError(f"Expected one ODS sheet, got {len(sheets)}")
    rows = []
    for row in sheets[0].findall("table:table-row", ns):
        values = []
        for cell in row.findall("table:table-cell", ns):
            rep = int(cell.attrib.get(f"{{{ns['table']}}}number-columns-repeated", 1))
            val = " ".join("".join(cell.itertext()).split())
            values.extend([val] * rep)
        if any(values):
            rows.append(values[:4])
    header, *records = rows
    if header != ["Meter_Marker", "Transect", "Landscape_Description", "Thaw_Depth_cm"]:
        raise ValueError(f"Unexpected ODS header: {header}")
    return [dict(zip(header, r)) for r in records]


def position(geod, lon, lat, bearing, offset_m):
    lon2, lat2, _ = geod.fwd(lon, lat, bearing, offset_m)
    return lon2, lat2


def main():
    verify_inputs()
    raw = read_ods()
    if len(raw) != 40:
        raise ValueError(f"Expected 40 attempted observations, got {len(raw)}")
    bearings = {"N": 0, "E": 90, "S": 180, "W": 270}
    geod = Geod(ellps="WGS84")
    tower_lon, tower_lat = -77.9981, 72.6695
    audit, kept = [], []
    for r in raw:
        transect = r["Transect"]
        marker = int(r["Meter_Marker"])
        if transect not in bearings or marker not in range(10, 101, 10):
            raise ValueError(f"Unexpected transect/marker: {r}")
        if r["Thaw_Depth_cm"].strip().upper() in {"", "NA"}:
            decision, why, depth = "excluded_obstruction", "Provider identifies NA as gravel, rock, or hard ground not believed to be the permafrost table.", ""
            lon, lat = position(geod, tower_lon, tower_lat, bearings[transect], marker)
        else:
            depth = float(r["Thaw_Depth_cm"])
            if not 0 < depth <= 122:
                raise ValueError(f"Implausible thaw depth: {r}")
            decision, why = "retained_numeric_thaw_depth", "Numeric thaw depth from provider probe table."
            lon, lat = position(geod, tower_lon, tower_lat, bearings[transect], marker)
            kept.append({
                "site_id": f"{transect}_{marker:03d}m", "date": "2025-08-02",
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
            "site_id": f"{transect}_{marker:03d}m", "transect": transect,
            "meter_marker_m": marker, "landscape_description": r["Landscape_Description"].strip(),
            "thaw_depth_cm": depth, "lon_reconstructed": f"{lon:.8f}",
            "lat_reconstructed": f"{lat:.8f}", "decision": decision, "reason": why,
        })
    counts = Counter(r["decision"] for r in audit)
    if counts != {"retained_numeric_thaw_depth": 36, "excluded_obstruction": 4}:
        raise ValueError(f"Unexpected decisions: {counts}")
    if len({r["site_id"] for r in kept}) != 36:
        raise ValueError("Repeated site IDs")
    for name, fields, rows in [
        ("processed_pond_inlet_2025.csv", FIELDS, kept),
        ("processing_audit.csv", list(audit[0]), audit),
        ("review_plot_data.csv", FIELDS, kept),
    ]:
        with (HERE / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    print(f"raw={len(raw)} retained={len(kept)} excluded={counts['excluded_obstruction']}")
    print(f"depth_cm_min={min(float(x['thaw_depth']) for x in kept):g} max={max(float(x['thaw_depth']) for x in kept):g}")
    print("date=2025-08-02; coordinate range",
          min(float(x['lat']) for x in kept), max(float(x['lat']) for x in kept),
          min(float(x['lon']) for x in kept), max(float(x['lon']) for x in kept))


if __name__ == "__main__":
    main()
