# Review of the twenty December data issues

Baseline: published CUSP v1.4, commit `4c27125`, 87,110 observations from 66
sources. Work branch: `review/dataset-sources-2026-12-02`. New sources remain
`needs_review`; this is preparation for maintainer review, not release approval.
No new version, publication, issue closure or PR is part of this batch.

## Staged sources

| Issue | Source | Retained observations | Interpretation and exclusions |
|---|---|---:|---|
| [53](https://github.com/jonschwenk/cusp/issues/53) | Haralson_2023 / ASTAR | 27 | One frozen-ground probe endpoint per station; 17 are published three-probe means. Exact field dates; no permafrost-depth inference from sediment intervals. Exclude 65 other stations. |
| [56](https://github.com/jonschwenk/cusp/issues/56) | Pond_Inlet_2025 | 36 | Seasonal probe depths; exclude four obstruction NAs. Documented cardinal offsets, approximate campaign-midpoint date. |
| [57](https://github.com/jonschwenk/cusp/issues/57) | Council_2025 | 40 | June seasonal probes. Title/abstract/file establish 2025 despite EML coverage field saying 2024; preserve conflict. Documented cardinal offsets and campaign-midpoint date. |
| [58](https://github.com/jonschwenk/cusp/issues/58) | Yamal_2007_2008 | 37 | Positive source thaw-depth summaries; preserve separate NSC and Inter microsite means at four paired relevés. Exclude five contradictory zeros and eleven rows lacking depths. |
| [60](https://github.com/jonschwenk/cusp/issues/60) | Schuuring_2024 | 275 | User-supplied original supplement resolves native grids 1/2 using matching labels and independent elevation spans. Retain actual 2021 dates at 39 plots with shared grid coordinates. Hold 282 numeric grid-5/6 records; exclude 75 missing values. |
| [64](https://github.com/jonschwenk/cusp/issues/64) | Leffler_2025_Old_Chevak | 54 | Mean of two probes per dated plot, preserving both readings and summary flag; 108 original values. |
| [65](https://github.com/jonschwenk/cusp/issues/65) | Ely_2024 | 58 | 56 depths plus two non-detections bounded at 120 cm. 78 leaf rows represent 67 independent ground groups: hold four groups without coordinates and exclude five rocky-stream groups. Eleven copied leaf rows are not independent measurements. |
| [66](https://github.com/jonschwenk/cusp/issues/66) | McLaren_2024_Herbivory | 1,238 | Dated treatment/replicate probes at nine source-site coordinates, flagged CS. Exclude 60 unavailable entries; hold 22 submerged measurements with unresolved depth reference. |
| [67](https://github.com/jonschwenk/cusp/issues/67) | Kolari_2026 | 12 | Extract explicit summer thaw evidence once per event, not per laboratory section. Hold seven negative labels with uncertain investigation limits and one winter presence. |
| [68](https://github.com/jonschwenk/cusp/issues/68) | Voigt_2023 | 173 | Dated manual-campaign thaw values. Twenty-one sole soil-gas event dates are explicitly assigned/approximate. Hold five discordant flux/gas-date events; exclude 21 blank depths. Method unspecified: unknown/MU. |

The [Palmtag and Yamal audit](issues-54-58-audit.md) records the duplicate-column
investigation and the original expedition report's microsite definitions. No
zero or blank thaw depth is promoted to a detection merely to increase the yield.

Each staged source supplies original input evidence, a deterministic processor,
provenance/interpretation, processed observations, a review map, exact plotted
data and map code. Maps summarize repeats only for display where stated;
processed observations retain independent dates and measurement support.
Numeric limits are shown separately from detections. No exact `pf_depth` is
invented for seasonal endpoints.

## Sources requiring a decision or additional evidence

| Issue | Decision | What must be resolved |
|---|---|---|
| [52](https://github.com/jonschwenk/cusp/issues/52) | Hold | Only 23 explicit permafrost-labelled drill intervals, not the full shothole inventory. Recover dates and shallow support; decide on presence-only driller evidence. |
| [54](https://github.com/jonschwenk/cusp/issues/54) | Hold | Duplicate depth-field definitions/units and conflicting values; 50 ALLena coordinate/date/depth matches require native-identity/provenance confirmation before filtering. See the pedon audit. |
| [55](https://github.com/jonschwenk/cusp/issues/55) | Hold | Profile-specific collection year/range missing despite article and full supplementary workbook review. Publication year is not sampling year. |
| [59](https://github.com/jonschwenk/cusp/issues/59) | Do not ingest current thermal series | All eight boreholes fail even an optimistic two-year persistence prerequisite; longest nonpositive run is 631.25 days. |
| [61](https://github.com/jonschwenk/cusp/issues/61) | Archive lead | No verified public row-level GIS bundle or reuse terms recovered. User-access review remains useful. |
| [69](https://github.com/jonschwenk/cusp/issues/69) | Hold spatial-support decision | 430 sound thaw means, but four blocks have only a coarse valley coordinate; recovered author companions do not identify the block locations. |
| [70](https://github.com/jonschwenk/cusp/issues/70) | Hold reuse/representation decision | UTM8 conflict resolved using the original map/table. Need acceptable factual-data reuse basis and frozen-interval representation, then full event/overlap audit. |
| [71](https://github.com/jonschwenk/cusp/issues/71) | Hold | Explicit third-party consent clause, log identity/depth conflicts and coordinate recovery. |
| [72](https://github.com/jonschwenk/cusp/issues/72) | Hold | Credible bounded non-detections, but approximate unsurveyed plans require georeferencing and inventory reconciliation; reuse basis needs review. |
| [73](https://github.com/jonschwenk/cusp/issues/73) | Hold | Town coordinates are not forest-plot positions; recover native support and resolve the generic external-file license. |

[Engineering, thermal and spatial evidence](engineering/README.md) includes
original-report page references, reproducible checks and the compact NPR–A and
temperature audits. [Mongolia and Cherskii evidence](soil-and-carbon-holds.md)
records additional companion-file checks. No author contact was made.

## Validation and baseline protection

The ten sources add 1,950 observations. The combined working build has
89,060 rows and 76 sources. Canonical QC reports zero errors. Default 30 m
aggregation retains all observations with zero exclusions; aggregate
QC passes. Strict process metadata has 76 valid headers. Tests: 173 passed,
two skipped, 230 subtests passed. Strict documentation and the v1.4 README
release tracker pass. The first test run was started before aggregation existed;
the complete rerun after aggregation passed.

The final aggregation has **36,493 groups** and **89,060 members**.
[Machine-readable validation results](validation_results.json) and
[per-source counts, date ranges and depth statistics](staged_source_statistics.csv)
record the final checks and runtime versions.

Reproduce the shared checks after running each new source processor:

```sh
python -m cusp.generate_process_script_metadata --strict
python -m cusp.build
python -m cusp.qc validate-observations
python -m cusp.aggregate
python -m cusp.qc validate-aggregated
python -m pytest -q
python -m cusp.readme_tracker --check
python -m mkdocs build --strict
python scripts/check_review_baseline.py
```

All 87,110 published observation IDs remain present, with no substantive cell
changes. There are 90 numeric serialization differences below 1e-12 absolute
tolerance in the rebuilt working CSV; the archived release files are untouched.
See [baseline check results](baseline_validation.json) and
[the reproduction script](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/scripts/check_review_baseline.py).
This is not a new official export.

Source-specific overlap checks retain independent measurements rather than
deleting by proximity. In particular, 40 Imnavait experimental probes share a
date with one Kling watershed mean but have different support and values. The
relationship is documented in both processor headers.

The Svalbard supplement was initially blocked to automated retrieval. Quoted
filename and alternate searches were attempted, the missing evidence was flagged
to the user, and the user's successful download was verified and used. The file
is not missing from the repository; the unresolved remainder concerns scientific
grid identity. The paper has grids 1–4, whereas the workbook has 1/2/5/6. Native
1/2 match the supplemental labels and elevation spans independently; 5/6 do not
have an adequate complete crosswalk. This partial ingestion preserves the
distinction between an agent access failure and absent or uninterpretable data.

Two bounded delegated roles supported the coordinator: a source worker using
inherited model/effort settings, and `deep_reviewer` (requested role configuration:
GPT-6.1-sol, high effort). Runtime-effective model settings were not independently
confirmed. Workers did not launch further agents. Source attribution, review
decisions and reproducible evidence remain in this repository.
