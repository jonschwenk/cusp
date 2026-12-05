# Mackenzie Valley peatland permafrost observations

Prepared for [CUSP issue #48](https://github.com/jonschwenk/cusp/issues/48).
**Current release clearance: `deferred` (2026-12-05). Zero observations from this
source are eligible for current CUSP builds.** All 157 otherwise interpretable
quadrat/campaign rows use shared transect coordinates; no individual quadrat
positions have been validated. The extraction is preserved in
[`deferred_coordinate_evidence_errington_2024.csv`](deferred_coordinate_evidence_errington_2024.csv),
outside the canonical `processed_*.csv` build-input naming convention. The processor preserves that
deferral on rerun and removes its obsolete canonical input if present.

Reconsider only after original maps or documented anchors, bearings and quadrat
ordering permit defensible individual reconstruction. Distance to a moving
collapse boundary (`dfc`) alone cannot supply positions. Raw files, scientific
extraction, exclusions and campaign repeats remain available. See the
[coordinate audit](../../docs/research/2026-12-05-coordinate-audit/published-additions.md).

Maintainer approval was recorded on [2026-11-29](https://github.com/jonschwenk/cusp/issues/48#issuecomment-7262277328) for the documented
retained subset, exclusions and limitations. Those observations were published
in v1.4; immutable archived exports remain unchanged. The extraction and review
below describe that historical representation, not current eligibility.

The observations are from Errington, Macdonald and Bhatti's Dryad version 2
dataset, [Data from: Rate of permafrost thaw and associated plant community
dynamics in peatlands of northwestern Canada](https://doi.org/10.5061/dryad.g4f4qrfz5),
published 2024-04-23. Dryad's dataset API states CC0-1.0. The associated paper
is [Errington et al. (2024), Journal of Ecology](https://doi.org/10.1111/1365-2745.14339).
The source describes 17 sites in the Mackenzie Valley, each with one or more
transects of contiguous 1 m² quadrats sampled in 2007–08 and 2017–18.

`env_quadrat.csv`, `env_transect.csv`, and `upstream_README.md` are unchanged
Dryad version 2 files. The processor pins their SHA-256 checksums. `community.csv`
and `species.csv` are not needed for this frost/probe ingestion and were not
copied into this folder; their published Dryad inventory checksums are
`2304b37384e4a87d3e428bef7458df2d2ffaeb7cde857a7b0a01b0be98136d2a` and
`99668bfd11ad6baaa776c59e8d3171cde3d1128bcb399e9bb3173f3cfe419fbe`,
respectively (confirm against Dryad's version inventory if these files are
needed later).

## Processing and row accounting

Run from the repository root:

```powershell
python data/Errington_2024/process_errington_2024.py
python data/Errington_2024/plot_ingestion_review.py
```

The raw table has 278 unique quadrat/campaign records and 18 transects. The
processor retains 157 records:

- 94 ice endpoints, where the reported frost depth equals the probe depth,
  retained as measured seasonal frost-table/permafrost detections in cm. The
  canonical schema has both `thaw_depth` and `pf_depth`; each field receives
  this same single source measurement to preserve the source's frost-table
  quantity. They are not two independent depth measurements.
- 63 T1 mineral endpoints in source-classified collapse-scar quadrats, retained
  as explicit non-detections with the measured probe penetration as a positive
  `obs_limit`; canonical depth fields are blank.

It records 121 additional source rows in `processing_audit.csv` without
promoting them to canonical observations:

- 110 T2 mineral endpoints lack verified fresh penetration limits: 102 have
  `probed` equal to carried-forward or inferred `peatd`, and eight have no
  numeric `probed`. These do not establish measured T2 probe limits.
- 8 T1 mineral endpoints are in transitional quadrats containing both
  permafrost and non-permafrost portions. A probe-point non-detection does not
  establish absence across the quadrat.
- 3 mixed `ice/ mineral` endpoints require interpretation.

The source's `adjfd = 200` is an analytical placeholder for near-surface
permafrost absence, not a measured depth or probe limit. `peatd = 0` on ice
records is an ecological encoding, not a measured peat depth. Neither is used
as an observation. Numeric frost depths range from 11.5 to 139 cm. Sampling
dates are only reported by year; the processor assigns September 1 as a
representative date and flags this approximation. The paper describes summer
sampling from late June through early September, so these values are not
asserted to be annual maximum thaw depth.

Coordinates are supplied per transect and repeated across its quadrats. The
source does not state a datum; the provisional longitude/latitude interpretation
is WGS84 and flagged for review. The processor does not infer quadrat positions
from `dfc`, which is distance from the moving collapse boundary rather than a
georeferenced transect coordinate. Quadrat IDs are retained as `site_id` so
distinct positions and repeated years remain separate observations.

The 4 km screen considered 87,009 existing processed CUSP rows; 39 lacked
usable coordinates and were omitted from distance calculations. Against all
18 transects, it found 62 nearby source-row/transect pairs (pairs
are not duplicate counts) and no demonstrated republished Errington
observations. FireALT/Talucci rows are as close as 0.100 km, but source
contributors and campaign dates differ; several 2018 rows represent a separate
Dieleman/Baltzer/Turetsky provider. One 2018 FireALT `b1` row is attributed to
Holloway and falls within the broad sampling season, so the site relationship
is documented for review. Moore et al.'s same-year 2008 row is a different
team and box sampling about 2.19 km away. Other nearby records are historical
campaigns or distinct later field programs. No records were removed by
proximity. See `overlap_review.md` and the complete pair table in
`overlap_review.csv`.

The seasonal interpretation and excluded mixed cases remain documented evidence.
The historical approval linked above does not resolve the new individual-location
requirement. The Dryad CC0 license independently supplies the upstream reuse basis.

![Overview map of transect coordinates and audited observations](errington_2024_review.png)

This checked-in image is the historical v1.4 review, not evidence of individually
located quadrats. Rerunning the plotting script labels the evidence as deferred.

The two-panel map summarizes observations at the source's transect coordinates.
Circle size indicates retained quadrat count; color shows the median frost depth
of retained ice detections in one panel and the median measured limit for
retained T1 collapse-scar mineral non-detections in the other. Gray site markers
have no retained observations for that panel. The exact coordinate summary is in
`review_plot_data.csv`; the complete unaggregated decisions and source values
are in `processing_audit.csv`. `plot_ingestion_review.py` reproduces the map.
