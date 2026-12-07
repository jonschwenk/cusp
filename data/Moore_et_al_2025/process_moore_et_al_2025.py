#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
metadata_schema_version = 1
source_key = "Moore_et_al_2025"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "jschwenk + Codex"
last_substantive_update = "2026-12-07"
source_dataset = '''
Moore, M.A., K. Schaefer, L.K. Clayton, E.E. Hoy, M. Auclair,
K. Bakian-Dogaheh, M.J. Battaglia, K. Bennett, W.R. Bolton,
L.L. Bourgeau-Chavez, A.E. Bredder, D. Chen, R.H. Chen, A.C. Chen,
J. Chen, D. Chiasson, R. Chitra-tarak, A. Collins, L. Cornette,
J. Dann, E. Devoie, M. Dominico, T.A. Douglas, S. Gagnon, S.E. Grelick,
P. Griffith, J. He, G. Iwahana, E. Jafarov, L.K. Jenkins, E.S. Kasischke,
S. Kim, P.B. Kirchner, B. Lecavalier, J. Ledman, S. Liben, L. Liu,
T.V. Loboda, S. Ludwig, M.J. Macander, N. Matsui, R.J. Michaelides,
M. Moghaddam, S. Natali, S.K. Panda, A.D. Parsekian, M. Pearce,
W. Quinton, A.V. Rocha, H. Rodenhizer, P. Roy-Leveillee, N. Saravanan,
Z. Sauve, S.R. Schaefer, E.A.G. Schuur, O. Sonnentag, T.D. Sullivan,
A. Tabatabaeenejad, L. Thomas, B. Thorne, K. Turner, K. Wang, C.J. Wilson,
H.A. Zebker, T. Zhang, Y. Zhao, and S. Zwieback. 2025.
ABoVE: Soil Moisture and Active Layer Thickness in Alaska, USA and Canada,
2005-2024. Version 2, current archive retrieved 2026-12-06.
ORNL DAAC, Oak Ridge, Tennessee, USA.
https://doi.org/10.3334/ORNLDAAC/2369

Accompanying paper: Moore et al. (2026), In-situ soil moisture and active
layer thickness in Alaska and Northwestern Canada, 2005-2024. Scientific Data.
https://doi.org/10.1038/s41597-026-08314-9

Correction provenance:
Douglas, T.A. 2019. ABoVE: Soil Active Layer Thaw Depths at CRREL sites near
Fairbanks, Alaska, 2014-2018. ORNL DAAC, Oak Ridge, Tennessee, USA.
https://doi.org/10.3334/ORNLDAAC/1701

Douglas, T.A. 2021. Repeat active layer depths at sites near Fairbanks,
Alaska (Version 1). Zenodo.
https://doi.org/10.5281/zenodo.4670463
'''
processing_assumptions = [
  "Issue94 bounded archive update: verify all18945 previously approved observations against current-archive results, preserving18940 without scientific or flag changes. Five Rocha2013 line-coordinate means are withheld under the individual-location rule; the253 matching point/depth representations labelled2018 are also held for unresolved source dates and republished-event identity, never appended as independent observations.",
  "Stage1338 individually supported additions:914 AlaskaTundraFire local1-square-metre or2-m-diameter plot/point means and104 EightMileLake points recovered by provider date corrections, plus320 ScottyCreek2023/2024 points from970 repeated raw ALT entries. One native point/plot is required for each new location; no study-area coordinates are substituted.",
  "For newly staged records retain seasonal thaw_depth, leave pf_depth blank, and set pf_state_assumed. Repeated identical depths copied across moisture rows are counted once, not labelled a mean of independent measurements; actual local replicate means retain summary_statistic. Preserve native point IDs and source row lineage. The older approved mapping/flags remain unchanged outside the five documented coordinate holds.",
  "ALT == -9999 and rows with missing lat/lon are dropped before aggregation.",
  "Rows matching the original Jafarov_2016 GPR and probe products by method, coordinates rounded to six decimals, and depth rounded to 0.0001 cm are removed before Moore aggregation, irrespective of the conflicting dates in the synthesis table.",
  "All valid rows attributed to the Natali team are removed before aggregation because the direct Natali_2023 release contains the underlying 2016-2018 transect observations with their actual dates.",
  "Malformed Douglas Farmers Loop dates are decoded with an explicit source-specific mapping after annual depth vectors are checked against the original Douglas workbook.",
  "Douglas Farmers Loop station numbers and coordinates are restored from the official ORNL DAAC point geometry because the synthesis import removed zeroes from station identifiers and collapsed distinct stations such as 1, 10, and 100.",
  "Duplicate rows at the same site_name/latitude/longitude/date are averaged for ALT.",
  "Dense retained GPR picks are aggregated to one mean observation per occupied 5 m by 5 m UTM cell within site and survey date; non-GPR observations are not spatially aggregated.",
  "The legacy representation maps numeric ALT to presence and both depth fields. Its preserved historical rows are not reinterpreted here; new records use seasonal thaw only. No arbitrary 120/130 cm cap or July15 presence threshold is applied.",
  "method is inferred from ALT_instrument and mapped to tp or gp when the group is internally consistent; otherwise method is set to unknown.",
]
temporal_handling = [
  "The current provider supplies formerly missing dates for AFT and EightMileLake; these are explicit source corrections, not CUSP-assigned dates. Keep corrected-date provenance and RC. Four new ScottyCreek surveys are dated2023-09-23 and2024-08-19 at Burn/Unburn sites. No Douglas2023/2024 rows occur in this supplied file, regardless of broader paper coverage.",
  "Per-record dates are parsed from the input CSV and kept at the observation level outside the documented Douglas Farmers Loop import error.",
  "For malformed Farmers Loop dates, the real month and day are decoded from the synthesis field and the thaw year is recovered by matching each annual depth vector to the original Douglas 2014-2020 workbook; the 2022 T1 year follows the source sequence and stated 2005-2022 coverage and is flagged as approximate.",
  "The Jafarov copies are removed without using Moore dates because primary documentation and raw-file names establish that the shared observations were collected in August 2013, while Moore assigns those same rows dates in 2014 or 2018.",
]
spatial_handling = [
  "New EightMileLake and ScottyCreek positions are distinct native transect points; source interpolation is flagged CI. AFT means concern documented local1-square-metre plots or2-m-diameter point footprints, not whole10-by10-m sampling plots or area centroids. Their local support is explicit. Five older Rocha survey-line means fail point support and remain only in deferred evidence.",
  "Coordinates outside the Douglas Farmers Loop transects are used as provided in the source CSV without reprojection.",
  "Farmers Loop T1 and T2 coordinates are restored from the 2014 station sequence in the official ORNL DAAC EPSG:26906 point geometry and transformed to WGS84.",
  "GPR aggregation uses a local UTM projection selected independently for each site/date survey unit.",
]
manual_steps = [
  "Obtain the current authenticated ORNL CSV, or the maintainer-supplied download, at the unchanged Version2 filename. Place it in this folder. Required raw SHA256d35333c6499d34a866cdf8fd0c50431edec40fad7becc31093166bfbfa44a27f;121883773bytes and529862rows. Gitignored because the source CSV exceeds100MB. The pinned approved_baseline_moore_2025.csv preserves historical approved values independently of the updated extraction.",
]
known_limitations = [
  "Maintainer approved the updated20278-observation source on2026-12-07, explicitly holding back253 conflicting-date point records and5 unsupported line averages: https://github.com/jonschwenk/cusp/issues/94#issuecomment-7487418016. The1338 additions and18940 retained historical observations are approved; source key and DOI are unchanged. Published archives/latest exports are never rewritten by this update.",
  "The253 newly located Rocha points exactly repeat vectors behind5 older line-coordinate means but have2018rather than2013 dates; paper campaign years do not resolve the discrepancy. All258 representations are preserved outside canonical inputs for review; newpoint count is not inflated by appending both representations.",
  "Errington_2024 screening found 13 Moore rows within 4 km of FS 03. The one same-year 2008 row is 2.192 km away and attributed to Bourgeau-Chavez with separate site and observer identifiers. No copied Errington quadrats were established; retain both campaigns without proximity filtering. See Errington_2024/overlap_review.csv and .md.",
  "The source file labels the measurement ALT rather than supplying a separate binary permafrost field, so conversion from numeric ALT to presence is flagged as a source-context state assignment.",
  "The Jafarov source-specific filter is guarded by expected match counts (57,294 GPR and 1,297 probe rows) so a changed input cannot silently alter deduplication.",
  "The Natali filter is guarded at 1,962 valid synthesis rows; Moore assigns all of them the implausible date 2013-08-11, while the direct source records their 2016-2018 campaign dates.",
  "The Farmers Loop repair is guarded at 1,488 corrected date rows and 1,917 coordinate-restored rows. Fourteen 2014-2020 site-year depth vectors match the older Douglas deposit exactly except for one T1 2016 value; the newer Moore value is retained for that point.",
  "The T1 date 2022-09-17 is decoded from the malformed month/day field and assigned to the otherwise missing 2022 block based on the source sequence and stated temporal coverage; those rows carry date_source_approximate.",
  "Rows assigned that approximate 2022 date carry both date_assigned and date_source_approximate; validated workbook date corrections carry only the source-code-recoded flag.",
  "CALM overlap review found spatial/site-year overlap with CALM but no exact coordinate/date/depth duplicate rows; source documentation indicates ABoVE/SMALT field observations, so Moore_et_al_2025 is treated as independent for now.",
]
external_dependencies = [
  "Gitignored authenticated ORNL CSV; see README.md and input_manifest.json for retrieval, mandatory provider SHA256 and row accounting. Committed baseline, original Douglas workbook/geometry, and original Jafarov files support reproducibility.",
]
notes = "Issue94 update approved byjonschwenk on2026-12-07: https://github.com/jonschwenk/cusp/issues/94#issuecomment-7487418016. Exact instruction: Approved ingestion holding back the253+5observations. Same provider filename and Version2 label identify different snapshots; input and approved-baseline hashes remain mandatory. Stable numeric plot sorting preserves the unchanged14 workbook-vector and geometry/count guards. Approval does not create an upstream license: the paper'sCC BY4.0 is not asserted as the CSV license; original ORNL/NASA use-policy evidence remains documented. Douglas workbook and official geometry remain pinned correction companions. No new CUSP version or release authorized by this approval."
"""

import geopandas as gpd
import pandas as pd
import numpy as np
import hashlib
import json
import tomllib
from pathlib import Path
from scipy.spatial import cKDTree
from cusp.data_utils import _ROOT_DIR
from cusp import data_utils

source = "Moore_et_al_2025"

INPUT_FILE = _ROOT_DIR / "data" / source / "ABoVE_Soil_ThawDepth_Moisture_Validation_V2.csv"
JAFAROV_DIR = _ROOT_DIR / "data" / "Jafarov_2016"
FARMERS_LOOP_ACTIVE_LAYER_FILE = (
    _ROOT_DIR / "data" / source / "Active layer measurements 2014 to 2020.xlsx"
)
FARMERS_LOOP_GEOMETRY_FILE = (
    _ROOT_DIR / "data" / source / "active_layer_thaw_depths_all_sites.zip"
)
EXPECTED_JAFAROV_GPR_COPIES = 57_294
EXPECTED_JAFAROV_PROBE_COPIES = 1_297
EXPECTED_NATALI_COPIES = 1_962
EXPECTED_FARMERS_LOOP_CORRECTED_DATES = 1_488
EXPECTED_FARMERS_LOOP_COORDINATES = 1_917
CURRENT_INPUT_SHA256 = "d35333c6499d34a866cdf8fd0c50431edec40fad7becc31093166bfbfa44a27f"
BASELINE_SHA256 = "36d5ce29f7168af2533143b41c102a7e2ce0c2b4bbf0a086a9484abba1f6f895"
ROCHA_REVIEW_SITES = {"Mod_Rocha", "Sev 1_Rocha", "Sev N_Rocha", "Unb N_Rocha", "Unb_Rocha"}

FARMERS_LOOP_SPECS = {
    "Farmers-T1": {
        "plot_prefix": "Farmers-T1",
        "geometry_site": "Farmer's Loop Transect 1",
        "workbook_sheet": "Farmers1",
        "station_count": 101,
    },
    "FarmersT2": {
        "plot_prefix": "Farmers-T2",
        "geometry_site": "Farmer's Loop Transect 2",
        "workbook_sheet": "Farmers2",
        "station_count": 126,
    },
}

# The source date parser consumed FL1/FL2 as the month, the real month as the
# day, and the real day as the two-digit year, while dropping the real year.
FARMERS_LOOP_DATE_CORRECTIONS = {
    ("Farmers-T1", "2007-01-10"): "2014-10-07",
    ("Farmers-T1", "2019-01-09"): "2015-09-19",
    ("Farmers-T1", "2010-01-10"): "2016-10-10",
    ("Farmers-T1", "2014-01-10"): "2019-10-14",
    ("Farmers-T1", "2005-01-10"): "2020-10-05",
    ("Farmers-T1", "2017-01-09"): "2022-09-17",
    ("FarmersT2", "2007-02-10"): "2014-10-07",
    ("FarmersT2", "2019-02-09"): "2015-09-19",
    ("FarmersT2", "2011-02-10"): "2016-10-11",
    ("FarmersT2", "2017-02-10"): "2017-10-17",
    ("FarmersT2", "2010-02-10"): "2018-10-10",
    ("FarmersT2", "2014-02-10"): "2019-10-14",
    ("FarmersT2", "2005-02-10"): "2020-10-05",
}

FARMERS_LOOP_YEAR_VALIDATION = {
    ("Farmers-T1", "2007-01-10"): 2014,
    ("Farmers-T1", "2019-01-09"): 2015,
    ("Farmers-T1", "2010-01-10"): 2016,
    ("Farmers-T1", "2017-10-03"): 2017,
    ("Farmers-T1", "2018-10-10"): 2018,
    ("Farmers-T1", "2014-01-10"): 2019,
    ("Farmers-T1", "2005-01-10"): 2020,
    ("FarmersT2", "2007-02-10"): 2014,
    ("FarmersT2", "2019-02-09"): 2015,
    ("FarmersT2", "2011-02-10"): 2016,
    ("FarmersT2", "2017-02-10"): 2017,
    ("FarmersT2", "2010-02-10"): 2018,
    ("FarmersT2", "2014-02-10"): 2019,
    ("FarmersT2", "2005-02-10"): 2020,
}


def _farmers_loop_station_order(station_count: int) -> list[int]:
    """Recover source station order after zeroes were removed from IDs."""

    return sorted(
        range(1, station_count + 1),
        key=lambda station: (int(str(station).replace("0", "")), station),
    )


def _farmers_loop_plot_label(site_name: str, station: int) -> str:
    """Return the Moore plot label for an original-source station ordinal."""

    spec = FARMERS_LOOP_SPECS[site_name]
    if site_name == "FarmersT2" and station == 74:
        suffix = "73A"
    elif site_name == "FarmersT2" and station == 75:
        suffix = "74"
    else:
        suffix = str(station).replace("0", "")
    return f"{spec['plot_prefix']}-{suffix}"


def _load_farmers_loop_coordinates() -> dict[str, pd.DataFrame]:
    """Load observation-specific Farmers Loop coordinates from ORNL DAAC."""

    archive = FARMERS_LOOP_GEOMETRY_FILE.resolve().as_posix()
    layer = "active_layer_thaw_depths_all_sites/active_layer_thaw_depths_all_sites.shp"
    geometry = gpd.read_file(f"zip://{archive}!{layer}")
    if geometry.crs is None:
        raise RuntimeError("Farmers Loop correction geometry has no CRS.")
    geometry = geometry.loc[geometry["year"].eq(2014)].to_crs(4326)

    lookups: dict[str, pd.DataFrame] = {}
    for site_name, spec in FARMERS_LOOP_SPECS.items():
        site_geometry = geometry.loc[
            geometry["site"].eq(spec["geometry_site"])
        ].reset_index(drop=True)
        expected_count = int(spec["station_count"])
        if len(site_geometry) != expected_count:
            raise RuntimeError(
                f"Expected {expected_count} ORNL coordinates for {site_name}; "
                f"found {len(site_geometry)}."
            )
        lookups[site_name] = pd.DataFrame(
            {
                "station": np.arange(1, expected_count + 1),
                "lat": site_geometry.geometry.y.to_numpy(),
                "lon": site_geometry.geometry.x.to_numpy(),
            }
        ).set_index("station")
    return lookups


def _validate_farmers_loop_year_mapping(df: pd.DataFrame) -> None:
    """Confirm corrected thaw years against Douglas's original annual vectors."""

    workbooks = {
        site_name: pd.read_excel(
            FARMERS_LOOP_ACTIVE_LAYER_FILE,
            sheet_name=str(spec["workbook_sheet"]),
        )
        for site_name, spec in FARMERS_LOOP_SPECS.items()
    }
    expected_mismatches = {("Farmers-T1", 2016): 1}

    for (site_name, source_date), year in FARMERS_LOOP_YEAR_VALIDATION.items():
        group = df.loc[
            df["site_name"].eq(site_name)
            & df["date"].astype("string").eq(source_date)
        ]
        station_count = int(FARMERS_LOOP_SPECS[site_name]["station_count"])
        if len(group) != station_count:
            raise RuntimeError(
                f"Expected {station_count} Moore rows for {site_name}/{source_date}; "
                f"found {len(group)}."
            )

        station_order = _farmers_loop_station_order(station_count)
        year_suffix = str(year)[-2:]
        expected_depths = pd.to_numeric(
            workbooks[site_name][f"Thaw_{year_suffix}"], errors="coerce"
        ).to_numpy(dtype=float)[np.asarray(station_order) - 1]
        observed_depths = pd.to_numeric(group["ALT"], errors="coerce").to_numpy(dtype=float)
        mismatch_count = int(
            (~np.isclose(observed_depths, expected_depths, equal_nan=True)).sum()
        )
        expected_mismatch_count = expected_mismatches.get((site_name, year), 0)
        if mismatch_count != expected_mismatch_count:
            raise RuntimeError(
                f"Douglas depth-vector validation changed for {site_name}/{year}: "
                f"found {mismatch_count} mismatches, expected {expected_mismatch_count}."
            )


