<!-- Issue #74 -->

**245 observations supported for review**, using **35 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

245 local plot observations use 35 coordinate pairs. Chamber positions come from four surveyed corners of each actual small chamber; ambient positions use surveyed plot points, including the separate 2019 elevations table. Individual probe positions are unavailable: 1,862 annual probes are represented by 215 date/chamber/position means, and 30 nitrogen triplicate means share their actual 2018 plot support. 180 positive 2021 ambient probes (20 plot/date groups) are held because the package has only 20 chamber corners and provides no ambient anchors or offsets.

## Time coverage

2017-06-18 to 2021-09-19 in four summers (2017, 2018, 2019, 2021), with actual day precision. 2021 raw thaw measurements start June 19, earlier than the package start June 21; GPS survey dates are kept separate. The nitrogen table reports July 25, 2018.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 6,541 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

The source measures seasonal thaw by a graduated probe until resistance. Warmed chamber interiors, the approximately 0.5 m exterior margin, ambient controls, and nitrogen harvest/replicate context are preserved. For example, 2018 plot 11 AMB replicate A reports 39, 39, 42 cm in the three identically named raw columns: the dictionary identifies those as replicates 1–3, so its reported 40 cm mean is staged at the surveyed ambient plot (71.27550422, -156.6402687), with permafrost observed, thaw depth 40 cm, and permafrost depth/observation limit blank. This is one local mean, not three surveyed points.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1523635) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 2.55556–50.8889 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 245 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/process_rogers_2024_warming.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/citation.bib)

Primary data: [Vegetation Warming Experiment: Thaw Depth and dGPS locations, Barrow, Alaska, 2017](https://data.ess-dive.lbl.gov/view/doi:10.5440/1523635).

[Coordinate recovery evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Rogers_2024_Warming/coordinate_recovery.md)

</details>

## Potential blockers for ingestion

No blocker identified for the 245 staged local summaries, subject to maintainer review of manipulated-ground inclusion. The 180 held 2021 ambient probes need their actual ambient plot coordinates or documented offsets; earlier annual deployments cannot substitute. No known source file is inaccessible.


<!-- Issue #75 -->

**1,232 observations supported for review**, using **137 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

1232 observations use 137 reconstructed station positions along the actual straight Tram track. Guide page 3 shows the ruler increasing 0 m west to 68 m east, and the primary methods paper confirms 137 stations at 0.5 m intervals. Each position is interpolated between the published west/east WGS 84 anchors; these are approximate station locations, not 137 surveyed GPS points. The anchors span about 61 m rather than nominal 68 m, so metre-scale error remains and both reconstruction and source-coordinate uncertainty flags are set.

## Time coverage

Nine positive-thaw sampling dates from 2014-07-20 to 2015-07-16. The guide describes ten events; 138 rows without a positive thaw value remain missing and do not become permafrost absence.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 6,785 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

The probe measures thaw from moss/soil surface; water depth is a separate field and is not added. Position 1 on 2014-07-20 reports 25 cm, staged as permafrost observed with thaw depth 25 cm at the western anchor (71.2801917, -156.6090722), permafrost depth and observation limit blank. Station order follows the west-to-east ruler and numbering; the reconstructed geometry is flagged, and seasonal depth is not annual maximum active-layer thickness.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1482177) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 8–42 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 1,232 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/process_curtis_2025_tram.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/citation.bib)

Primary data: [NGEE Arctic Tram: Periodic Soil Moisture, Temperature, and Thaw Depth Measurements across Polygonal Tundra, Utqiagvik (Barrow), Alaska, 2014-2015](https://data.ess-dive.lbl.gov/view/doi:10.5440/1482177).

[Track reconstruction evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Curtis_2025_Tram/coordinate_reconstruction.md) · [Primary Tram methods paper](https://doi.org/10.3390/land10070722)

</details>

## Potential blockers for ingestion

No scientific blocker identified for the staged approximate station positions. The approximately 7 m disagreement between nominal track length and published endpoints limits spatial precision; a surveyed station table would improve it. Publication of these approximate coordinates needs maintainer review.


<!-- Issue #76 -->

**351 observations supported for review**, using **37 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

351 observations use 37 source dGPS coordinate pairs, converted from NAD 83/UTM 4 N (EPSG 26904) to WGS 84. Source V2 records were measured near the sampler position before installation; those retain the source notes and coordinate/value uncertainty flags. These are source-supported approximate measurement locations, not a watershed or study-site centroid.

## Time coverage

Eleven actual visit dates from 2015-07-10 to 2016-09-02. Repeated sampler visits remain separate; the two missing frost-depth entries do not imply absence.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 6,760 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

Frost-table depth is measured in centimetres from the bottom of the moss layer, so the nonstandard-reference flag is set without inventing a moss-thickness correction. For example, HR_R on 2015-07-10 reports 21.5 cm, V0: staged as permafrost observed, thaw depth 21.5 cm, permafrost depth/observation limit blank. Seasonal frost-table values remain seasonal; bromide chemistry and water-level rows do not add observations.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1342954) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 6.5–69 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 351 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/process_wales_2020_bromide.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Wales_2020_Bromide/citation.bib)

