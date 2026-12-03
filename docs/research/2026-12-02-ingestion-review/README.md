# Completed review of the twenty December data issues

**Eighteen sources are staged for review, adding3,241 observations.** This
completion pass recovered1,291 observations beyond the earlier1,950. Each of
the twenty issues has its own explanation, relevant sources, examples and
remaining limitations. Their issue reviews do not link an index of unrelated
datasets.

The work remains on `review/dataset-sources-2026-12-02`, based on published
CUSPv1.4. No new PR, version or published export is created. Every new source
has `release_clearance=needs_review`. **Reuse restrictions are reported for the
maintainer's executive decision; no scientifically usable record was excluded
because its license was unclear or restrictive.**

## Prepared observations

| Issue | Dataset | Rows | Completed processing |
|---|---|---:|---|
| [#52](https://github.com/jonschwenk/cusp/issues/52) | [NPR–A drill cards](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/DGGS_2025_NPRA) | 23 | 23 original, visually checked permafrost-labelled holes; depth bounds, no exact front. |
| [#53](https://github.com/jonschwenk/cusp/issues/53) | [ASTAR](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Haralson_2023) | 27 | Explicit summer frozen-ground probe endpoints. |
| [#54](https://github.com/jonschwenk/cusp/issues/54) | [Northern soil profiles](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Palmtag_2022) | 301 | 301 original profiles; 50 proven Lena copies removed; ambiguous profiles individually audited. |
| [#55](https://github.com/jonschwenk/cusp/issues/55) | [Mongolia soil profiles](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Schneider_2021_Mongolia) | 54 | All54 profiles; July/August2017/18 date range preserved with assigned midpoint index. |
| [#56](https://github.com/jonschwenk/cusp/issues/56) | [Pond Inlet](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Pond_Inlet_2025) | 36 | 36 supported transect visits; four failed probes excluded. |
| [#57](https://github.com/jonschwenk/cusp/issues/57) | [Council](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Council_2025) | 40 | 40 actual June2025 visits; no winter publication-date substitution. |
| [#58](https://github.com/jonschwenk/cusp/issues/58) | [Yamal](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Yamal_2007_2008) | 37 | 37 numeric depths; contradictory zeros and missing readings remain audited. |
| [#60](https://github.com/jonschwenk/cusp/issues/60) | [Svalbard](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Schuuring_2024) | 557 | All557 numeric measurements; 282 use shared support for two candidate grid positions. |
| [#64](https://github.com/jonschwenk/cusp/issues/64) | [Old Chevak](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Leffler_2025_Old_Chevak) | 54 | 54 original paired-probe means. |
| [#65](https://github.com/jonschwenk/cusp/issues/65) | [Seward plant measurements](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Ely_2024) | 62 | 62 ground groups;120cm sentinel is a non-detection bound; four groups use same-site support. |
| [#66](https://github.com/jonschwenk/cusp/issues/66) | [Small-mammal experiments](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/McLaren_2024_Herbivory) | 1,238 | 1238 measurements; underwater-reference ambiguities and missing depths individually audited. |
| [#67](https://github.com/jonschwenk/cusp/issues/67) | [Hudson Bay peat cores](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Kolari_2026) | 20 | All20 events:12 depths,7 bounded source classifications and1 winter presence. |
| [#68](https://github.com/jonschwenk/cusp/issues/68) | [Methane campaigns](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Voigt_2023) | 178 | 178 measured depths; five adjacent-day discrepancies retain both date bounds. |
| [#69](https://github.com/jonschwenk/cusp/issues/69) | [Bylot experiment](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Deschamps_2022) | 430 | All430 measurements at documented coarse study-site support. |
| [#70](https://github.com/jonschwenk/cusp/issues/70) | [Inuvik boreholes](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Amec_2018_Inuvik) | 10 | 10 original logs:9 detections with unknown boundary and1 bounded non-detection. |
| [#71](https://github.com/jonschwenk/cusp/issues/71) | [Iqaluit boreholes](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Stantec_2023_Iqaluit) | 7 | 7 supported holes; possible frost and duplicate shallow print remain audited. |
| [#72](https://github.com/jonschwenk/cusp/issues/72) | [Haines Highway](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/DOWL_2009_Haines) | 95 | All95 supplied auger logs;8 recovered individual locations and87 explicit corridor support. |
| [#73](https://github.com/jonschwenk/cusp/issues/73) | [Cherskii larch plots](https://github.com/jonschwenk/cusp/tree/review/dataset-sources-2026-12-02/data/Loranty_2018) | 72 | 72 dated means with coarse Y4 support; separate192 transect depths lack a linked survey year. |

## Two candidates without qualifying observations

- **#59, ThinIce temperatures:** all eight boreholes and36 indexed channels
  were inspected. No channel meets even an optimistic two-year continuously
  nonpositive-temperature screen; the longest possible run is631.25days.
  Seasonal temperatures are not independently classified permafrost records,
  and discrete sensor spacing does not establish continuous-profile absence.
  These are specific scientific limitations, not an access or reuse decision.
- **#61, Golder GIS:** the compilation description is verified, but the actual
  database and an original report index remain unidentified after exact-title,
  DOI, author, successor-company and public-agency/GIS searches. This access
  gap is flagged for maintainer review in [the source-specific access record](golder-access-review.md).
  No observation rows have been obtained from that lead. Unknown reuse terms
  were not used as a veto.

## Scientific interpretation and remaining review

Known approximate support is retained honestly rather than treated as a reason
to give up: study-site, two-grid, watershed and highway-corridor positions are
explicitly distinguished from individual surveyed coordinates. Coarse positions
must not be interpreted as accurately located30m samples. Maps summarize
repeats only for display and separate investigation limits from measured depths.

No-permafrost classifications end at their observed profile bottom, including
bedrock/boulder refusal. Winter source classifications remain distinct from
summer thaw observations. Assigned date indices preserve their uncertainty;
Mongolia's January2018 index explicitly represents July/August2017/2018, not a
winter visit.

Palmtag's50 proven original-event Lena copies are excluded using native IDs,
dates, coordinates, provider lineage and matching values. Other nearby campaigns
are retained independently. Every source has a complete row accounting,
checksum-checked inputs, processing metadata, map and exact plotted values.
Specific missing values, question marks, contradictory states, failed probes,
unlinked transect years and absent source rows remain visible in those audits.

## Validation

The working build contains90,351 observations from84 sources, including all
87,110 publishedv1.4 observations. Exact current QC/test results, source counts
and baseline comparisons are in [validation_results.json](validation_results.json),
[staged_source_statistics.csv](staged_source_statistics.csv) and
[baseline_validation.json](baseline_validation.json). Published export files
remain unchanged. No final reuse or release approval has been assigned.
