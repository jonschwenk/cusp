**Issue 81: Dillard_2024_Teller27**

**20 observations supported for review at 20 distinct coordinate pairs.** Ready for scientific and reuse review; four logger rows contain no thaw measurement.

## Coordinates

The source publishes a position for each moisture sensor, with a KML companion. Each retained value is a local mean around that located instrument, not five separately surveyed points; latitude/longitude are not copied from the watershed center.

## Time coverage

All thaw measurements are installation observations from **4 July 2022**. The moisture network continued into 2023, but that does not add thaw visits.

## Duplication check

Compared with the current 84,711-observation table, including Ely's 58 rows and the updated Moore source's 20,278 rows: no same-date observation lies within 10 m. One same-year neighbor is Hanston's 21 July 2022 Teller visit, with a different date and value; no proven republished observation was removed.

## Interpretation

The positive source means are thaw-probe depths in centimeters; `pf_observed=1`, `thaw_depth=reported mean`, with `pf_depth` and `obs_limit` blank. Nineteen lists contain five numbers, while SM4D's six comma-separated entries average to its reported **13.75 cm**; the raw list and parsed count are preserved instead of imposing the dictionary's seven or guide's five.

For SM1B, the five values **18, 14, 34, 18 and 29 cm** average to **22.6 cm**. Its note describes near-surface cobbles, without saying the thaw probe stopped on rock: the mean is staged with an obstruction caution. The separate “bedrock with corer” notes are not reinterpreted as thaw-probe refusals.

## Reuse terms

The [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.15485/2425965) declares **CC BY 4.0**. Citation and attribution are preserved; clearance remains `needs_review`.

## Validation and files

24 input rows = 20 retained local means + four logger nonmeasurements. Depths span **8–35.8 cm**; the source-level checksum, replicate arithmetic, coordinate/date and deterministic-processing checks passed.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

Repeated visits are displayed as the temporal median at each physical position; the linked observation CSV keeps every visit. No numeric permafrost-depth observations are claimed.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/process_dillard_2024_teller27.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/review/plot_observations.csv)

[All staged fields](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/processed_dillard_2024_teller27.csv)

[Display medians/counts/date ranges](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/review/plot_position_medians.csv)

[Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Dillard_2024_Teller27/overlap_review.json)

</details>

## Potential blockers for ingestion

No technical blocker was identified for the 20 staged means. Rocky-ground notes and the SM4D list/protocol discrepancy remain visible limitations; maintainer scientific and release approval is still required.


**Issue 82: Sloan_2014_BEO**

**1,090 observations supported for review at 48 distinct coordinate pairs.** Ready for scientific and reuse review; 62 missing-value rows are excluded.

## Coordinates

Each position is reconstructed from four surveyed corners of a **1 × 1 m vegetation plot**, using the documented NAD83 / UTM zone 4 CRS and converting to WGS84. The observations average five probes around that small plot's margin; this is local plot support, not a coordinate assigned to an entire ice-wedge polygon.

## Time coverage

Actual dates span **16 June 2012–13 September 2013**, across 23 visits. The first rows precede the package's 18 June 2012 coverage start; the actual rows are retained. The 29 September 2012 coordinate-survey date is kept separate from measurement dates.

## Duplication check

The current 84,711-row table contains no same-date point within 10 m. There are 72 same-year nearby comparisons to Moore's NGEE observations, with different dates and values; those are preserved as independent visits rather than removed by proximity. Native plot IDs and the five-probe protocol are retained; no proven copy was removed.

## Interpretation

The source reports thaw depth as a five-probe mean in centimeters, measured from the top of green moss; submerged soil surfaces were felt through water. For **A1C on 16 June 2012**, the reported **6.2 cm** is staged as `pf_observed=1`, `thaw_depth=6.2`; `pf_depth` and `obs_limit` stay blank. No standing-water depth is added. Sixty `-9999` entries and two malformed `-99999` entries remain missing, not absence observations.

## Reuse terms

The [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1121134) declares **CC BY 4.0**. The full source citation is preserved; clearance remains `needs_review`.

## Validation and files