Primary data: [Subsurface Flow Across Polygonal Tundra Measured by Bromide Tracer, Utqiagvik (Barrow), Alaska, 2015-2016](https://data.ess-dive.lbl.gov/view/doi:10.5440/1342954).

</details>

## Potential blockers for ingestion

No blocker identified for the 351 staged readings. Users must retain the bottom-of-moss depth reference and the source V2 approximations.


<!-- Issue #77 -->

**65 observations supported for review**, using **41 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

65 observations use 41 source sampling-point coordinate pairs. The guide states handheld GPS accuracy approximately 3 m; the source misspells longitude as Longtitude. One further positive record, BEO17_DTLB_N_12_0, has longitude, latitude, easting and northing all set to -9999 and is held; a similar identifier is insufficient evidence to assign another sample position.

## Time coverage

24 positive observations on 2016-09-05 and 41 located positive observations on 2017-07-11 through July 13. The held record is dated 2017-07-12; five missing frost depths are not absence.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 8,405 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone. Six same-year nearby Moore et al. 2025 pairs concern BEO17_BN6, but those June 19/21 and September 15 visits have different dates and depths from July 13, 2017 (25.8 cm); they are retained as distinct measurements.

## Interpretation

Frost_Depth is surface-to-frost depth in centimetres; Rhizon_Depth is the water-sampling insertion depth and chemistry detection flags do not bound frost depth. BN_1 on 2016-09-05 reports frost 32 cm and rhizon 10 cm: stage thaw depth 32 cm, permafrost observed, permafrost depth/observation limit blank. BEO17_DTLB_N_12_0 reports 6.3 cm but lacks every coordinate field; that depth is preserved in the audit and held, not assigned to the coordinate of DTLB_N_12.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1544779) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 6.3–55.5 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 65 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/process_arendt_2022_oxyanion.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Arendt_2022_Oxyanion/citation.bib)

Primary data: [Thaw Depth, Oxyanion Concentrations, and Soil Moisture from Elevated Microtopographic Polygonal Features, Utqiagvik (Barrow), Alaska, 2016 and 2017](https://data.ess-dive.lbl.gov/view/doi:10.5440/1544779).

</details>

## Potential blockers for ingestion

No blocker identified for the 65 staged readings. The one held 6.3 cm reading needs its actual sampling-point coordinate or an explicit primary-source link to a located point; all original package measurement files and guide were inspected.


<!-- Issue #78 -->

**9 observations supported for review**, using **9 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

Nine observations use nine original plot positions, converted from published UTM zone 4 to WGS 84. The guide omits the horizontal datum; WGS 84/UTM 4 N (EPSG 32604) is assumed and source-coordinate uncertainty is flagged. Using NAD 83 instead changes these coordinates negligibly compared with ordinary field GPS precision.

## Time coverage

Only 2014-08-31 and 2014-09-05 have positive thaw values, despite the broader 2012–2014 package title. 22 other flux-table rows have no usable thaw value and are excluded as missing.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 6,785 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

Thaw depth is an ancillary seasonal depth, separate from pore-gas sampling depth and greenhouse-gas flux. The guide defines its reference as moss surface or water surface if inundated, but the file supplies no row-level inundation state or water depth: reported depths are retained with a nonstandard-reference flag, without asserting water cover or subtracting an invented depth. The thaw instrument is unspecified, so method is unknown and flagged. A3C on 2014-08-31 reports 29 cm: stage permafrost observed, thaw depth 29 cm, with permafrost depth and observation limit blank. All nine positive entries are distinct plot/date records, not repeat opaque/transparent chamber copies.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.5440/1364062) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 23–44 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 9 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/process_vaughn_2018_radiocarbon.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Vaughn_2018_Radiocarbon/citation.bib)

Primary data: [Radiocarbon in Ecosystem Respiration and Soil Pore-Space CO2 with Surface Gas Flux, Air Temperature, and Soil Temperature and Moisture, Utqiagvik (Barrow), Alaska, 2012-2014](https://data.ess-dive.lbl.gov/view/doi:10.5440/1364062).

</details>

## Potential blockers for ingestion

No blocker identified for representing the nine reported seasonal depths with the explicit reference-surface limitation. Unknown row-level water reference and omitted thaw instrument prevent treating them as uniformly soil-surface probe measurements; the omitted UTM datum is a metre-scale coordinate limitation.


<!-- Issue #79 -->

**3 observations supported for review**, using **3 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

Three observations use three located rainfall simulation plots of approximately 2×3 m. Each is a mean of five probes within that actual small plot, rather than five independently surveyed points. 14 July probes labelled Unburned Site 1 or Burn Site share only nearby-site support; the guide says they were at nearby locations and supplies no individual point or bounded small-plot geometry, so they are held.

## Time coverage

The three staged plot means are dated 2022-09-30, October 1 and October 3. The 14 held probes retain their actual July 2 date; they are not changed to fit the package autumn coverage.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 234 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

The source labels the values active-layer depths, but only seasonal thaw depth is established. Simulation 1 reports 88, 95, 100, 89, 90 cm on September 30: its staged local mean is 92.4 cm, permafrost observed, with permafrost depth and observation limit blank. Rainfall manipulation/gully notes remain attached; timing relative to rainfall is not established. Ub_1 reports 13 cm on July 2 but remains held because its individual location/footprint is unresolved.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.15485/2341582) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 56–92.4 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 3 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/process_thomas_2024_rainfall.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Thomas_2024_Rainfall/citation.bib)

