**Issue 88: IngemanNielsen_2026_Kangerlussuaq**

**112 observations supported for review**, at **111 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

112 observations have individually mapped, surveyed, or runway-offset positions, using 111 distinct coordinate pairs. I converted the supplied GR96/UTM coordinates to latitude/longitude. Report section 3.3 documents the reconstruction and estimates±2 m for georeferenced maps specifically; that is not a uniform accuracy claim for every location. Six unlocated holes are held; they also lack a usable frozen-ground result.

## Time coverage

Field records span October 1952–August 2016. Where an observation day is unknown within a multi-day drilling range, I use a flagged midpoint and preserve both endpoints. The report supplies an actual 29 July 2005 frost observation for KAN2005-01, so that date takes precedence over its drilling-range midpoint.

## Duplication check

Compared with all 84,711 pre-batch CUSP observations: nothing is within 5 km (nearest 7.38 km). No cross-source records removed. Two native investigations share one coordinate but remain separate observations.

## Interpretation

56 observations give seasonal thaw depth (60.96–580 cm). 55 others are contextual permafrost-presence bounds, and one pit explicitly did not reach frost. Winter readings are not summer thaw depths; the workbook’s “To” column is only a plotting extent and is never a measured frozen boundary.

Example: R-70 reports frozen ground at 9 feet in November 1955. It becomes presence by 274.32 cm with no exact thaw/permafrost depth. TP#1 instead supports “not reached within 119 cm,” with no claim below 119 cm.

The report you downloaded resolves two 2016 drilling refusals as frost-table observations at 580 and about 340 cm, now staged with uncertainty flags. It also shows KAN2005-04 remained ice-free because of salt despite subzero temperatures. Its 170 cm zero-temperature crossing stays provenance only: CUSP keeps contextual thermal presence within the assessed 500 cm profile, with no physical thaw depth.

## Reuse terms

The original Figshare dataset declares CC BY 4.0. Attribution is included. Reuse remains your release decision.

## Validation and files

