> Historical review: coordinate eligibility and counts below are superseded by the [5 December audit](../../2026-12-05-coordinate-audit/staged-sources.md). Retained as the extraction and interpretation history.

# Completed engineering, thermal and spatial review

All supported factual extractions are staged with release clearance needs_review.
Original copyrighted engineering PDFs are linked and pinned by hash; their
full texts are not reposted. Actual reuse restrictions are reported for the
maintainer's decision and do not block factual processing.

| Issue | Result |
|---|---|
|52|23 visually checked original PF-labelled shot holes; documented archive year1975 and depth bounds.|
|53|27 summer frozen-ground probe endpoints.|
|59|No qualifying thermal inference; full channel audit below.|
|60|557 numeric frost-tube measurements; individual-grid ambiguity preserved using joint two-grid support for282.|
|61|No recovered measurement database; specific access gap documented separately.|
|69|All430 Bylot means at published coarse study-site support.|
|70|10 original Inuvik logs, exact coordinate table recovered.|
|71|7 original Iqaluit holes with map-derived positions; possible frost and duplicate print separately audited.|
|72|95 original Haines auger logs, all bounded non-detections;8 individual map locations and87 corridor positions.|

Full processing, examples, coordinates, dates, exclusions and reuse facts are
in each source folder and its corresponding issue. Haines boulder refusal
limits observation reach; it is not a reason to discard a valid non-detection.
The accessible appendix has95 auger logs versus106 mentioned in narrative;
11 missing logs are not invented. The21 pits are extracted separately rather
than silently assigned the statement applying to test borings.

The NPR–A geodatabase selection is reproducible with `audit_npra.py` and the
pinned original catalog ZIP in `data/DGGS_2025_NPRA`. Every one of23 linked
original card photos was inspected; source URLs and photo hashes preserve that
check. NOAA1986 printedp33 explicitly defines the year suffix in seismic-line
numbers. The card177 depth correction and card39 endpoint inconsistency are
preserved, not converted into exact front depths.

## 59: thermal prerequisite fails

All eight boreholes in the [original Zenodo release](https://zenodo.org/records/18154425)
were inspected: 52,351 timestamp rows and 36 indexed channel columns, including
repeated-depth channels and a source mean. These are not independent observation
counts. Duplicate CS-1 `T_10cm` headers remain separate by column index.

Seven boreholes cover only 2024–2025, about 336–381 days. Only CS-1 spans
2021–2025. Its deepest 170 cm channel has 7,545 valid values, 940 positive values
in 2021/2023/2024, range −4.046 to 1.425°C and a maximum valid-data gap of
1,526 hours (63.58 days). Its longest consecutive nonpositive span is only
631.25 days, even **ignoring all gaps and instrument uncertainty**. Every other
channel has a shorter span. This optimistic screen fails the minimum two-year
duration before questions of coverage, uncertainty or thermal interpolation arise.
No new consequential permafrost inference algorithm is being approved.

Do not substitute negative annual means, winter readings or positive values at
discrete sensors for continuous-profile boundaries. There are zero confident
canonical rows under current rules. Longer monitoring or independently supported
site interpretations may make this source useful later. CC BY 4.0 is explicit.

Download these three original files into an input directory, then run
`python audit_thermal.py INPUT_DIRECTORY --output thermal_channels.json`.
The standard-library script checks all provider MD5s and asserts file, row,
channel and maximum-span counts. `thermal_channels.json` is the exact output.

| File | Original download | Provider MD5 |
|---|---|---|
| Kamik_F38.zip | [Download](https://zenodo.org/api/records/18154425/files/Kamik_F38.zip/content) | `16b8f487c02c65d3e8e74c93a36292a6` |
| Parsons_E02.zip | [Download](https://zenodo.org/api/records/18154425/files/Parsons_E02.zip/content) | `16e1fc93123b37c37b1151e4e53f32fe` |
| TukTuk_A12.zip | [Download](https://zenodo.org/api/records/18154425/files/TukTuk_A12.zip/content) | `3d9580487e30d0ab7711db2bf64daa4c` |
