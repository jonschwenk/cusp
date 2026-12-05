> Snapshot before the subsequent [maintainer decisions](../2026-12-05-maintainer-decisions/README.md); that follow-up supersedes the current counts and issue status below.

# Current review of the December dataset candidates

**Updated5December2026:14 sources contain823 eligible observations.** The earlier
18-source/3,241-observation review was superseded by the individual-coordinate
audit:2,418 previously staged observations are now held, and four sources have
zero eligible rows. Actual supplied or map/geometry-reconstructed observation
positions remain eligible; area-reference substitutions do not.

| Issue | Source | Earlier staged | Eligible now | Coordinate-held |
|---|---|---:|---:|---:|
| [#52](https://github.com/jonschwenk/cusp/issues/52) | DGGS_2025_NPRA | 23 | 23 | 0 |
| [#53](https://github.com/jonschwenk/cusp/issues/53) | Haralson_2023 | 27 | 27 | 0 |
| [#54](https://github.com/jonschwenk/cusp/issues/54) | Palmtag_2022 | 301 | 271 | 30 |
| [#55](https://github.com/jonschwenk/cusp/issues/55) | Schneider_2021_Mongolia | 54 | 54 | 0 |
| [#56](https://github.com/jonschwenk/cusp/issues/56) | Pond_Inlet_2025 | 36 | 36 | 0 |
| [#57](https://github.com/jonschwenk/cusp/issues/57) | Council_2025 | 40 | 40 | 0 |
| [#58](https://github.com/jonschwenk/cusp/issues/58) | Yamal_2007_2008 | 37 | 37 | 0 |
| [#60](https://github.com/jonschwenk/cusp/issues/60) | Schuuring_2024 | 557 | 0 | 557 |
| [#64](https://github.com/jonschwenk/cusp/issues/64) | Leffler_2025_Old_Chevak | 54 | 54 | 0 |
| [#65](https://github.com/jonschwenk/cusp/issues/65) | Ely_2024 | 62 | 58 | 4 |
| [#66](https://github.com/jonschwenk/cusp/issues/66) | McLaren_2024_Herbivory | 1,238 | 0 | 1,238 |
| [#67](https://github.com/jonschwenk/cusp/issues/67) | Kolari_2026 | 20 | 20 | 0 |
| [#68](https://github.com/jonschwenk/cusp/issues/68) | Voigt_2023 | 178 | 178 | 0 |
| [#69](https://github.com/jonschwenk/cusp/issues/69) | Deschamps_2022 | 430 | 0 | 430 |
| [#70](https://github.com/jonschwenk/cusp/issues/70) | Amec_2018_Inuvik | 10 | 10 | 0 |
| [#71](https://github.com/jonschwenk/cusp/issues/71) | Stantec_2023_Iqaluit | 7 | 7 | 0 |
| [#72](https://github.com/jonschwenk/cusp/issues/72) | DOWL_2009_Haines | 95 | 8 | 87 |
| [#73](https://github.com/jonschwenk/cusp/issues/73) | Loranty_2018 | 72 | 0 | 72 |

The three mixed sources retain only individually supported subsets: Palmtag271,
Ely58 and Haines8. Schuuring, McLaren, Deschamps and Loranty are deferred; their
extractions and recovery evidence remain outside normal build inputs. Reuse
terms remain the maintainer's decision and did not cause these exclusions.
The earlier temperature-evidence gap(#59) and missing Golder database(#61)
remain separate from this coordinate audit.

The [current audit](../2026-12-05-coordinate-audit/README.md) records evidence,
tests and the checks of all six sources first added in v1.3/v1.4. That retrospective
check additionally defers4,556 MyThaw/Errington observations from future working
builds. All archived/latest published exports remain unchanged. The working
build is not a new release and creates no new version or PR.

Each tracking issue remains self-contained, with coordinate/time support,
duplication, interpretation/examples, reuse, validation and final blockers.
`coordinates: approximate` identifies sources with coordinate-held records;
zero-eligible candidates are closed for future revisiting, while mixed-source
issues remain open for review of their supported subsets.

Current machine-readable checks: [validation results](validation_results.json),
[published-baseline protection](baseline_validation.json), and
[source counts](../2026-12-05-coordinate-audit/staged_counts.csv).