160 investigations accounted for: 112 staged; 38 without a positive frozen detection, 6 without coordinates, 2 with doubtful/possible-ice evidence, and 2 without dates held. The workbook matches Figshare MD5. The report SHA256, page references and four record-specific interpretations are preserved. Checksums, row accounting and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/processed_ingemannielsen_2026_kangerlussuaq.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/process_ingemannielsen_2026_kangerlussuaq.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/citation.bib) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/processing_audit.csv) · [Input checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/input_sha256.json) · [Report interpretation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/IngemanNielsen_2026_Kangerlussuaq/report_interpretation.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://doi.org/10.11583/dtu.33328359.v1)

</details>

## Potential blockers for ingestion

Review contextual presence for winter observations and saline cryotic KAN2005-04. The report is now available and has been checked; the access problem is resolved. KAN2016-01 still reports only possible ice at refusal, and R-154’s frost evidence remains doubtful, so both stay held. All staged rows remain `needs_review`.



**Issue 89: Wilson_2024_Bethel**

**683 observations supported for review**, at **683 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

683 staged boreholes have individual latitude/longitude positions. The dataset authors recovered these from original report maps in ArcGIS Pro; they are mapped locations, not newly surveyed GPS points. Horizontal accuracy and datum are unspecified, so that uncertainty is flagged.

## Time coverage

10 September 1974–15 December 2004, using drilling dates rather than report years. Two dates written with backslashes are unambiguously 14 and 15 November 1988 and are normalized.

## Duplication check

Compared with all 84,711 pre-batch observations. Modern Jones Bethel measurements are nearby (nearest 285 m) but no nearby same-day match was found. Repeated source Site_ID strings belong to different projects/locations; I preserve each and append its source row identifier to avoid merging distinct holes. No exact native duplicate rows were found.

## Interpretation

576 records explicitly report permafrost: 507 have a positive reported top depth (20–850 cm); 69 have only a surface-zero or missing top and stay as presence bounds. 107 report no permafrost within the drilled profile. 79 say the permafrost result is unknown and are held. These are source interpretations, not new thermal confirmations or annual maximum thaw depths.

Example: 2004-DOT-TH04-96 has permafrost top 6.9 m but a compiled hole bottom 6.1 m. I checked the original report’s Table A-01 and log (PDF 25/32): both show a 30-foot hole. I use 9.144 m for its observation limit, flag the correction, and retain the original 6.1 m in the audit. This resolves the inconsistency without dropping the observation.

## Reuse terms

Arctic Data Center declares CC 0. The original reports are linked for provenance; their separate terms are not assumed to be identical. The full original report is not redistributed.

## Validation and files

762 rows accounted for: 683 staged, 79 unknown-state rows held. All 683 individual locations/dates parse; 107 non-detections have positive limits (3.2–36 m). Original CSV matches provider MD5. Checksums, row accounting, boundary checks and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/processed_wilson_2024_bethel.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/process_wilson_2024_bethel.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/citation.bib) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/processing_audit.csv) · [Input checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/input_sha256.json) · [Original log correction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wilson_2024_Bethel/original_report_check.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://doi.org/10.18739/A2P55DJ80)

</details>

## Potential blockers for ingestion

Review the historical source classifications and map-derived location uncertainty. Drilling methods are not provided consistently, so they remain unknown and flagged. Frozen-section bottom markers such as “>” are preserved as source text and never turned into exact boundaries. All staged rows remain `needs_review`.



**Issue 90: Wendt_2024_Adventdalen**

**12 observations supported for review**, at **12 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

All 12 coring stations have individual WGS84/UTM33N coordinates, converted to latitude/longitude. Three thaw values are single readings at the core. Nine are local replicate means centered on that known core, with published offsets 10 and 20 m in cardinal directions; these are flagged as summaries, not independent GPS positions for every probe.

## Time coverage

10 and 13 September 2023. April–May 2023 drilling dates describe core collection and are preserved separately; they are not thaw-measurement dates.

## Duplication check

Compared with all 84,711 pre-batch observations, including nearby CALM and Palmtag records. The closest existing location is 13 m away, but no nearby same-day observations match. The paper’s 2021 estimates based on CALM grids are not added as new field observations.

## Interpretation

Use the observed in-situ thaw-depth column, not the subsidence-corrected ALT.

Example: A 1 was cored in April, but its September 10 thaw reading is 141 cm. The workbook adds 9.8 cm of modeled subsidence to obtain 150.8 cm. CUSP gets 141 cm onSeptember 10; the correction and 150.8 cm value remain provenance only. At E 3, the workbook’s mean does not reconcile with a nominal nine whole-centimetre readings; I preserve the reported mean and do not invent underlying measurements or a sample count.

## Reuse terms

Zenodo declares CC BY 4.0; cite dataset creator Lotte Wendt and the associated methods paper. Reuse remains your release decision.

## Validation and files

12 station records, 12 distinct coordinate pairs; thaw depths 51.6–196 cm. Nine summaries and three single readings are distinguished. Original-file checksum, coordinate transform, corrected-versus-observed separation, row counts and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/processed_wendt_2024_adventdalen.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/process_wendt_2024_adventdalen.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/citation.bib) · [Input checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wendt_2024_Adventdalen/input_sha256.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://zenodo.org/records/11187360)

</details>

## Potential blockers for ingestion

Please review the nine local means with their 20 m radius and E 3’s unclear replicate count. The source does not provide the constituent probe readings. No additional station coordinates are missing. All staged rows remain `needs_review`.



**Issue 91: Koch_2020_Ponds**

**11 observations supported for review**, at **11 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

11 unique events are staged at 11 CALON positions. The detailed accuracy statement says CALON locations were recorded with recreation-grade GPS, accurate on the scale of metres; distinct landscape rows have distinct coordinates. 13 Chipp rows are held because the source explicitly says their individual positions were not recorded: their coordinate is only the center of a 250×500 m area.

There is a metadata inconsistency: generic latitude/longitude definitions say “lake center,” while the detailed accuracy statement distinguishes CALON GPS positions from unlocated Chipp samples. I followed the detailed statement and flag this for review; the rounded RDC309 coordinate has no demonstrated metre-level precision.

## Time coverage

Staged readings: 2–4 August 2016. The held Chipp observations are from 16–18 July 2012.

## Duplication check

Compared with all 84,711 pre-batch observations; nothing lies within 5 km (nearest 11.0 km). Within this file, the 85 cm refusal repeated at the same GPS/date/landscape with two permeameter screen depths is treated as one probe event; both source rows remain in the audit.

## Interpretation

The source interprets refusal as thaw depth because soils are fine-grained and there were no obvious rock strikes; that assumption is flagged. Permeameter screen depth is not the probe limit.

Example: the ATQ200 sand-bluff row says refusal “>120 cm,” while its permeameter test depth is 29 cm. CUSP records no permafrost reached within 120 cm, with no exact thaw depth and no claim below 120 cm. The other 10 retained events have observed refusal depths 28–85 cm.

## Reuse terms

USGS declares CC 0. Reuse remains your release decision.

## Validation and files

27 rows accounted for: 11 unique events staged, 13 unlocated Chipp rows held, 2 CALON rows missing refusal held, and 1 repeated probe result audited. Checksums, row counts, censoring rules and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/processed_koch_2020_ponds.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/process_koch_2020_ponds.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/citation.bib) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/processing_audit.csv) · [Input checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Koch_2020_Ponds/input_sha256.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://doi.org/10.5066/P9US8C5X)

</details>

## Potential blockers for ingestion

Review the CALON metadata wording conflict and the treatment of the repeated 85 cm probe. Chipp needs a point-level GPS/map crosswalk before its observations can be added; the package inventory has only this table and metadata, and quoted filename/site searches found no recoverable point geometry. The coordinate label preserves that future recovery task. All staged rows remain `needs_review`.



**Issue 92: Stantec_2023_Arctic_Bay**

**15 observations supported for review**, at **15 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

15 individually identified boreholes have handheld-GPS coordinates in Table 2-1. Its easting/northing headings are swapped: 559,000-scale values are eastings and 8,104,000-scale values northings, confirmed by the map grid. I converted NAD83/UTM16N to latitude/longitude and retained the original numbers.

## Time coverage

12 winter holes have exact log dates 15–16 November 2020. The three summer holes are dated only to 16–22 July 2022; I use 19 July as a flagged midpoint and retain that range.

## Duplication check

Compared with all 84,711 pre-batch observations: nothing is within 5 km (nearest 144 km). Each native hole is retained once; laboratory samples are not additional field observations.

## Interpretation

Three summer holes provide measured thaw depths 70,80 and 110 cm. The 12 winter holes support contextual permafrost presence with an observation limit at each hole bottom; they do not provide winter “active-layer thickness.” Presence uses the report’s interpretation and is flagged because thermal persistence was not measured separately.

Example: BH22-01 has 110 cm measured July thaw and a 210 cm drilled bottom. These are separate fields. Its ice-rich layer at 160 cm does not replace the measured thaw depth. A winter hole may support presence within a 1,020 cm profile while its exact permafrost-table depth stays blank.

## Reuse terms

The Stantec report restricts project/client reliance and third-party use; no general open redistribution license was identified. I staged the scientific facts and report these restrictions for your decision. The full PDF is not redistributed.

## Validation and files

All 15 native holes accounted for: 3 measured July thaw records and 12 bounded-presence records. Original source SHA256 and page citations are saved; projected coordinates, positive limits and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/processed_stantec_2023_arctic_bay.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/process_stantec_2023_arctic_bay.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/citation.bib) · [Source URL and checksum](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Arctic_Bay/provenance.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://downloads.cgs-pals.ca/arctic_bay/drainage_geotechs/drainage_geotech.pdf)

</details>

## Potential blockers for ingestion

Review the winter presence assumption and the assigned July dates. Destructive air-blast drilling limits ice descriptions. Winter frozen profiles alone do not prove two-year persistence; the staged interpretation follows the report’s permafrost context. Reuse decision remains with you. All staged rows remain `needs_review`.



**Issue 93: Stantec_2023_Gjoa_Haven**

**9 observations supported for review**, at **9 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

All 9 boreholes have individual NAD83/UTM15N positions in Table 2-1 and matching original logs, converted to latitude/longitude. Coordinates identify the actual holes; no community centroid is substituted.

## Time coverage

15–17 June 2022, from original logs. Eight logs repeat a date beside the thaw reading. BH22-09 leaves that reading-date box blank, so its drilling date 17 June is used and flagged as assigned.

## Duplication check

Compared with all 84,711 pre-batch observations: nothing is within 5 km (nearest 370 km). Each native hole is retained once; core samples and laboratory measurements are not separate thaw events.

## Interpretation

The logs give June thaw depths 24–54 cm. These are seasonal readings, not annual maximum active-layer thickness. Some logs also infer a deeper permafrost table from ice structures; that is a different interpretation and is not entered as an exact measured boundary.

Example: BH22-01’s dated reading is 40 cm on 15 June. Its deeper inferred permafrost table near 1.2 m and 2.95 m hole bottom do not change that reading: CUSP gets thaw 40 cm, observation limit 295 cm, and no exact permafrost depth.

## Reuse terms

The Stantec report limits project/client reliance and third-party use; no general open redistribution license was identified. These terms are reported for your decision, and the full report is not redistributed.

## Validation and files

9 logs individually inspected against their table positions; 9 observations staged. Thaw depths 24–54 cm and hole bottoms 65–295 cm stay separate. Source SHA256/page references, coordinates, row counts and deterministic rerun passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Validation map, data and reproducible processing</summary>

![Source locations and depths](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/validation_map.png)

Maps display source locations; repeated coordinates are summarized by median only for display. Depths and observation limits have separate panels.

[Processed observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/processed_stantec_2023_gjoa_haven.csv) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/process_stantec_2023_gjoa_haven.py) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/validation_statistics.json) · [Exact plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/validation_plot_data.csv) · [Source evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/README.md) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/citation.bib) · [Source URL and checksum](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Stantec_2023_Gjoa_Haven/provenance.json)

[Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/plot_source_review.py) · [Baseline spatial check code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/audit_round3_engineering.py) · [Primary source](https://downloads.cgs-pals.ca/gjoa_haven/drainage_geotechs/drainage_geotech.pdf)

</details>

## Potential blockers for ingestion

Review use of the drilling day for BH22-09 and contextual permafrost presence: a June frozen boundary does not independently establish two-year persistence. Reuse decision remains yours. All staged rows remain `needs_review`.
