# Deep dataset discovery for CUSP — 29 November 2026

**Ten candidate issues opened: [#52–61](https://github.com/jonschwenk/cusp/issues?q=is%3Aissue+is%3Aopen+created%3A2026-11-29). Nine sources have original files retrieved; one is an archival lead without a verified public download.** Retrieved files are evidence of access, not ingestion approval or a promise that every row qualifies.

The best first detailed reviews are NPR–A, ASTAR field logs, Palmtag pedons, Pond Inlet, and the recovered Svalbard workbook. Council and Yamal also have small, readily inspectable measurement tables. Mongolia has a collection-date gap. The mud-sump source requires thermal interpretation and might yield no eligible CUSP rows.

## Baseline and instructions

Read the project agent instructions, cusp-dataset-search/deep-search skills, catalog retrieval reference, and updated release-worktree runbook, including filename-based access recovery. Used the **release-v1.4** worktree rather than the older feature checkout as the ingestion baseline; its snapshot was **40ceb072d8eef4643472aad35d67d460cd2b89d0**, with 66 source processors. Checked bibliography, duplication notes, relevant source processors, all **44 existing issues** returned by repository search, and the five newly ingested sources (myThaw, Sannel, Two-Boat Lake, Disko, Errington).

These ten were not existing named candidate issues in that checked baseline. This is not a complete event-level novelty audit: a compilation can include original records already represented in CUSP. Each issue identifies likely overlaps and the necessary matching criteria.

The active release files, observations, release clearance, and Zenodo publication were not changed. Research files were saved in the existing research-documentation checkout; no branch switch, commit, push, ingestion, author contact, or release action was performed.

## The ten sources

| Issue | Source | Verified access/status |
|---|---|---|
| [N01](https://github.com/jonschwenk/cusp/issues/52) | NPR–A seismic shothole drill-note intervals and geolocated drill cards (1974–1981; 2026 v2) | Public files retrieved |
| [N02](https://github.com/jonschwenk/cusp/issues/53) | ASTAR 2022 field logs distinguish frozen-ground refusal from rock and bedrock | Public files retrieved |
| [N03](https://github.com/jonschwenk/cusp/issues/54) | Palmtag 2022 circumpolar soil-carbon pedons with permafrost-table and thaw-depth fields | Public files retrieved |
| [N04](https://github.com/jonschwenk/cusp/issues/55) | Central Mongolia soil profiles with explicit permafrost presence and excavation depths | Public files retrieved; field-date gap |
| [N05](https://github.com/jonschwenk/cusp/issues/56) | Pond Inlet 2025 tower-footprint ecological survey with measured thaw depths | Public files retrieved |
| [N06](https://github.com/jonschwenk/cusp/issues/57) | Council Alaska June 2025 tower-footprint survey with 40 thaw-probe measurements | Public files retrieved |
| [N07](https://github.com/jonschwenk/cusp/issues/58) | Russian Yamal 2007–2008 geobotanical relevés with dated thaw-depth measurements | Public files retrieved |
| [N08](https://github.com/jonschwenk/cusp/issues/59) | ThinIce drilling-mud-sump borehole temperatures and locations (Mackenzie Delta, 2021–2025) | Public files retrieved; thermal suitability conditional |
| [N09](https://github.com/jonschwenk/cusp/issues/60) | Svalbard 2021 frost-tube thaw measurements recovered from companion archive | Public measurements recovered; primary NetCDF mismatch |
| [N10](https://github.com/jonschwenk/cusp/issues/61) | Golder's Alaska North Slope geotechnical GIS and historical borehole reports | Database described; public download not located |

### N01 — NPR–A shotholes: the largest incidental archive in this shortlist

The November 2026 v2 database was downloaded and opened with the OpenFileGDB driver. Actual layers contain **26,124 shotholes, 31,357 transcribed interval rows, and 211 shotlines**. Coordinates, hole IDs, feet-based depths, descriptions, caveats and photo links are present. One original card/sample image was visually checked and corroborates an explicit permafrost label.

Winter freezing, ice over water, assumed interval endpoints, ambiguous handwriting and original field dates need screening. A permafrost-labelled interval supplies bounded presence evidence; its top is not automatically an exact permafrost-table depth. Inventory totals are not an observation yield. [Source](https://dggs.alaska.gov/pubs/id/32137).

### N02 — ASTAR: field logs found by following the laboratory release upstream

The first package contained laboratory descriptions of air-dried samples. Its citation led to the **original field release**, whose actual workbook records frozen-ground refusal separately from rock and bedrock. It has **151 interval rows, 92 unique station IDs, and 27 station-level frozen-ground labels** in an initial screen. The narrative's 93-station count conflicts with the inspected table. Field dates and laboratory description dates are different.

These are incidental construction-material/resource observations. Repeated station attributes must not become duplicate observations for every sediment interval; blank refusal fields stay unknown. [Field release](https://dggs.alaska.gov/pubs/id/31010), [laboratory companion](https://dggs.alaska.gov/pubs/id/31011).

### N03 — Palmtag: permafrost information within a carbon inventory

The downloaded archive contains **651 pedons**, with dates, native/standardized coordinates, thaw/permafrost depths, field descriptions and stopping reasons. Initial independent completeness checks found 629 nonblank dates, 441 standardized coordinate pairs, and 345 records with at least one nonblank permafrost-depth column. These counts are not their joint intersection or usable-observation totals.

Two columns share a permafrost-depth name; units, sentinel values and native CRS need careful reading. Original collection identities must be compared with NCSS, Herschel/Obu, Lena/ALLena and other contributing sources. License is **ODC-By**, not the paper's inferred license. [Source and download](https://bolin.su.se/data/palmtag-2022-pedon-1).

### N04 — Mongolia: a useful presence/absence table with an unresolved date

The original table has **54 profiles: 22 labelled permafrost present and 32 absent**, with coordinates and profile depths. The source relates positive permafrost-table depth to excavation depth and describes excavation terminating at bedrock or permafrost. Negative observations remain bounded by the actual investigation, not absence throughout the subsurface.

The table lacks collection dates. Publication year and a satellite-basemap date must not be substituted. Recover a defensible campaign year/range from supporting records before ingestion. Article/table CC BY 4.0. [Paper and original table](https://soil.copernicus.org/articles/7/563/2021/).

### N05 and N06 — Two independent 2025 carbon-tower footprint surveys

Arctic Data Center EML metadata and original tables were retrieved directly using DataONE object access.

- **Pond Inlet:** 40 attempted probe positions, **36 numeric thaw depths and four NA rock/gravel/hard-ground refusals**, 30 July–4 August 2025.
- **Council:** **40 measurement rows**, 24–30 June 2025, with cardinal transects, offsets, landscape notes and thaw depth.

These surveys are separate field campaigns at different locations, not two archive versions of one dataset. Tower coordinates and documented transect offsets offer spatial reconstruction, with uncertainty. Campaign date ranges and early-season timing must be retained. Neither source should be renamed annual maximum ALT. Both EML records declare **CC0**. Compare Council's 2025 records with earlier NGEE/Seward campaigns by dates and provenance. [Pond Inlet](https://arcticdata.io/catalog/view/doi:10.18739/A2VM4304T), [Council](https://arcticdata.io/catalog/view/doi:10.18739/A2MW28H0H).

### N07 — Russia: Yamal vegetation relevés with actual dates and thaw depths

The original PANGAEA table has **49 dated, geolocated relevé rows** from August 2007/2008, rather than a regional modeled product. Blank depths, five zero entries, duplicate-looking labels and paired NSC/inter-frost-scar measurements need interpretation from the expedition report. Do not turn zeros into surface permafrost or duplicate the two depth columns automatically.

CUSP's Walker_2022 is a different Prudhoe Bay campaign. Russian CALM and soil compilations still need event-level comparisons. CC BY 3.0. [Original table](https://doi.pangaea.de/10.1594/PANGAEA.842691).

### N08 — Mud-sump temperatures: accessible, with conditional scientific suitability

The archive supplies eight boreholes at three industrial waste sumps, with depth-specific temperature channels and a location table. The retrieved Kamik package has three borehole CSVs; CS-1 extends from 2021 to 2025. Its repeated 10-cm column names must be retained rather than silently overwritten.

This is **not yet a ready permafrost observation table**. Seasonal freezing, annual means and incomplete cold years are insufficient evidence. A sample check of the 170-cm channel found positive temperatures in multiple years. Coverage, accuracy and persistence must be evaluated before a presence inference; eligible yield could be zero. CC BY 4.0. [Archive](https://zenodo.org/records/18154425).

### N09 — Svalbard: recovered data after a misleading archive download

The advertised NIRD NetCDF is exactly **4,440 bytes**, with the published MD5 **c393512bec3ea5855154f53e68cb0a8d**. It has one plot, all fill values, and no thaw-depth variable. This was verified against the actual file, not inferred from an access error.

Following the paper's separate software citation recovered **Raw Data.xlsx** and its variable dictionary from Zenodo. The workbook has **632 rows across 79 plot IDs; 557 rows have numeric thaw depth**, with dates spanning **31 May–16 August 2021**. Those are raw counts, not final eligible additions. Grid coordinates/layout, frost-tube limits and missing values need auditing; the paper's corrected grid elevations matter. Explicitly review workbook reuse terms because NIRD declares CC BY 4.0 while the companion contains a GPL software license. [Primary record](https://archive.sigma2.no/dataset/96F85B01-E00D-4EA5-A250-58A498C36159), **[recovered measurement archive](https://zenodo.org/records/11402162)**.

### N10 — Golder's North Slope geotechnical GIS: archive lead

A primary publisher description documents a GIS compilation of historical boreholes and associated reports. Exact-title, DOI, author and database/download searches did not verify a public database bundle. Its existence is documented; its current access, size, permafrost fields and reuse rights are unknown.

The issue records a bounded follow-up: search public agency/client or successor deposits and original contributing reports. No company contact was made, and contact is not a prerequisite for pursuing the nine accessible sources. [Publication](https://ascelibrary.org/doi/10.1061/9780784412978.027).

## Search coverage and explicit exclusions

[The query log](web-query-log.json) retains **46 query strings** across broad, targeted, filename-recovery and catalog-follow-up rounds. Later log entries were reconstructed from the recorded tool calls. Native search was combined with direct catalog/file retrieval:

- DataCite: Husky Drop Zone query **4 records**, mud-sump query **11**, both exhausted; shothole query **27**, exhausted over two pages; ecology query **208**, first **50** retrieved over two pages, explicitly capped.
- Open Canada: direct shothole query returned **one** catalog record, which was an aggregate-resource assessment rather than the original observation table.
- Arctic Data Center/DataONE: retrieved EML for Pond Inlet, Council and Resolute and followed original object identifiers. Resolute was excluded from the main ten because its documentation explicitly warns that many nominal probe depths terminate in rock/gravel and do not establish a frozen boundary.
- DGGS: followed catalog products, metadata, nested geodatabase, laboratory-to-field citations, data dictionary and an original card image.
- Bolin: retrieved the original pedon archive and inspected the actual CSV headers/rows.
- NIRD: followed landing page, table of contents, checksum and normal signed redirect; recovered data through the separate Zenodo citation after inspecting the empty NetCDF.
- Dryad: metadata and file lists retrieved for Siberian post-fire and abandoned-airstrip studies. Normal file downloads returned 403, documented API downloads returned 401, and literal filename/landing-page searches did not recover files. These are **agent access failures**, not claims that the public datasets are unavailable. They were not used to fill the main ten.
- PermafrostNet ERDDAP returned 502 for search, metadata and known data endpoints. Previous local samples were not passed off as fresh retrievals.
- APGC's API returned 403; mapped/upscaled carbon or ALT products, CALM/myThaw/ALLena copies, and modeled reconstructions were excluded as new measurement sources.
- Historical Alaska Highway records likely overlap the already-ingested Yukon database, so were not counted as a new source.
- Husky Drop Zone descriptions name original borehole PDFs, but both versioned Zenodo endpoints and a direct file returned **410 Gone**. The original/alternate DOI and quoted HDZ filename were checked. Parked as an additional unresolved access lead, not an accessible source.

Archive/licensing availability and scientific compatibility are different questions. No blank frozen-ground entry, ice mention, refusal, positive winter temperature, model cell or missing file was converted into a CUSP observation. Counts and discrepancies above remain screening evidence.

## Durable evidence and handoff

- [Candidate/issue register](candidates.json).
- [Exact issue bodies](issues/).
- [Web queries](web-query-log.json).
- [Catalog and download request log](catalog-requests.json).
- [Local evidence inventory](evidence-manifest.json).
- Original bounded downloads, preserved JSON/XML metadata, checksums, NetCDF inspection and reproducible probe/inspection scripts: [workspace evidence](../../../../catalog-search-benchmark/2026-11-29/).

The issue creation responses verified all ten issues open and labelled `type: dataset-candidate`. No eligibility or release-clearance decision was made.
