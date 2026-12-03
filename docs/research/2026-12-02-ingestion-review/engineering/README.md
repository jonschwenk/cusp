# Engineering, thermal and spatial review

Audit date: 2 December 2026. Baseline: CUSP v1.4, 66 sources, commit `4c27125`.
New-source release clearance remains `needs_review`. No engineering report PDF
is redistributed here. This package records decisions and small derived audits;
it does not claim that every inventory row is eligible or novel.

| Issue | Decision | Evidence and remaining question |
|---|---|---|
| [52](https://github.com/jonschwenk/cusp/issues/52) | Hold | Only 23 of 31,357 drill intervals explicitly say permafrost. Dates and shallow support need resolution; interval edges cannot become exact permafrost depths. |
| [53](https://github.com/jonschwenk/cusp/issues/53) | Stage 27 observations | Explicit frozen-ground probe endpoints, exact field dates and native WGS84 coordinates. [Complete source review](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Haralson_2023/REVIEW.md). |
| [59](https://github.com/jonschwenk/cusp/issues/59) | No ingestion under current thermal rules | All eight boreholes audited. No channel even reaches 730 days of nonpositive readings under an optimistic screen that ignores gaps and instrument uncertainty. |
| [60](https://github.com/jonschwenk/cusp/issues/60) | Stage 275; partial spatial hold | User downloaded Table S1, resolving native grids 1/2 with labels and independent elevation checks. Native 5/6 crosswalk remains unresolved; hold 282 numeric rows. |
| [61](https://github.com/jonschwenk/cusp/issues/61) | Archive lead | No verified public row-level database or contributing report bundle recovered. Explicit user access review remains useful. |
| [69](https://github.com/jonschwenk/cusp/issues/69) | Hold for spatial decision | Sound thaw data, but four blocks at least 500 m apart have only a regional valley position. Original-author companions were checked. |
| [70](https://github.com/jonschwenk/cusp/issues/70) | Hold for reuse/representation review | Ten geolocated original logs; UTM8 has direct map/table support despite contradictory log headers. Frozen intervals are not exact permafrost depths. |
| [71](https://github.com/jonschwenk/cusp/issues/71) | Hold | Explicit third-party-use consent clause, original-log identity/depth conflicts and no verified point coordinate table. |
| [72](https://github.com/jonschwenk/cusp/issues/72) | Proceed with location extraction | No permafrost found down to a known boring depth is useful, including boulder-stopped holes. Original plans locate the holes; coordinates still need to be recovered and checked. No specific restriction on factual extraction was identified. |
| [73](https://github.com/jonschwenk/cusp/issues/73) | Hold for positions/reuse review | Numeric seasonal probe measurements exist. Town coordinates cannot substitute for forest plots; generic `other-open` is not a specific data license. |

## 52: explicit driller classifications

The original [DGGS database and metadata](https://doi.org/10.14509/32137) contain
26,124 shotholes, 31,357 interval rows and 211 shotlines. The reproducible screen
finds **23 descriptions at 23 distinct holes** containing `permafrost`, all on
lines 62-75/63-75. Seventeen intervals start at zero; six start at 20–65 ft
(6.096–19.812 m). Their full intervals end at 15–90 ft (4.572–27.432 m).
One description is flagged hard to read. No date field exists in either table.

The [original example card](https://dggs.alaska.gov/webpubs/data/rdf2025_018/63-75-13.JPG)
was visually checked: March 31, 0–15 ft labelled permafrost, then sandy shale.
No year is visible. The `-75` line suffix suggests 1975 but does not by itself
verify a per-hole field date. Metadata warns that some interval endpoints were
assigned from total hole depth. A winter frozen interval beginning at zero does
not establish an exact surface permafrost table.

Review decision: whether explicit source-labelled driller permafrost is accepted
as presence-only evidence, with what shallow-support screen. Recover original
campaign dates and compare event identities against North Slope compilations
before ingesting. Omitted frozen-ground wording and generic ice descriptions
are not absence/presence observations. DGGS allows reuse with attribution,
modification disclosure and no implied State approval.

`npra_explicit_permafrost.csv` contains only the 23 candidate interval rows joined
to original hole IDs, coordinates and photo URLs. It is an audit, not canonical
output. Reproduce it with `audit_npra.py` using the unchanged
[original ZIP](https://dggs.alaska.gov/webpubs/data/rdf2025_018v2_shothole_sample_catalog.zip),
SHA-256 `2be0baab4ed0bb48c5d2522ed1657b54fcf20d41255b562ae6b1cb8b3daffa34`.
Dependencies: pandas, pyogrio, pyproj. Counts and the selected subset are asserted.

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

## 60: actual measurements, unresolved grid identities

Reopened the original workbook and dictionary in [Zenodo v1.0](https://zenodo.org/records/11402162):
632 rows, 79 plots, 557 positive numeric depths (1–128 cm) and 75 literal `-`
values. Exact dates span 31 May–16 August 2021. Native grids 1, 2, 5, 6 contain
137, 138, 126 and 156 numeric rows respectively; the paper presents grids 1–4.
There are no coordinates in the workbook or dictionary. Do not join sorted
native IDs to paper IDs or assign all points to Longyearbyen's regional coordinate.

The [paper](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023JG007880)
describes 8×20 m grids and ground-referenced frost-tube depths. Its erratum gives
precise paper-grid 3/4 coordinates and corrected elevations, but the native
crosswalk is unresolved. Shared grid positions with CS/CF are acceptable once
identity is established; invented within-grid positions are unnecessary.

Both normal publisher routes for
`2023JG007880-sup-0001-Supporting Information SI-S01.docx` returned 403. Quoted
literal filename, DOI and native-grid searches were tried. The cited
[Niittynen companion](https://zenodo.org/records/3946817) was downloaded and
inspected; its abiotic/community tables have native plot IDs but no coordinates.
The author's code repository adds no location table. The user subsequently
downloaded that exact supplement successfully. Its verified original bytes are
now included in the source package. This resolves the access gap; it was an
agent-access limitation, not missing data.

The actual Table S1 supplies native-grid-1/2 positions, supported independently
by matching observed vertical ranges of 6.51 m and 4.58 m. Stage 275 positive
measurements at 39 plots, using explicitly shared grid coordinates and actual
2021 dates. Hold 282 positive measurements from native 5/6: native 6's 2.24 m
vertical range matches paper grid 3, but native 5's 6.28 m conflicts with paper
grid 4's 5.01 m. Do not infer a complete crosswalk by elimination. The source
package records the coordinates, corrected Table S1 elevations, hashes,
workbook semantics and all 632 row decisions.

[NIRD explicitly declares CC BY 4.0](https://archive.sigma2.no/dataset/96F85B01-E00D-4EA5-A250-58A498C36159),
and the Zenodo creator explicitly links these measurements to the NIRD data.
That is a plausible data-specific reuse basis, distinct from the GPL software
license. Document this linkage; do not silently assume the code license settles
measurement rights. The nominal NIRD NetCDF has empty/fill variables and no
thaw-depth variable, so the usable bytes are the companion workbook.

## 61: source not recovered

Rechecked the [primary description](https://ascelibrary.org/doi/10.1061/9780784412978.027),
exact title/DOI, authors and Golder/WSP public database/archive routes. No verified
data bundle, manifest, schema, row count or reuse terms were recovered. No
literal filename is known; quoted title searches were used. The described GIS
contains public and sometimes proprietary inputs. Do not count or import an
internal compilation from an abstract. A user-provided public agency/client
deposit could resolve this; current failed search routes do not prove general
unavailability. No author/company contact was made.

## 69: geography remains coarse after recovering companions

The original [Figshare archive](https://doi.org/10.6084/m9.figshare.21551970.v2)
has 430 measured subplot-date thaw means, 1–53 cm, under CC BY 4.0. The
[paper methods](https://doi.org/10.1111/1365-2745.14037) verify 2017–2019,
allowing the malformed 0017/0018/0019 years to be repaired with provenance.
Values average 2–4 probes, so require SS and retain treatments and repeated dates.
Four experimental blocks are at least 500 m apart; the only verified geographic
position is regional Qarlikturvik, 73°08′N, 80°00′W.

Quoted filename searches and both normal publisher supplement routes were tried.
The publisher returned 403, but the [author's thesis](https://depot-e.uqtr.ca/id/eprint/10998/1/eprint10998.pdf)
was recovered: Chapter II includes the same Appendices A–C and S1–S9, without
block coordinates. Chapter I's map was rendered and checked: it depicts a
different 17-block habitat study with only three wet-polygon blocks and no
native ROC labels. It cannot locate these four experimental blocks. Also checked
the [author's companion repository](https://github.com/lucasdeschamps/FRQNT1.Data)
tree, original field CSV and data dictionary; no location fields were recovered.

Review decision: accept explicitly valley-level support with CS/CF and an honest
unknown block-position uncertainty, or hold until a location table/map identifies
ROC3/ROC6/ROC7/ROC8. Minute rounding alone does not bound block uncertainty.
Do not call this bad thaw data or assign surveyed-looking subplot positions.

## 70–72: accessible engineering evidence, no confident canonical subset yet

**[Inuvik original report](https://registry.mvlwb.ca/Documents/G24X003/GNWT-INF%20-%20Dempster%20Culverts%20km%20266.1%20-%20Design%20Memo%20-%20Jul12_24.pdf):**
ten holes drilled 13–15 June 2017. The site plan/table on PDF page 70 explicitly
says NAD83/UTM8; full-precision coordinates match the rounded numbers on the
contradictory `3TM114°` log headers. UTM8 therefore has direct source support,
rather than a silent geographic guess. BH17-T1-01's frozen-till interval begins
graphically around 2.2 m; it is not an exact permafrost depth. The report says
Fluke sample temperatures are approximate relative readings, not equilibrated
in-situ measurements. Page 68 allows public release for information purposes
and disclaims reliance but does not state reusable dataset terms. Review a
factual-only extraction basis and presence/bound representation before auditing
all ten events and overlap. Do not copy the design memo's assumed 4 m depth.

**[Iqaluit original report](https://iqaluit.ca/sites/default/files/attachments/720060_-_lower_sewer_-_2024-rft-066_-_part_vi_-_reportspdf_0.pdf):**
eight nominal air-blast holes, September 2022. BH22-05's original photographed
log records frost at 2.4–3.6 m within a 2.1–3.7 m sample interval. Summary
non-detection depths differ from individual logs; a short/deep BH22-05 identity
conflict and BH22-08 melting caveat remain. Actual per-hole limits and map
georeferencing would be required. Crucially, Appendix A (PDF page 20) expressly
requires written consent from Stantec and the client for third-party use.
Hold for the maintainer's reuse decision; public tender access is not that consent.

**[Haines original report](https://dot.alaska.gov/sereg/projects/haines_hwy/assets/GEOTECH_REPORT042114.pdf):**
PDF page 15 explicitly reports no permafrost in any test boring. Narrative
counts are 43 borings in 2005 plus 63 in 2006 (106), plus 21 test pits; a
96-unique-hole text inventory is incomplete and is not an eligible count.
The statement concerns borings, not automatically all pits. Hole 150 is dated
22 April 2006 and ends at a 12 ft boulder refusal: a possible bounded
non-detection to 365.76 cm, not evidence below the boulder. Methods explicitly
say locations were unsurveyed and approximate on 44 plan/profile sheets, with
some measured offsets from originally planned positions. This does not make
the observations unusable. It means the coordinates still need to be recovered
from the plans and their uncertainty recorded. Plan sheet 40 (PDF page 106)
clearly marks Hole 150. Its no-permafrost finding to 365.76 cm can be represented
with that observation limit and blank thaw/permafrost depths. Nothing needs to
be inferred about the ground below the boulder.

Rechecking found no specific restriction on extracting the factual measurements.
The previous hold combined unfinished location/inventory work with a missing
explicit license and made the source sound less usable than the evidence warrants.
Proceed with recovering Hole 150's approximate position, checking it against the
original plan, and preparing the record; extend to other verified holes without
waiting for the full inventory. The road was later realigned, so do not use the
modern road position without reference to the historical plan. Credit the source
and keep final release approval separate. The original report PDF need not be
redistributed.

The engineering audit used original cached PDFs (29 November/2 December discovery
evidence), relevant full report pages and visual log checks. No current fresh
download is claimed for those PDFs. None is reposted in this package.

## 73: town location and generic license are insufficient

The [actual paper](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0194014)
explicitly gives 68°47′N, 161°20′E for Cherskii town, while study watersheds
Y3/Y4 cover about 20 km². The batch coordinator inspected the original versioned
tables/repository tree: 87 plot-date rows, 72 numeric paired thaw means at 15
plots, without verified plot coordinates. No independent repetition of that
table audit is claimed here. Four 48-value transects remain a separate branch
without demonstrated line geometry/dates. Town coordinates cannot be assigned
to all forest plots. PLOS's article CC BY and data-availability link do not
identify a specific external-file license; Zenodo's `other-open` is generic.
Review native plot/grid support and an adequate reuse basis before ingestion.
Loranty attribution in FireALT is a different campaign, not proof of duplication.