def repair_farmers_loop_import(df: pd.DataFrame) -> pd.DataFrame:
    """Repair malformed Douglas dates and zero-stripped station coordinates."""

    repaired = df.copy()
    # The 2026 archive sorts plot labels lexically (1,11,12,...,2), whereas
    # the original validated station sequence is numeric (1,2,...,11).
    # Restore that order stably within each site/date; equal zero-stripped
    # labels retain their original relative order. The independent annual
    # workbook vectors below must still match; no guard counts are relaxed.
    farmers_mask = repaired["site_name"].isin(FARMERS_LOOP_SPECS)
    farmers = repaired.loc[farmers_mask].copy()
    numeric_plot = farmers["plot"].astype("string").str.extract(r"-(\d+)([A-Za-z]?)$", expand=True)
    farmers["_plot_order_number"] = pd.to_numeric(numeric_plot[0], errors="coerce")
    farmers["_plot_order_suffix"] = numeric_plot[1].fillna("")
    farmers = farmers.sort_values(
        ["site_name", "date", "_plot_order_number", "_plot_order_suffix"], kind="stable"
    ).drop(columns=["_plot_order_number", "_plot_order_suffix"])
    # Leave unrelated source rows in their input order (including summation
    # order for the established dense-GPR representation).
    repaired = pd.concat([repaired.loc[~farmers_mask], farmers])
    repaired["_date_repaired"] = False
    repaired["_date_source_approximate"] = False
    repaired["_coord_repaired"] = False

    _validate_farmers_loop_year_mapping(repaired)

    source_dates = repaired["date"].astype("string")
    corrected_rows = 0
    for (site_name, source_date), corrected_date in FARMERS_LOOP_DATE_CORRECTIONS.items():
        mask = repaired["site_name"].eq(site_name) & source_dates.eq(source_date)
        expected_count = int(FARMERS_LOOP_SPECS[site_name]["station_count"])
        found_count = int(mask.sum())
        if found_count != expected_count:
            raise RuntimeError(
                f"Expected {expected_count} date repairs for {site_name}/{source_date}; "
                f"found {found_count}."
            )
        repaired.loc[mask, "date"] = corrected_date
        repaired.loc[mask, "_date_repaired"] = True
        if corrected_date == "2022-09-17":
            repaired.loc[mask, "_date_source_approximate"] = True
        corrected_rows += found_count

    if corrected_rows != EXPECTED_FARMERS_LOOP_CORRECTED_DATES:
        raise RuntimeError(
            f"Expected {EXPECTED_FARMERS_LOOP_CORRECTED_DATES} Farmers Loop date repairs; "
            f"found {corrected_rows}."
        )

    coordinate_lookups = _load_farmers_loop_coordinates()
    coordinate_rows = 0
    farmers_mask = repaired["site_name"].isin(FARMERS_LOOP_SPECS)
    for (site_name, date), group in repaired.loc[farmers_mask].groupby(
        ["site_name", "date"], sort=False
    ):
        spec = FARMERS_LOOP_SPECS[site_name]
        station_count = int(spec["station_count"])
        if len(group) != station_count:
            raise RuntimeError(
                f"Expected {station_count} valid Farmers Loop rows for {site_name}/{date}; "
                f"found {len(group)}."
            )

        station_order = _farmers_loop_station_order(station_count)
        expected_plots = [
            _farmers_loop_plot_label(site_name, station)
            for station in station_order
        ]
        observed_plots = group["plot"].astype("string").tolist()
        if observed_plots != expected_plots:
            raise RuntimeError(
                f"Farmers Loop station order changed for {site_name}/{date}; "
                "the coordinate repair cannot be applied safely."
            )

        replacement = coordinate_lookups[site_name].loc[station_order]
        anchor_mask = np.asarray(["0" not in str(station) for station in station_order])
        observed_anchor_lat = pd.to_numeric(
            group.loc[anchor_mask, "latitude"], errors="coerce"
        ).to_numpy(dtype=float)
        observed_anchor_lon = pd.to_numeric(
            group.loc[anchor_mask, "longitude"], errors="coerce"
        ).to_numpy(dtype=float)
        replacement_anchor = replacement.iloc[anchor_mask]
        max_anchor_delta = max(
            float(np.max(np.abs(observed_anchor_lat - replacement_anchor["lat"].to_numpy()))),
            float(np.max(np.abs(observed_anchor_lon - replacement_anchor["lon"].to_numpy()))),
        )
        if max_anchor_delta > 2.0e-6:
            raise RuntimeError(
                f"ORNL coordinate ordering no longer matches {site_name}/{date}; "
                f"maximum anchor delta is {max_anchor_delta:.8f} degrees."
            )

        repaired.loc[group.index, "latitude"] = replacement["lat"].to_numpy()
        repaired.loc[group.index, "longitude"] = replacement["lon"].to_numpy()
        repaired.loc[group.index, "_coord_repaired"] = True
        coordinate_rows += len(group)

    if coordinate_rows != EXPECTED_FARMERS_LOOP_COORDINATES:
        raise RuntimeError(
            f"Expected {EXPECTED_FARMERS_LOOP_COORDINATES} Farmers Loop coordinate repairs; "
            f"found {coordinate_rows}."
        )
    return repaired

