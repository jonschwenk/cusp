# Data Discovery chat handoff — 2 December 2026

## Purpose and current task boundary

The user requested a dedicated **Data Discovery** chat in the CUSP desktop
project. It was forked from **Skills + CUSP**, preserving the actual conversation
history. The parent chat is organizing agent guidance; this handoff does not
start a new search, ingestion, issue-posting campaign or release.

Project folder: `D:\Research\cusp`; repository: `D:\Research\cusp\cusp`.
Other release/review worktrees exist. Check current branches, worktrees, published
versions and issue status before acting; the documentation checkout can be stale.

Read the three canonical guides:

- [Repository overview](https://github.com/jonschwenk/cusp/blob/main/agents/repo-overview.md)
- [Data Discovery](https://github.com/jonschwenk/cusp/blob/main/agents/data-discovery.md), invoked through
  [`cusp-dataset-search`](https://github.com/jonschwenk/cusp/blob/main/.agents/skills/cusp-dataset-search/SKILL.md)
- [Data Ingestion](https://github.com/jonschwenk/cusp/blob/main/agents/dataset-ingestion.md)

The general [Deep Search skill](https://github.com/jonschwenk/cusp/blob/main/.agents/skills/deep-search/SKILL.md) stays
domain-neutral; CUSP-specific incidental-observation guidance lives in the
project guides. The skill wrapper points to those guides rather than maintaining
a second scientific policy.

## What the user wants from discovery

Develop a reusable, genuinely deep searching process, not just an initial web
search or the first ten pages. Use multiple adaptive rounds and direct catalog
retrieval, then inspect files, metadata, dictionaries and relevant original
publications. Build on the available skills and resources rather than looking
only in one official skills repository. Judge search quality by traceable
evidence, coverage, novelty and usable observations, not search-result counts.

The easily found permafrost monitoring datasets have already received attention.
Look for data collected for other reasons that happen to contain permafrost
evidence. Requested branches include:

- public road, pipeline, foundation and other engineering borehole activity;
- broader incidental sources, including soils/carbon/ecology, exploration,
  water and contamination investigations, and potentially insurance or damage
  documents containing actual engineering observations;
- municipal, borough and other local-government records beyond familiar federal
  datasets (Fairbanks was an example);
- Russian-language publications and archival tables.

Prefer data obtainable now without contacting authors. A couple of well-evidenced
archive-only leads can be worth issues when requested; label them honestly. Do
not interpret this preference as permission to count inaccessible references as
verified data, or to contact people. Discovery and ingestion are separate tasks.

## Existing discovery evidence and queue

[24 November report](2026-11-24-incidental-permafrost/report.md) and its candidate
register cover the four requested branches, including 22 leads. The
[29 November report](2026-11-29-deep-discovery/report.md), candidate JSON, query
log, catalog log and issue bodies document a later deep search: 46 web queries
and approximately 51 catalog requests, with ten candidate issues opened.
Those are historical coverage statistics, not a required query quota.

The ten issues below were checked against the then-current release-worktree
baseline. **Their status and event-level novelty have not been rechecked by this
handoff.** Read current issue comments before repeating work or deciding they
remain unprocessed. Counts below describe the inspected files, not approved
ingestion yields.

| Issue | Candidate and decisive evidence | Main review need |
|---|---|---|
| [52](https://github.com/jonschwenk/cusp/issues/52) | NPR–A shothole drill cards, DGGS DOI `10.14509/32137`; 26,124 holes and 31,357 interval rows in retrieved geodatabase | Winter frost/ice versus permafrost; original dates; interval bounds; provenance/overlap |
| [53](https://github.com/jonschwenk/cusp/issues/53) | ASTAR original 2022 field release `10.14509/31010`, found upstream of lab companion `31011`; 151 intervals, 92 unique stations, 27 frozen-refusal labels | Station versus interval counting; refusal semantics; lab versus field dates; narrative says 93 stations |
| [54](https://github.com/jonschwenk/cusp/issues/54) | Palmtag carbon pedons, `10.17043/palmtag-2022-pedon-1`; 651 profiles with relevant fields | Duplicate column names, sentinels, native CRS, ODC-By terms and underlying-provider overlap; completeness counts are not a joint eligible count |
| [55](https://github.com/jonschwenk/cusp/issues/55) | Mongolia soil-profile table, `10.5194/soil-7-563-2021`; 54 profiles, 22 labelled present and 32 absent | Recover collection dates; publication/satellite dates are insufficient; validate profile-bottom limits |
| [56](https://github.com/jonschwenk/cusp/issues/56) | Pond Inlet ecological survey, `10.18739/A2VM4304T`; 40 attempts, 36 numeric thaw values and four refusals | Campaign range, transect positions and uncertainty; refuse-to-rock is not a thaw measurement |
| [57](https://github.com/jonschwenk/cusp/issues/57) | Council tower-footprint survey, `10.18739/A2MW28H0H`; 40 measurements, June 2025 | Reconstruct transect coordinates; distinguish independent 2025 campaign from earlier NGEE records |
| [58](https://github.com/jonschwenk/cusp/issues/58) | Yamal vegetation relevés, PANGAEA `842691`; 49 dated 2007–2008 rows with thaw-depth columns | Five zeros, blanks, paired fields and scar context; do not infer unknown codes |
| [59](https://github.com/jonschwenk/cusp/issues/59) | ThinIce mud-sump temperatures, Zenodo `18154425`; eight boreholes/three sumps | Thermal interpretation may yield zero qualifying observations; negative annual mean alone is insufficient |
| [60](https://github.com/jonschwenk/cusp/issues/60) | Svalbard frost tubes: NIRD `10.11582/2024.00092` file was empty of usable measurements; companion Zenodo `11402162` held `Raw Data.xlsx`, 632 rows/79 plots/557 numeric values | Coordinate reconstruction, grid/elevation erratum, data-specific reuse terms and documentation of primary-file mismatch |
| [61](https://github.com/jonschwenk/cusp/issues/61) | Golder North Slope geotechnical GIS described in `10.1061/9780784412978.027` | Archival lead only: no verified public database download |

Some retrieved evidence and scripts reside outside the repository in
`D:\Research\cusp\catalog-search-benchmark\2026-11-29` (and the corresponding
24 November directory). Check the dated reports for provenance. Do not assume
local cached bytes establish today's live access, and do not commit large
archives merely to preserve this chat's context.

## Other unresolved leads, not a new ten-source shortlist

- Husky Drop Zone: Zenodo `14759122` / `22151800`; metadata existed but API and
  direct `HDZ1.pdf` routes returned 410 during the search. Filename and alternate
  record searches were tried. Recheck without asserting general unavailability.
- Heim West Siberian plots, Dryad `10.5061/dryad.sn02v6x2n`: public file metadata,
  but automated retrieval failed. Becker/Pollard airstrip Dryad
  `10.5061/dryad.t0k5k80` had a similar access gap. A user browser may work.
- PermafrostNet/Hodgson historical borehole ERDDAP endpoint returned 502;
  cached examples are not fresh retrieval evidence.
- Canadian GSC shothole collections and Yukon legacy highway boreholes merit
  index/download and overlap checks. Large stated archive counts are not yields;
  Yukon legacy data may already be in the ingested territorial database.
- Resolute probe refusals to rock/gravel, modeled ALT and climate products,
  abstract-only mentions and duplicate versions were not eligible observations
  merely because they appeared in search results.

## Ingestion and release context from the related chat

The related **New data ingestion** chat reports that issues **44–48** (myThaw,
Sannel, Two-Boat Lake, Disko, Errington) were ingested, reviewed, approved and
closed; do not rediscover them as new sources. Its latest completed release
report says **v1.4 is published**, 87,110 observations from 66 sources, at
[Zenodo DOI 10.5281/zenodo.24663319](https://doi.org/10.5281/zenodo.24663319)
and [GitHub v1.4](https://github.com/jonschwenk/cusp/releases/tag/v1.4).
This is a report from that chat, not an independent live-release audit in this
documentation task. Recheck the live baseline before subsequent discovery.

Important decisions carried into the guides:

- A failed automated Dryad download did not mean unavailable data: the user
  retrieved `env_quadrat.csv`. Search exact filenames in quotes and provider
  routes, verify supplied hashes, and surface unresolved access for user help.
- Use accessible compatible syntheses when original records are contact-only,
  preserving attribution, checking actual reuse terms and filtering known copies.
  Do not make an author-contact campaign a routine prerequisite.
- Keep raw codes and source meaning: peat/profile depth is not automatically a
  measured investigation limit for another campaign. Unknown codes and ambiguous
  records can be excluded with reasons instead of guessed into eligibility.
- Preserve independent dates, methods and nearby measurements. Resolve copies
  using provenance and source-specific rules, not broad spatial deduplication.
- Prepare reproducible maps, plot data and validation statistics for scientific
  review. New-source clearance stays `needs_review` until explicit approval;
  scientific/release approval precedes Zenodo staging or publication.

## Next interaction

Wait for the user's next discovery request. Start from the guides and updated
baseline; use the existing queue and query logs to choose unexplored branches.
The handoff itself authorizes no new search, issue posting, ingestion or release.
