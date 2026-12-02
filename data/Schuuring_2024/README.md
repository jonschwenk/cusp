# Schuuring 2024: Svalbard frost-tube subset

Issue [60](https://github.com/jonschwenk/cusp/issues/60). Clearance:
**needs_review**. Stage **275 seasonal thaw measurements at 39 plots in two
8×20 m grids**, retaining each actual field date and native plot ID.

## Source and recovery

Schuuring, S., Halvorsen, R., Bronken Eidesen, P., Niittynen, P., Kemppinen, J.,
and Lang, S. I. (2024), *High Arctic Vegetation Communities With a Thick Moss
Layer Slow Active Layer Thaw*, JGR Biogeosciences 129, e2023JG007880,
[paper and authoritative erratum](https://doi.org/10.1029/2023JG007880).

Actual usable measurements are `Raw Data.xlsx` in
[the author's Zenodo v1.0 archive](https://doi.org/10.5281/zenodo.11402162).
The original archive contains `Raw Data.xlsx` and `Explanation of variables.xlsx`
under the directory ending `52d773d/`; copied unchanged here as `raw_data.xlsx`
and `variable_dictionary.xlsx`. Original ZIP MD5 is
`e964e4de174afd629b11cb5eb952ab00`, matching Zenodo. Measurement-workbook bytes
were recovered in the 29 November discovery work and reinspected 2 December.

The user downloaded the paper's original
`2023jg007880-sup-0001-supporting information si-s01.docx` (564,079 bytes) into
Downloads on 2 December after the agent's normal publisher routes returned 403.
Copied unchanged as `supporting_information.docx`, SHA-256
`194abd25c39e46a08d0e325db41eab120bca47aef974e54634ae86f76bf8acf2`.
Original [Supporting Information S1 download](https://agupubs.onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1029%2F2023JG007880&file=2023JG007880-sup-0001-Supporting+Information+SI-S01.docx).
All three input SHA-256 values are pinned and verified by the processor.
This successful user download resolves that file-access gap.

The nominal [NIRD dataset](https://doi.org/10.11582/2024.00092) is a separate
provenance link: its 4,440-byte NetCDF matches provider MD5
`c393512bec3ea5855154f53e68cb0a8d`, but has empty/fill variables and no thaw-depth
variable. It cannot generate these observations.

## Why only native grids 1 and 2

The workbook has 632 rows at 79 plots: 557 positive numeric thaw values and
75 literal `-` missing measurements. Native grid IDs are **1, 2, 5, 6**, whereas
Table S1 uses **1, 2, 3, 4**.

| Native grid | Raw rows | Numeric thaw rows | Native vertical range (m) | Paper support and decision |
|---|---:|---:|---:|---|
| 1 | 160 | 137 | 6.51 | Same ID and exact Table S1 range match: retain |
| 2 | 152 | 138 | 4.58 | Same ID and exact Table S1 range match: retain |
| 5 | 160 | 126 | 6.28 | Does not match paper grid 4's 5.01 m: hold |
| 6 | 160 | 156 | 2.24 | Matches paper grid 3's range, but explicit native crosswalk still unverified: hold |

Thus **275 retained + 282 numeric spatial holds + 75 missing = 632**. Of the
75 missing values, 37 are in grids 1/2; 13 also have a missing date, and remain
only in the audit. No measurement or date is invented. The 282 held numeric
measurements are potentially usable after native grid identity is resolved.
Do not map grids 5/6 to paper 3/4 by sorting or by elimination.

The retained grids have an independent consistency check beyond the identical
labels: their observed minimum-to-maximum relative elevations exactly match
Table S1's 6.51 m and 4.58 m. Coordinates are parsed from the actual DOCX table:

- Grid 1: N78°12.784 E15°42.180 → 78.2130666667 N, 15.703 E.
- Grid 2: N78°12.677 E15°41.482 → 78.2112833333 N, 15.6913666667 E.

Those are shared **grid representative coordinates**, not surveyed plot or
tube locations. The grid coordinate's reference corner/center, datum and survey
accuracy are unspecified. Preserve source strings and CS/CI/CF; treat geographic
coordinates as WGS84 explicitly. The grid size is support information, not a
measured coordinate-error bound. No within-grid bearing or position is invented.

The downloaded Table S1 incorporates the authoritative elevation correction:
paper grid 3 is N78°11.186 E15°45.600, 68.5 m asl; paper grid 4 is
N78°11.159 E15°44.810, 95.8 m asl. These do not resolve the native 5/6 crosswalk
by themselves. Elevations are not canonical depth fields.

## Measurement meaning

Use `tt` (thaw tube), with numeric seasonal `thaw_depth`, `pf_observed=1`, PA,
and blank `pf_depth`/`obs_limit`. Preserve the actual calendar date rather than
week-since-snowmelt. The retained period is 31 May–16 August 2021. Depths range
1–111.5 cm. They are individual tube visits, with no new averaging or annual
maximum assigned.

The dictionary explicitly defines measured thaw depth in cm. The methods say
the measured distance from exposed tube top to thaw front was corrected to
ground surface by subtracting exposed tube length. No second reference-surface
adjustment is needed. The study installed tubes to 100–140 cm, but supplies no
per-tube limit; do not invent a universal 100 cm cap or absence threshold.
The paper acknowledges linear deviation in frost-tube measurements. Retain the
original measurements without an undocumented bias correction. These frozen-front
observations are seasonal proxies, not independent two-year thermal tests.

## Overlap and reuse

The batch overlap script compared all 66 baseline processed sources, preserving
independent dates and original IDs. CALM is the only source within 5 km (nearest
baseline position about 3.315 km); there are no same-date pairs or matching
native plot IDs. MyThaw is much farther away. No copy evidence was identified;
no proximity-based deletion was applied. See `overlap_review.csv` and the empty
`overlap_date_candidates.csv`.

NIRD explicitly declares **CC BY 4.0**. The original author explicitly states
in the Zenodo description that these data are also published at that NIRD DOI;
the paper's data-availability statement links both. This is the documented
measurement-data reuse basis, preserving access through the companion workbook
despite NIRD's unusable NetCDF. It is distinct from the GPL license of bundled
software; no upstream analysis code is copied or relicensed here. Cite the paper,
accessed Zenodo archive, NIRD dataset and original authors. Scientific/release
clearance remains pending.

## Reproduce and review

From the repository root:

```sh
python data/Schuuring_2024/process_schuuring_2024.py
python scripts/audit_source_overlap.py data/Schuuring_2024
python data/Schuuring_2024/plot_ingestion_review.py
```

The processor asserts input hashes, full raw accounting, native plot/grid counts,
vertical-range checks, dates, unique plot/date measurements and positive depths.
`processing_audit.csv` retains all 632 decisions; all 275 unaggregated measurements
remain in the processed CSV. The map shows two shared coordinate pairs, colored
by record count and median seasonal depth solely for display. All 275 rows are
represented; 282 spatial holds and 75 missing measurements are omitted because
they are not retained observations. No exact permafrost-depth panel is possible.

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv), [statistics](validation_statistics.json),
[plot code](plot_ingestion_review.py), [shared plotting workflow](../../scripts/plot_source_review.py).
Source-specific tests/invariants and the shared batch build/QC remain subject
to final coordinator validation after source-registry integration.
