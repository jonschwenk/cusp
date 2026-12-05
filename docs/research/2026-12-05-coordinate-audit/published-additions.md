# Coordinate audit of new datasets in CUSP v1.3 and v1.4

Audit date: 2026-12-05. Evidence baseline: `f507555c706b929920908a795f91a5c52f580583`.
Scope: **all six datasets first published in v1.3 or v1.4, 6,846 observations**.
This is a retrospective assessment against the maintainer's newly stated
individual-location requirement. Current source deferral is implemented below;
immutable published release files remain unchanged.

**Result: 2,290 observations fit the location requirement; 4,556 published
observations currently lack individually supported locations.** The latter are
all 4,399 `MyThaw_2026` and all 157 `Errington_2024` observations. Their numerical
coordinates locate shared transects/sites rather than the individual observation
positions. This is a demonstrated problem in the published representation;
whether recoverable maps or geometry can rescue some or all rows remains open.
No whole new dataset is left unaudited. Both failing sources are now deferred
from current builds, with all extraction evidence preserved outside canonical
build-input filenames.

## Rule applied

Each observation needs a source-supplied measurement-site position or a position
reasonably reconstructed from maps or documented geometry. Approximate positions
are acceptable; survey-grade accuracy is unnecessary. Repeat visits at the same
actual site remain distinct observations. A watershed, region, site or transect
representative coordinate does not locate its constituent measurement points.
Likewise, an area aggregate without point support is ineligible. A local mean
within a documented 25 cm radius of a geolocated instrument is point-supported,
with that footprint explicitly retained.

## Complete release accounting

The deterministic [audit script](release_coordinate_audit.py) compares
`cusp_obs_id` and every canonical value in the immutable archived CSVs. It also
compares source vocabulary and reference-table keys at git tags `v1.2`, `v1.3`
and `v1.4`, plus the version-matched archived BibTeX keys. The tag-era reference
table is `data/cusp_sources_bibtex.csv`; the newer `source_reference_crosswalk.csv`
did not exist at those tags. All three independent source-key differences agree
exactly with the new observation sources below.

| Release | Exact source key | Added observations | Source site IDs | Stored coordinate pairs | Finding |
| --- | --- | ---: | ---: | ---: | --- |
| v1.3 | `Yukon_Permafrost_Database` | 973 | 831 | 827 | Fit: individual investigations and instrument stations |
| v1.4 | `MyThaw_2026` | 4,399 | 277 | 19 | Fail as represented: shared transect/site coordinates |
| v1.4 | `Sannel_2020` | 24 | 8 | 8 | Fit: actual thermistor sites, local replicate footprint |
| v1.4 | `Zastruzny_2024` | 68 | 34 | 34 | Fit: individual RTK/GPS positions, two visits |
| v1.4 | `Sjoberg_2026_Two_Boat_Lake` | 1,225 | 175 | 175 | Fit: endpoints and documented station offsets |
| v1.4 | `Errington_2024` | 157 | 157 | 17 | Fail as represented: quadrats assigned transect coordinates |
| **Total** | **6 new sources** | **6,846** | | | **2,290 fit; 4,556 fail current support** |

Site IDs and coordinate-pair counts are descriptive, not independent-location
counts or eligibility tests. Errington's IDs encode quadrat/campaign identity;
Yukon's repeated thermal years legitimately share instrument positions.

The archive comparison gives 80,264 → 81,237 → 87,110 rows: exactly 973 new
observations in v1.3 and 5,873 in v1.4. Both comparisons have **zero missing old
IDs and zero changed old rows**. Git history independently attributes the Yukon
ingestion to `371a2db` and the five v1.4 additions to `844e546`/`65d4cf4`, approved
in `3b54c9f`; release commits are `86a54d1` and `4c27125`.

## Source-specific evidence and next steps

### Yukon_Permafrost_Database — fit, 973 observations

The 803 geotechnical rows are individual hole/profile investigations, not
averages across projects: 799 use each investigation's supplied NAD83 UTM
position transformed to WGS84, and four use its documented Avenza decimal
position. The processor holds supplied-coordinate contradictions over 10 m and
preserves the full original location object. Acquisition method is blank for
798 of the UTM rows; that limits accuracy claims but does not turn individual
hole coordinates into region centroids. The other 170 rows are repeated
two-year thermal-presence bounds at **28 actual instrument stations**; depth
selection and time windows do not spatially aggregate stations.