1,152 input rows = 1,090 positive plot means + 62 missing entries. Depths span **3.7–53.4 cm**; all 48 plots have four source corners, and source checks passed for conversion, dates, null handling, row accounting and deterministic outputs.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

Repeated visits are displayed as the temporal median at each physical position; the linked observation CSV keeps every visit. No numeric permafrost-depth observations are claimed.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/process_sloan_2014_beo.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/review/plot_observations.csv)

[All staged fields](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/processed_sloan_2014_beo.csv)

[Display medians/counts/date ranges](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/review/plot_position_medians.csv)

[Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sloan_2014_BEO/overlap_review.json)

</details>

## Potential blockers for ingestion

No technical blocker was identified for the 1,090 staged means. Positions support small plots and local replicate means, without claiming exact individual probe offsets; maintainer scientific and release approval remains required.


**Issue 83: Hollister_2022_ITEX**

**0 observations supported for review at 0 individually located coordinate pairs.** All 9,284 nonnegative records are held: 9,196 positive depths and 88 ambiguous zeros. Another 28 negative missing sentinels are excluded.

## Coordinates

All 27 annual originals were recovered. Hollister's dissertation Appendix A supplies numbered plot layouts and 10 m scales, but no geographic anchors or north orientation; the Barrow dry layout also has 253 m and 275 m breaks. Regional/community maps, the 2020 site tables, current community/density/phenology/microclimate metadata, a methods supplement and BAID service checks did not supply the missing table linking plot IDs to mapped positions. Community coordinates cannot locate the 192 physical plots, so canonical coordinates stay blank.

## Time coverage

Source dates span **14 June 1995–23 August 2024**, with gaps between the 27 annual files. Both compact dates and month/day/year dates were parsed explicitly; year, month and day-of-year fields agree for every row.

## Duplication check

The experiment is identified by its original control/warmed plot IDs, distinct from annual CALM grids or the NGEE warming experiment. The current CUSP source inventory and relevant native-source identities were checked; unresolved individual locations prevent a reliable event-level position comparison. No row is removed as a proven copy, and equal values or nearby communities are not a duplicate rule.

## Interpretation

Controls report means of one to four corner probes; warmed plots report a center probe. **BDC05 on 14 June 1995 reports 0 cm**: that alone does not establish permafrost at the surface, so its proposed state and canonical depths remain blank and the row is held. **ADE14 on 17 August 1999 reports 131 cm**: that positive value is preserved as held evidence, rather than capped or converted to absence using the general “beyond 130 cm” caveat. The methods also warn about rock stops and over-probing without identifying affected rows.

## Reuse terms

The [ADC source package](https://arcticdata.io/catalog/view/doi:10.18739/A22J68580) declares **CC BY 4.0**. The hold is scientific location support, not a reuse veto; metadata records this whole source as `deferred`.

## Validation and files

9,312 source rows are fully accounted for, all provider MD5 checks passed, and no `processed_*.csv` is emitted. The extraction preserves plot/treatment IDs, raw depths, parsed dates, the 88 zeros and all exclusion reasons. Source checks passed for dates, checksums, held-row accounting and deterministic extraction.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

The figure shows source location context, where available, and nonspatial held values. It does not display inferred individual observation positions or imply that the held rows have passed location eligibility.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/process_hollister_2022_itex.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/review/plot_observations.csv)

[Held factual extraction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Hollister_2022_ITEX/deferred_observations.csv)

</details>

## Potential blockers for ingestion

All 9,284 held records need geographically anchored plot positions or a labeled layout with an origin and orientation. The 88 zeros also need endpoint interpretation; the 28 negative values are already excluded as nonmeasurements. No named original measurement file remains inaccessible.

No observations have been added. Closing with `coordinates: approximate` so this source can be revisited when its individual observation locations are recovered.


**Issue 84: Liang_2023_Indigirka**

**0 observations supported for review at 0 individually located coordinate pairs.** All 212 S4 records are extracted and held for individual-position recovery.

## Coordinates

Five site labels share four published coordinate pairs, but the paper says leveling observations were taken every 5 m along transects and soil columns were taken near selected trees. Figure 1 locates study sites, without a point-order/transect geometry or tree-ID coordinate crosswalk. Source coordinates are preserved as context only; they are not assigned to the constituent observations.

