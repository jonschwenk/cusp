# Maintainer decisions — 5 December 2026

Applied the maintainer's replies on 16 dataset issues. **766 observations across
13 sources are approved for ingestion.** Ely's58 observations remain staged at
`needs_review`: the requested explanation of copied ground measurements has
been supplied, but the clarification request is not an approval.

## Approved sources

| Issue | Source | Approved observations |
|---|---|---:|
| [#52](https://github.com/jonschwenk/cusp/issues/52) | DGGS_2025_NPRA | 23 |
| [#53](https://github.com/jonschwenk/cusp/issues/53) | Haralson_2023 | 29 |
| [#54](https://github.com/jonschwenk/cusp/issues/54) | Palmtag_2022 | 270 |
| [#55](https://github.com/jonschwenk/cusp/issues/55) | Schneider_2021_Mongolia | 54 |
| [#56](https://github.com/jonschwenk/cusp/issues/56) | Pond_Inlet_2025 | 36 |
| [#57](https://github.com/jonschwenk/cusp/issues/57) | Council_2025 | 40 |
| [#58](https://github.com/jonschwenk/cusp/issues/58) | Yamal_2007_2008 | 37 |
| [#64](https://github.com/jonschwenk/cusp/issues/64) | Leffler_2025_Old_Chevak | 54 |
| [#67](https://github.com/jonschwenk/cusp/issues/67) | Kolari_2026 | 20 |
| [#68](https://github.com/jonschwenk/cusp/issues/68) | Voigt_2023 | 178 |
| [#70](https://github.com/jonschwenk/cusp/issues/70) | Amec_2018_Inuvik | 10 |
| [#71](https://github.com/jonschwenk/cusp/issues/71) | Stantec_2023_Iqaluit | 7 |
| [#72](https://github.com/jonschwenk/cusp/issues/72) | DOWL_2009_Haines | 8 |

## Requested follow-up checks

- **ASTAR #53:** reviewed all151 field intervals and83 companion laboratory
  descriptions. Two additional auger logs contain explicit ground ice, giving
  29 observations:27 original thaw depths and two presence bounds at225/276cm.
  The other63 stations remain excluded. Air-dried sample descriptions cannot
  independently establish frozen field conditions.
- **Palmtag #54:** recovered finer date bounds for18 previously year-only
  profiles using original expedition and annual-report evidence. One remaining
  year-only record is now withheld;270 individually located profiles qualify.
  The date restriction is source-specific; it does not override the explicit
  midpoint/range approvals for Mongolia, Pond Inlet, Council or Voigt.
- **Council #57:** provider EML re-fetched unchanged. Multiple descriptive
  fields date the survey toJune2025 and distinguish tower establishment in2024;
  the conflicting coverage field is retained. Use flagged2025-06-27 index.
- **Ely #65:** the dictionary explicitly says one ground measurement was copied
  to co-located leaf-sample rows. Deduplication is not averaging separate probes
  or assigning independent locations to a centroid.58 individual ground readings
  remain staged; four GPS-missing groups and five rocky-stream groups stay out.
  The issue remains open for review of the clarification.
- **ThinIce #59:** no compatible observations approved; close with
  `dataset-not-ingested` per maintainer direction.
- **Golder #61:** one more title/author/successor search plus public GIS-catalog
  checks recovered no original database or report index. A catalog API timeout
  is reported as an access failure. Close with`dataset-not-found`; do not claim
  the database does not exist. See the detailed [access review](../2026-12-02-ingestion-review/golder-access-review.md).

## Issue disposition

Approved sources are closed as completed. Issues52,53,54 and72 receive
`dataset-partially-ingested`;54 and72 retain`coordinates: approximate` for
unlocated rows. Other fully approved subsets receive`dataset-ingested`.
Ely stays open and unapproved. Existing coordinate-deferred sources without new
maintainer replies remain deferred; no permissions or exclusion decisions were
invented for them.

The working build contains **83,378 observations from78 active sources**:
82,554 preserved published observations +766 newly approved +58 pending review.
It remains a review build; do not publish its pending-review subset. Historical
v1.3/v1.4 and latest exports are unchanged. No new version, PR or release is made.

The [decision ledger](decisions.json) preserves each instruction and its original
issue-comment URL. [Validation results](validation_results.json) record the
completed checks. Each issue itself contains its source-specific result;
the batch ledger is not linked from individual dataset issues.