Evidence: [processor spatial handling, lines 30–32](https://github.com/jonschwenk/cusp/blob/v1.3/data/Yukon_Permafrost_Database/process_yukon_permafrost_database.py#L30),
[per-hole coordinate selection, lines 127–148](https://github.com/jonschwenk/cusp/blob/v1.3/data/Yukon_Permafrost_Database/process_yukon_permafrost_database.py#L127),
[native-location retention, lines 191–195](https://github.com/jonschwenk/cusp/blob/v1.3/data/Yukon_Permafrost_Database/process_yukon_permafrost_database.py#L191),
[per-station thermal output, lines 229–235](https://github.com/jonschwenk/cusp/blob/v1.3/data/Yukon_Permafrost_Database/process_yukon_permafrost_database.py#L229).
The [README, lines 63–74](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Yukon_Permafrost_Database/README.md#L63)
documents the investigation/station accounting. No coordinate-rule exclusion
is recommended from this quick audit; retain original accuracy and repeated-year
support caveats.

### MyThaw_2026 — fails current point support, 4,399 observations

These are individually identified seasonal transect points and repeat visits,
but **all 4,399 rows inherit a shared transect/site location**. For 2021, 2023 and
2024 the processor copies the `of transect` fields to every point; for 2022 it
copies the more precise site-description fields because transect coordinates
were whole degrees. More digits in a site description do not provide point
locations. The source README explicitly says individual station GPS positions
are unavailable and the coordinates support regional location. The four pinned
raw PANGAEA headers independently distinguish `of transect` longitude/latitude
from `ID of transect point`. Forty rows also carry source local-summary flags;
they are already within this 4,399-row coordinate failure count, not additional
failures.

Evidence: [v1.4 README, lines 81–88](https://github.com/jonschwenk/cusp/blob/v1.4/data/MyThaw_2026/README.md#L81),
[processor spatial handling and limitation, lines 25–30](https://github.com/jonschwenk/cusp/blob/v1.4/data/MyThaw_2026/process_mythaw_2026.py#L25),
[point ID and coordinate assignment, lines 144–166](https://github.com/jonschwenk/cusp/blob/v1.4/data/MyThaw_2026/process_mythaw_2026.py#L144).
Worked published example: `obs_dbcf3084390c0528`, `Bayelva_T1_P000`,
2022-06-23, uses 78.9208283 N, 11.8332567 E from the site-description fields;
the same assignment procedure applies to other point IDs. A point number alone
does not establish that this coordinate is that point.

Recommended follow-up: inspect the linked protocol documents, site/transect
overview images and original CALM geometry for anchors, orientation and point
spacing, with a row-to-reconstruction crosswalk. The raw files contain image
references, so reconstruction has not been ruled out. Until a point-specific
mapping is demonstrated, these 4,399 rows do not meet the new rule. Do not
claim that the whole source is permanently unrescuable or delete repeat visits.

### Sannel_2020 — fit with local support, 24 observations

The stored locations are the actual thermistor cables, converted from the
workbook's station degrees-and-decimal-minutes coordinates, rather than peatland
centroids. Nine rows are means of three probes **within 25 cm radius of the
same cable**, 13 are station-local bounded non-detections and two are installation
readings. Thus the nine means have a documented small measurement footprint;
they are not broad landscape-unit averages assigned an arbitrary coordinate.
Eight stations have retained records; the unsampled station/cells remain excluded.

Evidence: [processor, lines 14–22](https://github.com/jonschwenk/cusp/blob/v1.4/data/Sannel_2020/process_sannel_2020.py#L14),
[station-coordinate lookup, lines 117–125](https://github.com/jonschwenk/cusp/blob/v1.4/data/Sannel_2020/process_sannel_2020.py#L117),
the unchanged workbook `Read me` station table and `Thaw depth` station/date cells,
and the [original paper, section 3.2, p. 258](https://www.researchgate.net/publication/339503529_Ground_temperature_and_snow_depth_variability_within_a_subarctic_peat_plateau_landscape).
The [provider record](https://bolin.su.se/data/v7/sannel-2020-temperature-1)
identifies nine monitoring sites across six landscape units. Preserve the
unspecified-datum caveat and the 25 cm local support; no coordinate-rule exclusion
is recommended. The installation-date discrepancy is outside this coordinate audit.

### Zastruzny_2024 — fit, 68 observations

The unchanged raw frost-table subset supplies a longitude and latitude for each
RTK/GPS position. The two dates revisit the same 38 source positions; 34 per
date are retained, giving **34 located points and 68 observations**. No shared
region coordinate or spatial averaging is substituted. The eight unresolved
120 cm entries were already held and are not published-coordinate failures.

Evidence: [raw column headers, line 1](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Zastruzny_2024/Disko2015_frost_table.tab#L1)
explicitly label real-time-kinematic differential coordinates;
[README, lines 35–48](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Zastruzny_2024/README.md#L35)
documents visits, raw positions and coordinate preservation. No coordinate-rule
exclusion is recommended; preserve both dates.

### Sjoberg_2026_Two_Boat_Lake — fit by reconstruction, 1,225 observations

The two source PANGAEA events supply georeferenced start/end coordinates and
each raw record supplies its offset on a 50 m transect at 0.5 m spacing. The
processor places each offset proportionally along the endpoint geodesic. This
is a documented point-by-point reconstruction, not assignment to a transect
midpoint. Endpoint separations of 51.73 m and 48.90 m differ slightly from the
nominal 50 m; the stored precision does not imply surveyed station accuracy.
The retained **85 A stations plus 90 B stations** each have seven visits.

Evidence: [README, lines 52–59](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Sjoberg_2026_Two_Boat_Lake/README.md#L52),
[endpoint reconstruction, lines 69–87](https://github.com/jonschwenk/cusp/blob/v1.4/data/Sjoberg_2026_Two_Boat_Lake/process_sjoberg_2026_two_boat_lake.py#L69),
[offset-to-station mapping, lines 103–120](https://github.com/jonschwenk/cusp/blob/v1.4/data/Sjoberg_2026_Two_Boat_Lake/process_sjoberg_2026_two_boat_lake.py#L103),
and the pinned raw members `PANGAEA.989941.tab`/`PANGAEA.989942.tab` inside
`pangaea_transects.zip` (event endpoint metadata and `Dist [m]` column).
No coordinate-rule exclusion is recommended; retain the interpolation flag,
original offsets and straight-chord approximation.

### Errington_2024 — fails current point support, 157 observations

All 157 retained quadrat/campaign rows are joined to the source's **transect**
coordinate using site and transect keys. The observation is at a quadrat but
its assigned longitude/latitude is shared across different quadrats. The
processor explicitly does not reconstruct from `dfc`: that quantity is distance
from a moving collapse boundary, not a georeferenced station offset. The 157
rows comprise 94 measured frost depths and 63 measured penetration-limit
non-detections; this location problem affects both classes. It is independent
of the 121 raw rows already excluded for measurement interpretation.

Evidence: [v1.4 README, lines 68–73](https://github.com/jonschwenk/cusp/blob/v1.4/data/Errington_2024/README.md#L68),
[processor spatial handling, line 21](https://github.com/jonschwenk/cusp/blob/v1.4/data/Errington_2024/process_errington_2024.py#L21),
[coordinate join, lines 68–83](https://github.com/jonschwenk/cusp/blob/v1.4/data/Errington_2024/process_errington_2024.py#L68),
and [output assignment, lines 109–115](https://github.com/jonschwenk/cusp/blob/v1.4/data/Errington_2024/process_errington_2024.py#L109).
The original [Dryad README, Table 1](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Errington_2024/upstream_README.md#L17)
labels `env_transect.csv` as site/transect-level data. Worked published example:
`obs_617ddf2a5fc06af8`, quadrat `T1.F2.Q1.1`, is located at its transect's
61.64141667 N, 121.40672 W, not an individually recovered quadrat location.

Recommended follow-up: inspect the cited 2018/2020 monitoring-network site
reports and paper supplements for georeferenced transect anchors, bearings and
quadrat ordering. Recover only demonstrably reconstructable quadrats and preserve
campaign repeats. Until then, all 157 rows lack the individual-location support
required by the new rule; `dfc` alone cannot repair them.

## Verification and limitations

### Current working-source deferral

The maintainer directed enforcement on 2026-12-05. The source processors now have
`release_clearance = "deferred"` and emit only
`data/MyThaw_2026/deferred_coordinate_evidence_mythaw_2026.csv` (4,399 rows) and
`data/Errington_2024/deferred_coordinate_evidence_errington_2024.csv` (157 rows).
Their former `processed_*.csv` files were renamed to those evidence paths. The
normal build's deferred-source handling must skip these sources, excluding
exactly **4,556 formerly published rows**.
Rerunning either processor preserves that exclusion and removes its obsolete
generated canonical file if one remains from an older processor version. Raw
source files and measurement/exclusion accounting remain unchanged. The saved
historical PNGs are labelled as historical in each README; plotting scripts now
read deferred evidence and label newly rendered maps as deferred.

Focused tests run each processor twice in temporary source directories, including
a stale legacy canonical file, and verify deterministic evidence, original
observation counts and absence of build input files. Existing semantic checks
continue to test measured values, bounds, copied protocols and exclusions.
The two focused test files passed **12 tests** on 2026-12-05; the deterministic
archive/evidence audit and local documentation-link checks also passed. This
does not approve a new release or rewrite immutable v1.4 exports.

Reproduce with `D:/Research/Miniforge3/envs/cusp/python.exe docs/research/2026-12-05-coordinate-audit/release_coordinate_audit.py`.
The machine-readable [result](release_coordinate_audit.json) records
archive SHA-256 hashes, release differences, reference citations, source counts,
original spatial metadata and example observation IDs. The four eligible-source
processors match their introduction-tag versions after newline normalization;
the two deferred processors now enforce the rule above. Their deferred evidence
is checked against the introduction-tag processed files without changing any
extracted values. Published site/date/coordinate tuples exactly match current
source evidence for the five v1.4 additions. Yukon differs only by decimal serialization up to
3 × 10⁻¹⁴ degrees, immaterial to location support.

This quick audit inspected processors, checked-in raw provenance, source
documentation and the Sannel methods paper; it did not reconstruct new positions
or exhaust every externally linked map. No public archive, raw source data,
issue or label was changed by this source/audit work. Current working processors
and clearance implement the authorized deferral; a separate maintainer decision
is required for any future published correction or release. Historical release
files remain immutable. The source-specific follow-ups above assess potential
recovery; they do not establish individual coordinates that are presently absent.