## Time coverage

The source spans **14 July 2010–2 August 2013**. Eighteen rows have date ranges; both ends are preserved and are not presented as exact field days.

## Duplication check

The current source registry/citations and the separately archived GTN-P S5 grid were checked. S5 is excluded from this candidate; 24 S4 rows attributed to Shingubara (2019) retain that provenance. There are 129 repeated-looking complete rows, but missing replicate IDs prevent proving they are copies; none is silently removed.

## Interpretation

S4 distinguishes **173 leveling measurements, 15 soil-column measurements and 24 published-data rows**. For **site B on 14 July 2010**, S4 reports **17.5 cm** with “Leveling measurement” and the site coordinate **70.63743 N, 148.15483 E**. A proposed CUSP thaw value could be 17.5 cm, but that coordinate does not identify the particular transect point; the row is held with canonical `lat/lon` blank. Model-inserted values from the paper never enter the extraction.

## Reuse terms

[PANGAEA S4](https://doi.pangaea.de/10.1594/PANGAEA.961876) declares **CC BY 4.0**. Citation and underlying published-data attribution are preserved; the source is `deferred` for location support.

## Validation and files

All 212 source rows, methods, tree IDs, comments and date ranges are preserved with checksummed originals and a row audit. No `processed_*.csv` exists. Source checks passed for accounting, coordinate withholding and deterministic extraction.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

The figure shows source location context, where available, and nonspatial held values. It does not display inferred individual observation positions or imply that the held rows have passed location eligibility.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/process_liang_2023_indigirka.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/review/plot_observations.csv)

[Held factual extraction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Liang_2023_Indigirka/deferred_observations.csv)

</details>

## Potential blockers for ingestion

The 173 leveling rows need transect anchors, orientation and point identities; 15 soil-column rows need tree positions; 24 published rows need original sampling-position linkage. These are specific scientific location gaps, not failed retrieval of the S4 file or a reuse restriction.

No observations have been added. Closing with `coordinates: approximate` so this source can be revisited when its individual observation locations are recovered.


**Issue 85: PetitBon_2025_Chevak**

**0 observations supported for review at 0 individually located coordinate pairs.** All 798 measurements are extracted and held because the 42 experimental plots remain unlocated.

## Coordinates

The provider supplies an experiment-area box: **61.436885–61.438581 N, −165.446697–−165.442966 E**, not individual plot GPS. All five source-table schemas, same-heath functional-trait and greenhouse-gas companions, and the investigators' project description were checked; they provide no geographically anchored plot/treatment layout. No points are distributed arbitrarily inside the box.

## Time coverage

Actual thaw observations cover **6 June–2 August 2022** and **7 June–31 July 2024**, with ten and nine visits respectively. There are no 2023 thaw rows in this file; broader project coverage is not substituted for observation dates.

## Duplication check

Compared source identities and dates with the 2023 Old Chevak storm-impact observations: this is the separate seven-block, factorial warming/flooding experiment. A shared locality or investigator does not establish a repeated observation. No proven copy is removed; event-level location comparison awaits plot positions.

## Interpretation

For **block 1, ambient temperature, no flooding on 6 June 2022**, the source reports **14.0 cm**. This could become a seasonal thaw-depth observation once its plot is located; currently it remains held with canonical `lat/lon` blank. Treatment codes are preserved, and the metadata's active-layer interpretation is not promoted to an annual maximum. The precise flooded reference surface and endpoint checks are not fully described.

## Reuse terms

The [ADC package](https://arcticdata.io/catalog/view/doi:10.18739/A2XW47Z2F) declares **CC0 1.0**. The whole source is `deferred` because individual location support is unresolved, independently of those permissive terms.

## Validation and files

798 rows = 42 plot/treatment combinations × 19 dates; all contain positive numeric depths. Checksummed originals, date parsing, treatment identities and deterministic extraction passed source checks. No `processed_*.csv` is emitted; the figure shows the source area box and a nonspatial plot of held values.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

The figure shows source location context, where available, and nonspatial held values. It does not display inferred individual observation positions or imply that the held rows have passed location eligibility.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/process_petitbon_2025_chevak.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/review/plot_observations.csv)