Primary data: [Geochemistry, volumetric water content, and active layer depths from rainfall simulations at the Kougarok Fire Site, Seward Peninsula, Alaska, 2022](https://data.ess-dive.lbl.gov/view/doi:10.15485/2341582).

[Primary NGEE plot dimensions](https://ngee-arctic.ornl.gov/accomplishments/the-ngee-arctic-rainfall-simulator-development-deployment-first-year-experiments)

</details>

## Potential blockers for ingestion

No blocker identified for the three staged local plot means, subject to review of manipulated-ground inclusion. The 14 heldJuly probes require actual point coordinates or evidence that they belong to a located bounded small plot; a broad nearby-site coordinate cannot locate them.


<!-- Issue #80 -->

**44 observations supported for review**, using **42 coordinate pairs**. Proceed with documented limitations; release clearance remains `needs_review`.

## Coordinates

44 observations use 42 source sampling-point coordinate pairs beside respiration collars. Two positive records are held: resp29 has latitude 64.36107 despite the primary reference-site anchor 65.36107, and resp31 has longitude -164.6483, over 1 km from the stated 50 m reference transect near -164.6784. No digit or degree was silently corrected; a general site anchor cannot confirm the actual collar location.

## Time coverage

Actual positive dates are 2023-08-15, August 16, August 20, and 2024-08-19. Nine -9999 thaw values are missing, including the 2024 pre-rainfall campaign, and do not become absence.

## Duplication check

Compared all 84,711 current canonical observations and nearby native all-fields provenance: 354 baseline observations lie within 5 km, with no same-day pair within 10 m and no original DOI/lead-author provenance hit. No cross-source rows were removed; dates, values and experiment identity matter, not proximity alone.

## Interpretation

Methods describe metal-rod thaw measurement beside each respiration sampling point; retain this source interpretation without asserting rock refusal or annual maximum thaw. resp30 on 2023-08-15 reports 48.825 cm at 65.36107, -164.6784 and is staged as permafrost observed, thaw depth 48.825 cm, with permafrost depth/observation limit blank. resp29 reports 50.625 cm but its suspect latitude is held; resp31 reports 53.675 cm but its inconsistent longitude is held. Plant group, hillslope, burn status and reported fire year remain as provenance, including their inconsistencies.

## Reuse terms

The dataset-specific [ESS-DIVE package](https://data.ess-dive.lbl.gov/view/doi:10.15485/3377026) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original dataset authors and DOI; the guides also request following NGEE data/fair-use policies. Reuse is reported for the maintainer's decision and did not prevent processing.

## Validation and files

Original-file SHA256 checks, row accounting, coordinates, dates, positive depth semantics and deterministic reruns are checked. Staged thaw depths span 39–104.5 cm; every staged value is a seasonal detection, with no invented absence or annual maximum.

Working build, canonical/aggregate validation, strict metadata, documentation and the 267-test suite passed. Published exports remain unchanged.

<details>
<summary>Maps, exact plotted data, processing and source evidence</summary>

![Locations and seasonal thaw depth](https://raw.githubusercontent.com/jonschwenk/cusp/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/review/ingestion_review.png)

The left map shows counts at each coordinate; the right map shows the arithmetic mean of staged seasonal thaw values at that coordinate, across retained dates/position classes. Repeated visits overlap; this display mean is not a new observation. All 44 staged observations are represented; held/missing records are omitted.

[Exact observations](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/review/review_observations.csv) · [Map plot data, centimetres](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/review/plot_data.csv) · [Map code](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/plot_ingestion_review.py) · [Processor](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/process_santos_2026_respiration.py) · [Row audit](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/processing_audit.csv) · [Statistics](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/validation_statistics.json) · [Input URLs and checksums](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/input_manifest.json) · [Overlap evidence](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/overlap_review.json) · [Citation](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Santos_2026_Respiration/citation.bib)

Primary data: [Post-fire soil respiration in late growing season (2023 and 2024), Kougarok Fire Complex, Seward Peninsula, Alaska](https://data.ess-dive.lbl.gov/view/doi:10.15485/3377026).

</details>

## Potential blockers for ingestion

No blocker identified for the 44 staged readings. The two held records need corrected point coordinates or explicit primary confirmation; the package metadata corroborates a probable error but does not authorize a point-level correction.