def coerce_date(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, errors="coerce").dt.date


def _observation_signature(
    lat: pd.Series,
    lon: pd.Series,
    depth_cm: pd.Series,
) -> pd.MultiIndex:
    """Build the stable spatial/depth signature used for source deduplication."""

    signature = pd.DataFrame(
        {
            "lat": pd.to_numeric(lat, errors="coerce").round(6),
            "lon": pd.to_numeric(lon, errors="coerce").round(6),
            # Four decimals remove only representation noise introduced by
            # the source's meter-to-centimeter conversion. Coarser decimal
            # rounding has half-even boundary failures for three exact copies.
            "depth_cm": pd.to_numeric(depth_cm, errors="coerce").round(4),
        }
    )
    return pd.MultiIndex.from_frame(signature)


def _load_jafarov_signatures() -> tuple[pd.MultiIndex, pd.MultiIndex]:
    """Load original-source GPR and probe signatures from Jafarov_2016."""

    gpr = pd.read_csv(JAFAROV_DIR / "lvl1_gpr_alt.csv")
    gpr_signature = _observation_signature(
        gpr["lat_gpr"],
        gpr["lon_gpr"],
        pd.to_numeric(gpr["alt_gpr"], errors="coerce") * 100.0,
    )

    probe = pd.read_csv(
        JAFAROV_DIR / "prb_gpr_alt_hd.csv",
        skiprows=[0, 1, 2, 4],
        header=0,
    )
    probe_signature = _observation_signature(
        probe["lat_prb"],
        probe["lon_prb"],
        pd.to_numeric(probe["alt_prb"], errors="coerce") * 100.0,
    )
    return gpr_signature, probe_signature