[Held factual extraction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/PetitBon_2025_Chevak/deferred_observations.csv)

</details>

## Potential blockers for ingestion

All 798 records need a plot/block/treatment-to-position crosswalk or a georeferenced labeled layout. Source methods also leave flooded-surface and endpoint details as limitations for a future located subset. No named measurement file remains inaccessible.

No observations have been added. Closing with `coordinates: approximate` so this source can be revisited when its individual observation locations are recovered.


**Issue 86: Boyd_2026_FuelTreatments**

**0 observations supported for review at 0 individually located coordinate pairs.** All 966 records are extracted and held for transect-location recovery; 194 also have conflicting early dates.

## Coordinates

The 20-row companion locates treatment sites, but does not locate the constituent points on the 20 m or 7 m transects, or fully crosswalk paired unmanaged stands and 25 subsite codes. The original paper's methods and regional map, plus related provider inventories, were checked; GPS was used to relocate transects, but the needed endpoint/bearing records are absent from the released files. Site coordinates are not substituted for transect points.

## Time coverage

There are **522 consistent observations from 29 August–8 September 2018**. Of 444 rows labeled 2012–2013, 250 have matching years, while 194 report 2007/2008 in `Date.sampled`; both fields are retained without silently repairing them.

## Duplication check

Contributor and site identities were checked against CUSP's fire/landscape collections, Pastick/NRCS, and the published FireALT supplier evidence. The Boyd/Melvin treatment experiment is not identified as a republished native source in the current inventory. No rows were removed; individual event-level comparison requires the missing transect geometry.

## Interpretation

The 2 m probe protocol and notes must be interpreted per record: **BAD8P-M2, transect 2, 5 m, 7 September 2018** explicitly reports an actual thaw depth of **200 cm**; its held proposal is presence with `thaw_depth=200`, not automatic censoring. In contrast, **NRA1C, transect 1, 19 m, 8 September 2018** has a numeric **150 cm** but a note saying depth exceeded **200 cm**; its held proposal is `pf_observed=0`, `obs_limit=200`, depths blank, with the conflicting numeric cell preserved. Fourteen explicit greater-depth notes are separated from exact values; dense-mineral and water endpoint cases remain ambiguous.

## Reuse terms

The [BNZ record](https://www.lter.uaf.edu/data/data-detail/id/862) specifies citation, acknowledgement and notification obligations, but an explicit CC measurement-data license was not found. Those terms are reported for the maintainer's separate reuse decision; all authorized factual extraction is complete. The source is `deferred` for scientific location gaps.

## Validation and files

All 966 records retain original IDs, offsets, notes and both date fields. There are 66 numeric values of 200 cm, not 66 uniform probe-limit records; the audit separates ordinary values, 14 reported lower bounds and three ambiguous endpoints. Source checks passed for note semantics, dates, row accounting, checksums and deterministic extraction; no `processed_*.csv` is emitted.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

The figure shows source location context, where available, and nonspatial held values. It does not display inferred individual observation positions or imply that the held rows have passed location eligibility.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/process_boyd_2026_fueltreatments.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/review/plot_observations.csv)

[Held factual extraction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Boyd_2026_FuelTreatments/deferred_observations.csv)

</details>

## Potential blockers for ingestion

All 966 points need transect anchors/bearings and a stand/subsite crosswalk; 194 early rows additionally need date resolution. The named measurement file, coordinate companion and original paper were retrieved; the remaining location gap is missing geometry, not demonstrated general data unavailability.

No observations have been added. Closing with `coordinates: approximate` so this source can be revisited when its individual observation locations are recovered.


**Issue 87: Welch_2025_CiPEHR**

**15,816 observations supported for review at 48 distinct coordinate pairs; 87 records are held.** The staged subset contains ordinary thaw means only. Of the supported rows, 6,218 are from 2019–2025 and 9,598 are earlier plot observations. Seventeen additional source mean bounds await a representation decision.

## Coordinates

Individual positions were recovered from the separate public **BNZ730 CiPEHR GPS Plot Locations** shapefile. All 48 block/fence/plot IDs and treatment codes match the weekly archive; survey points are 20 cm north/east of each 0.6 m plot's southwest corner. The documented GRS80 Alaska Zone 4 projection was converted to WGS84; local two-probe means share their plot position without using watershed or block centroids. The survey is from 2017, not a new position for each visit.

