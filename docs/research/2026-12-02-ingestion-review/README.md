# Review of the twenty December data issues

**Ten sources are prepared for review, adding 1,950 observations.** The other
sources have specific work or decisions left before observations can be added.
Haines has been reassessed: its depth-limited no-permafrost observations are
useful, and the next step is to finish extracting their locations.

Each dataset issue contains its own plain-language explanation, measurements,
exclusions, remaining questions and relevant files. This summary is not linked
from those issues as a substitute for their individual reviews.

The work is on `review/dataset-sources-2026-12-02`, starting from published
CUSP v1.4. No new release or PR has been created. Prepared observations still
need the maintainer's review before release.

## Prepared observations

| Issue | Dataset | Observations | What was prepared |
|---|---|---:|---|
| [#53](https://github.com/jonschwenk/cusp/issues/53) | ASTAR, Alaska | 27 | Summer probe measurements at 27 stations. Other stations do not clearly identify frozen ground. |
| [#56](https://github.com/jonschwenk/cusp/issues/56) | Pond Inlet | 36 | Four failed probes were excluded. Locations were calculated from the documented transects; the sampling day is approximate. |
| [#57](https://github.com/jonschwenk/cusp/issues/57) | Council, Alaska | 40 | June 2025 probe measurements. Approximate sample positions and dates are clearly marked; the conflicting 2024 archive date is documented. |
| [#58](https://github.com/jonschwenk/cusp/issues/58) | Yamal vegetation survey | 37 | Different ground types keep their separate average depths. Five contradictory zeros and eleven plots without depths were excluded. |
| [#60](https://github.com/jonschwenk/cusp/issues/60) | Svalbard frost tubes | 275 | The downloaded supplement locates two grids. Another 282 measured depths remain out because their grid locations are unclear. |
| [#64](https://github.com/jonschwenk/cusp/issues/64) | Old Chevak | 54 | One average per plot from two original probe readings, all measured on 9 July 2023. |
| [#65](https://github.com/jonschwenk/cusp/issues/65) | Seward Peninsula plant study | 58 | 56 measured depths and two cases where the probe did not reach permafrost within 120 cm. Repeated copies were removed; rocky sites and missing positions were left out. |
| [#66](https://github.com/jonschwenk/cusp/issues/66) | Small-mammal experiment | 1,238 | Original dates and experiment treatments are kept. Positions represent nine sites, rather than individual probes. Underwater and missing measurements were left out. |
| [#67](https://github.com/jonschwenk/cusp/issues/67) | Hudson Bay peat cores | 12 | One observation for each field event with an explicit thaw depth. Laboratory slices were not counted as extra field observations. |
| [#68](https://github.com/jonschwenk/cusp/issues/68) | Methane field studies | 173 | Thaw measurements are kept with the best available field date. Some dates are explicitly approximate; five records with conflicting dates remain out. |

## Sources with work or a decision remaining

| Issue | Dataset | What remains |
|---|---|---|
| [#52](https://github.com/jonschwenk/cusp/issues/52) | NPR–A drill cards | 23 holes explicitly mention permafrost. Their dates and useful depth intervals still need checking. |
| [#54](https://github.com/jonschwenk/cusp/issues/54) | Palmtag soil profiles | Two columns have the same depth heading but sometimes disagree. Their meanings and units need to be established before choosing values. |
| [#55](https://github.com/jonschwenk/cusp/issues/55) | Mongolian soil profiles | Useful locations and depth information are available, but I could not establish when the profiles were measured. |
| [#59](https://github.com/jonschwenk/cusp/issues/59) | Mud-sump temperature records | The current records do not establish two years of frozen ground. They cannot yet be converted into the proposed permafrost observations. |
| [#61](https://github.com/jonschwenk/cusp/issues/61) | Golder historical GIS | I found a description of the database, but not a downloadable database or usable collection of its reports. |
| [#69](https://github.com/jonschwenk/cusp/issues/69) | Bylot Island experiment | 430 useful-looking measurements have only a broad valley location. Decide whether that location is sufficient, or recover positions for the four experimental blocks. |
| [#70](https://github.com/jonschwenk/cusp/issues/70) | Inuvik boreholes | Locations are available. Extract each hole’s actual ground conditions and depths, check for existing copies, and finish checking reuse terms. |
| [#71](https://github.com/jonschwenk/cusp/issues/71) | Iqaluit boreholes | The report expressly requires consent for third-party use. Some hole labels, depths and locations also need checking. |
| [#72](https://github.com/jonschwenk/cusp/issues/72) | Haines Highway | Proceed with extracting locations and preparing supported records. No permafrost found down to a known depth is useful even when a boulder stopped the hole. This was unfinished processing, not a reason to reject the source. |
| [#73](https://github.com/jonschwenk/cusp/issues/73) | Cherskii forest plots | The published coordinate is for the town, not the plots. Recover a defensible study location and finish checking the measurement files’ reuse terms. |

The maps preserve the difference between measured thaw depth and the depth to
which a hole or probe was checked. Repeat measurements are kept in the data;
any averaging used just to make the map readable is explained in that issue.

Detailed checking notes remain available for reproducibility:
[engineering reports and temperature records](engineering/README.md),
[Palmtag and Yamal](issues-54-58-audit.md), and
[Mongolia and Cherskii](soil-and-carbon-holds.md).

## Validation and baseline protection

The ten sources add 1,950 observations. The combined working build has
89,060 rows and 76 sources. The format and data-consistency checks found no errors. Grouping nearby
observations into 30 m map cells kept every observation and passed its checks. Strict process metadata has 76 valid headers. Tests: 173 passed,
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