def remove_jafarov_copies(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Remove Jafarov observations republished with incorrect Moore dates."""

    gpr_signature, probe_signature = _load_jafarov_signatures()
    moore_signature = _observation_signature(df["latitude"], df["longitude"], df["ALT"])
    instrument = df["ALT_instrument"].astype("string").str.strip().str.lower()
    team = df["team_name"].astype("string").str.strip().str.lower()
    is_schaefer = team.eq("schaefer")
    gpr_copies = instrument.eq("gpr") & is_schaefer & moore_signature.isin(gpr_signature)
    probe_copies = instrument.eq("probe") & is_schaefer & moore_signature.isin(probe_signature)

    counts = {
        "gpr": int(gpr_copies.sum()),
        "probe": int(probe_copies.sum()),
    }
    expected = {
        "gpr": EXPECTED_JAFAROV_GPR_COPIES,
        "probe": EXPECTED_JAFAROV_PROBE_COPIES,
    }
    if counts != expected:
        raise RuntimeError(
            "Moore/Jafarov deduplication match counts changed: "
            f"found {counts}, expected {expected}. Review the source files before proceeding."
        )

    return df.loc[~(gpr_copies | probe_copies)].copy(), counts


def remove_natali_copies(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Remove direct Natali transects republished with a false Moore date."""

    team = df["team_name"].astype("string").str.strip().str.lower()
    copies = team.eq("natali")
    count = int(copies.sum())
    if count != EXPECTED_NATALI_COPIES:
        raise RuntimeError(
            f"Expected {EXPECTED_NATALI_COPIES:,} valid Moore/Natali copies; "
            f"found {count:,}. Review the source files before proceeding."
        )
    return df.loc[~copies].copy(), count

def reconcile_archive_update(out, raw, folder, pipeline_counts=None):
    """Keep verified history stable; isolate new data and conflicting lineage."""
    baseline_path = folder / "approved_baseline_moore_2025.csv"
    if hashlib.sha256(baseline_path.read_bytes().replace(b"\r\n", b"\n")).hexdigest() != BASELINE_SHA256:
        raise RuntimeError("The approved Moore baseline snapshot changed.")
    baseline = pd.read_csv(baseline_path)
    if len(baseline) != 18_945:
        raise RuntimeError("Unexpected approved Moore baseline count.")
    # This is identity verification, not a proximity deduplication rule:
    # same source/site/day/method AND coordinate/depth differences limited to
    # floating arithmetic noise, with an unambiguous one-to-one match.
    matched = set()
    candidate_groups = dict(tuple(out.groupby(["site_id", "date", "method"], dropna=False)))
    for key, prior in baseline.groupby(["site_id", "date", "method"], dropna=False):
        current = candidate_groups.get(key)
        if current is None:
            raise RuntimeError(f"Approved source event disappeared: {key}")
        tree = cKDTree(current[["lat", "lon"]].to_numpy())
        for row in prior.itertuples():
            candidates = tree.query_ball_point([row.lat, row.lon], r=1e-10)
            candidates = [current.index[i] for i in candidates if abs(float(current.iloc[i].thaw_depth) - row.thaw_depth) <= 1e-9]
            if len(candidates) != 1 or candidates[0] in matched:
                raise RuntimeError(f"Approved observation changed or has ambiguous identity: {key}")
            matched.add(candidates[0])
    added = out.loc[~out.index.isin(matched)].copy()
    if len(matched) != 18_945 or len(added) != 1_591:
        raise RuntimeError("Unexpected Moore update yield; re-audit upstream changes.")
    legacy_hold = baseline.site_id.isin(ROCHA_REVIEW_SITES) & baseline.date.eq("2013-08-11")
    if legacy_hold.sum() != 5:
        raise RuntimeError("Expected exactly five unsupported Rocha line-location means.")
    baseline.loc[legacy_hold].to_csv(folder / "deferred_legacy_location_means.csv", index=False)
    legacy = baseline.loc[~legacy_hold].copy()
    legacy["source_update_status"] = "previously_approved_unchanged"
    legacy["quality_flag_pf_state_assumed"] = False  # retain historical flags
    audit = []
    subset = raw.loc[raw.team_name.isin(["Scotty Creek", "AlaskaTundraFire", "Eight Mile Lake", "Rocha"])].copy()
    subset["_output_site_id"] = subset.site_name.astype(str) + "_" + subset.team_name.astype(str)
    subset["_output_date"] = subset._date.astype(str)
    groups = dict(tuple(subset.groupby(["_output_site_id", "_output_date", "latitude", "longitude"])))
    extra = {}
    for index, row in added.iterrows():
        group = groups[(row.site_id, row.date, row.lat, row.lon)]
        pairs = sorted(set(zip(group["plot"].fillna("").astype(str), group["point"].fillna("").astype(str))))
        plot_count = group["plot"].nunique(dropna=False)
        # AFT point IDs are local probe replicates, documented within 1 m plots
        # or a 2 m diameter around a located transect station. Other newly
        # staged rows must identify exactly one native physical point.
        local_replicates = row.site_id.endswith("_AlaskaTundraFire") and plot_count == 1
        if not local_replicates and len(pairs) != 1:
            raise RuntimeError(f"New observation merges unsupported positions: {row.site_id}")
        rocha = row.site_id in ROCHA_REVIEW_SITES
        if rocha and row.date != "2018-08-26":
            raise RuntimeError("Unexpected Rocha date branch.")
        status = "held_republished_event_date_conflict" if rocha else "new_2023_2024_survey" if row.date[:4] in {"2023", "2024"} else "newly_usable_source_date_correction"
        record = dict(site_id=row.site_id, date=row.date, lat=row.lat, lon=row.lon,
                      thaw_depth_cm=row.thaw_depth, decision=status, native_plot_point_ids=json.dumps(pairs),
                      raw_rows=len(group), distinct_depths=int(group.ALT.nunique()),
                      native_point_count=len(pairs),
                      source_csv_data_rows=";".join(str(i) for i in group._source_data_row),
                      coordinate_support="located local plot; source-defined probe replicates" if local_replicates else "individual source point; source-interpolated transect position")
        audit.append(record)
        extra[index] = record
    audit_frame = pd.DataFrame(audit)
    audit_frame.to_csv(folder / "new_observation_audit.csv", index=False)
    rocha_hold = added.site_id.isin(ROCHA_REVIEW_SITES)
    if rocha_hold.sum() != 253:
        raise RuntimeError("Expected exactly253 conflicting Rocha point representations.")
    audit_frame.loc[audit_frame.decision.eq("held_republished_event_date_conflict")].to_csv(folder / "deferred_rocha_date_conflicts.csv", index=False)
    staged = added.loc[~rocha_hold].copy()
    if len(staged) != 1_338:
        raise RuntimeError("Unexpected eligible update count.")
    staged["pf_depth"] = np.nan  # seasonal thaw, not an independently established PF front
    staged["quality_flag_pf_state_assumed"] = True
    staged["source_update_status"] = [extra[i]["decision"] for i in staged.index]
    staged["source_native_plot_point_ids"] = [extra[i]["native_plot_point_ids"] for i in staged.index]
    staged["source_raw_row_count"] = [extra[i]["raw_rows"] for i in staged.index]
    staged["source_csv_data_rows"] = [extra[i]["source_csv_data_rows"] for i in staged.index]
    staged["source_coordinate_support"] = [extra[i]["coordinate_support"] for i in staged.index]
    # Equal-valued independent local replicates are still a source mean;
    # repeated copies of one native point are not additional replicates.
    staged["quality_flag_summary_statistic"] = [extra[i]["native_point_count"] > 1 for i in staged.index]
    staged["quality_flag_method_approximate_or_unknown"] = staged.method.eq("unknown")
    aft = staged.site_id.str.endswith("_AlaskaTundraFire")
    staged["quality_flag_coord_site_level"] = aft
    staged["quality_flag_coord_lookup_or_interpolated"] = ~aft
    staged["quality_flag_source_unit_or_code_recoded"] = staged.source_update_status.eq("newly_usable_source_date_correction")
    result = pd.concat([legacy, staged], ignore_index=True, sort=False)
    result.to_csv(folder / "processed_moore_et_al_2025.csv", index=False)
    summary = dict(current_raw_rows=529862, current_numeric_ALT_rows=224200,
                   previous_approved=18945, preserved_approved=18940,
                   deferred_legacy_area_means=5, new_candidate_points=1591,
                   deferred_republished_date_conflicts=253, staged_new_observations=1338,
                   staged_by_group={"Scotty Creek 2023-2024":320,"AlaskaTundraFire corrected dates":914,"Eight Mile Lake corrected dates":104},
                   processed_total=len(result), unchanged_historical_cells=True,
                   current_input_sha256=CURRENT_INPUT_SHA256,
                   old_input_sha256="9779507278d2c16c02502aed2abecfa4b61411f4a4fcd42ffe61b7a977ae9baa",
                   baseline_sha256_normalized_newlines=BASELINE_SHA256,
                   prior_approval_preserved_separately=True,
                   updated_source_clearance=tomllib.loads(__doc__)["release_clearance"])
    if summary["updated_source_clearance"] == "approved":
        summary["maintainer_approval"] = json.loads((folder / "maintainer_approval.json").read_text(encoding="utf-8"))
    summary["pipeline_counts"] = pipeline_counts or {}
    (folder / "update_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary))
    return result


def main(input_file=None, output_file=None, stage_update=True):
    input_path = Path(input_file or INPUT_FILE)
    if stage_update and hashlib.sha256(input_path.read_bytes()).hexdigest() != CURRENT_INPUT_SHA256:
        raise RuntimeError("Unexpected SMALT archive bytes; review before updating.")
    df = pd.read_csv(input_path, low_memory=False)
    df["_source_data_row"] = np.arange(1, len(df) + 1)
    pipeline_counts = {"raw_rows": len(df)}
    # Current-file quoting artifacts refer to the same 20 approved Barrow
    # observations, not a new site/team. Keep the established CUSP identity.
    df["site_name"] = df["site_name"].replace({"'Barrow_NSIDC'": "Barrow_NSIDC"})
    df["team_name"] = df["team_name"].replace({"'Nicholis Lewis'": "Nicholis Lewis"})

    # Drop invalid ALT
    invalid = df["ALT"].isna() | df["ALT"].eq(-9999)
    pipeline_counts["excluded_missing_ALT"] = int(invalid.sum())
    df = df.loc[~invalid]
    #drop missing lat and lon
    valid_coordinates = df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)
    pipeline_counts["excluded_missing_or_invalid_coordinates"] = int((~valid_coordinates).sum())
    df = df.loc[valid_coordinates]

    df, removed_jafarov = remove_jafarov_copies(df)
    df, removed_natali = remove_natali_copies(df)
    pipeline_counts.update(removed_Jafarov_GPR=removed_jafarov["gpr"], removed_Jafarov_probe=removed_jafarov["probe"], removed_Natali=removed_natali)
    df = repair_farmers_loop_import(df)

    # Parse dates
    df["_date"] = coerce_date(df["date"])
    pipeline_counts["excluded_unusable_dates"] = int(df["_date"].isna().sum())
    df = df.dropna(subset=["_date"])
    pipeline_counts["raw_ALT_rows_after_exclusions"] = len(df)
    if sum(v for k,v in pipeline_counts.items() if k != "raw_rows") != pipeline_counts["raw_rows"]:
        raise RuntimeError("Raw SMALT row accounting does not reconcile.")

       

    # keys should already be defined as:
    keys = ["site_name", "latitude", "longitude", "_date"]
    
    if "ALT_instrument" in df.columns:
        instrument = df["ALT_instrument"].astype("string").str.strip().str.lower()
        df["_instrument_method"] = instrument.map(
            {
                "probe": "tp",
                "thermal probe": "tp",
                "thaw probe": "tp",
                "gpr": "gp",
                "ground penetrating radar": "gp",
            }
        )
        unknown_instrument = instrument.notna() & instrument.ne("") & df["_instrument_method"].isna()
        df.loc[unknown_instrument, "_instrument_method"] = "unknown"
    else:
        df["_instrument_method"] = pd.NA

    # Vectorized grouping avoids one Python callback per nearly unique point.
    result = (
        df.groupby(keys, dropna=False, as_index=False)
        .agg(
            _thaw_depth=("ALT", "mean"),
            _native_count=("ALT", "size"),
            _method_nunique=("_instrument_method", "nunique"),
            _method_first=("_instrument_method", "first"),
            _team_nunique=("team_name", "nunique"),
            _team_first=("team_name", "first"),
            _date_repaired=("_date_repaired", "any"),
            _date_source_approximate=("_date_source_approximate", "any"),
            _coord_repaired=("_coord_repaired", "any"),
        )
    )
    result["_method"] = result["_method_first"].where(
        result["_method_nunique"].eq(1),
        "unknown",
    ).fillna("unknown")
    result["team_name_out"] = result["_team_first"].where(result["_team_nunique"].eq(1), pd.NA)
    pipeline_counts["exact_coordinate_date_groups_before_GPR_cells"] = len(result)

    # Build output
    site_part = result["site_name"].astype(str)
    team_part = result["team_name_out"].fillna("").astype(str)  # avoids "_<NA>" in IDs
    site_id = site_part.where(team_part.eq(""), site_part + "_" + team_part)
    out = pd.DataFrame({
        "site_id": site_id,
        "date": result["_date"].astype("string"),
        "lat": result["latitude"],
        "lon": result["longitude"],
        "thaw_depth": result["_thaw_depth"],
        "method": result["_method"],
        "source": source,
        "quality_flag_summary_statistic": result["_native_count"].gt(1),
        "quality_flag_source_unit_or_code_recoded": result["_date_repaired"],
        "quality_flag_date_assigned": result["_date_source_approximate"],
        "quality_flag_date_source_approximate": result["_date_source_approximate"],
        "quality_flag_coord_lookup_or_interpolated": result["_coord_repaired"],
        "_native_count": result["_native_count"],
    })

    gpr_mask = out["method"].eq("gp")
    gpr = data_utils.aggregate_gpr_points(
        out.loc[gpr_mask].copy(),
        spacing_m=5.0,
        native_count_column="_native_count",
    )
    non_gpr = out.loc[~gpr_mask].drop(columns="_native_count").copy()
    out = pd.concat([gpr, non_gpr], ignore_index=True, sort=False)
    pipeline_counts["retained_GPR_cells"] = len(gpr)
    pipeline_counts["candidate_observations_before_update_review"] = len(out)

    out["pf_observed"] = pd.Series(1, index=out.index, dtype="Int64")
    out["pf_depth"] = out["thaw_depth"]
    out["obs_limit"] = np.nan

    # Final column order
    core_columns = [
        "site_id", "date", "lat", "lon", "thaw_depth", "pf_observed",
        "pf_depth", "obs_limit", "method", "source",
    ]
    provenance_columns = [
        "gpr_native_count", "gpr_aggregation_spacing_m",
        "quality_flag_summary_statistic",
        "quality_flag_source_unit_or_code_recoded",
        "quality_flag_date_assigned",
        "quality_flag_date_source_approximate",
        "quality_flag_coord_lookup_or_interpolated",
    ]
    out = out[core_columns + provenance_columns]
    
    data_utils.check_columns(out)

    if not stage_update:
        out.to_csv(output_file or (_ROOT_DIR / "data" / source / f"processed_{source.lower()}.csv"), index=False)
    print(
        f"Removed {removed_jafarov['gpr']:,} Jafarov GPR and "
        f"{removed_jafarov['probe']:,} Jafarov probe copies plus "
        f"{removed_natali:,} Natali copies; repaired "
        f"{EXPECTED_FARMERS_LOOP_CORRECTED_DATES:,} Farmers Loop dates and "
        f"{EXPECTED_FARMERS_LOOP_COORDINATES:,} coordinates; extracted {len(out):,} candidate rows before update review."
    )
    if stage_update:
        return reconcile_archive_update(out, df, INPUT_FILE.parent, pipeline_counts)
    return out

if __name__ == "__main__":
    main()