## Time coverage

Actual staged dates span **7 May 2009–23 October 2025**, over 353 dates; the recent component begins **26 April 2019**. Original treatment and grouping fields remain, with the end of warming in 2022 recorded as history. No correction to an original ground surface is made for subsidence.

## Duplication check

The current 84,711-row table and native Natali/ViPER transect identities were checked. Their nearest observations are about **1,387 m and 1,316 m** from these plots; Moore's nearest CiPEHR landscape-transect point is **30.8 m** away, with different physical support. No same-date baseline point lies within 10 m, and no republished copy was proven or removed. Earlier plot rows are distinguished from the recent component rather than declaring the whole archive automatically novel.

## Interpretation

Ordinary rows are source means of two thaw probes. For **B/fence 4/plot 7 on 1 June 2024**, the source reports **113.75 cm** and explicitly says the depth exceeded the recorded value and a longer probe was needed: the **two-probe mean** is bounded, but neither constituent outcome or limit is supplied. This row is held with `pf_observed`, `thaw_depth`, `pf_depth` and `obs_limit` blank; the reported 113.75 cm remains in `source_mean_lower_bound_cm`. Assigning a per-probe non-detection limit of 113.75 cm would go beyond that evidence. The maintainer can decide whether a documented plot-summary representation is appropriate, or request constituent probe outcomes and limits.

For **A/fence 1/plot 6 on 8 July 2025**, the source reports **173 cm** but identifies rock as the endpoint: it is held, not called a frozen-ground detection or an invented absence. All eight talik-note rows are held because the frozen layer reached is unclear. The held set also includes suspect values, both conflicting A/fence 1/plot 1 entries on 1 June 2020, one zero and an unexplained numeric note.

## Reuse terms

[BNZ480](https://www.lter.uaf.edu/data/data-detail/id/480) and the GPS companion preserve citation, acknowledgement, notification and Schuur-lab publication/collaboration conditions. No contact, agreement or acceptance occurred. Factual processing is complete; **clearance remains `needs_review`**, and the maintainer decides whether and how reuse requirements permit release.

## Validation and files

15,903 input rows = 15,816 staged + 87 held. Ordinary means span **0.5–330.75 cm**; 17 explicit mean bounds remain outside canonical output, alongside 70 other held records. Source checks passed for all 48 GPS joins, treatment identity, raw checksums, date/row accounting, uncertain endpoints, bound semantics and deterministic outputs.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Map, reproducible data and evidence files</summary>

Repeated visits are displayed as the temporal median at each physical position; the linked observation CSV keeps every visit. No numeric permafrost-depth observations are claimed. No bounded non-detections are staged or plotted. All 87 held records are omitted from the staged maps; the 17 source mean bounds and their notes remain in the held extraction.

![Source ingestion review](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/review/ingestion_review.png)

[Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/process_welch_2025_cipehr.py)

[Original-file URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/input_manifest.json)

[Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/citation.bib)

[Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/processing_audit.csv)

[Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/processing_stats.json)

[Location recovery and primary evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/LOCATION_RECOVERY.md)

[Map workflow](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/plot_ingestion_review.py)

[Exact unaggregated plotted data](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/review/plot_observations.csv)

[All staged fields](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/processed_welch_2025_cipehr.csv)

[Display medians/counts/date ranges](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/review/plot_position_medians.csv)

[Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/overlap_review.json)

[Empty staged bound table: no non-detections claimed](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/review/plot_lower_bounds.csv)

[Held factual extraction](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Welch_2025_CiPEHR/deferred_observations.csv)

</details>

## Potential blockers for ingestion

No unresolved coordinate blocker remains for the staged plots. The 17 mean bounds require a user decision on plot-summary representation or constituent probe outcomes and limits; they are already held rather than labeled per-probe non-detections. Seventy other ambiguous records are also held. Current-surface seasonal thaw through a subsiding experiment remains a staged limitation. Reuse and release approval remain the maintainer's decisions; no one has been contacted.
