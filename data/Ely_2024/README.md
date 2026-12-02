# Ely_2024: ingestion review

Issue: 65. Release clearance: **needs_review**.

Ely, Kim; Yang, Dedi; Anderson, Jeremiah; Serbin, Shawn; Rogers, Alistair (2024). Plant physiology, shrub size, thaw depth and soil water content, Seward Peninsula, Alaska, 2023. NGEE Arctic / ESS-DIVE. https://doi.org/10.15485/2341585

## Source evidence and interpretation

Group only explicitly listed Co-locatedSamples within each measurement date; these copy one ground measurement across leaf samples. Verify group depths/site/date agree and retain one record.

Dictionary defines 120 as greater than 120, not a measured boundary: represented as bounded non-detection with obs_limit=120, LB; exact depths blank.

Exclude all rocky running-stream groups because resistance could be substrate; do not make them permafrost detections or absences.

Do not assign missing GPS groups to unrelated samples or a site centroid. Preserve them in audit for review.

Parse the covariate measurement date, not leaf gas-exchange or GPS observation time. Preserve GPS date separately.

Join sample IDs to the upstream dGPS table, using the first named colocated sample with surveyed coordinates. CS marks groups of colocated leaves/plants supported by one sample GPS. Preserve horizontal precision in metres and GPS date. No geometry is invented for groups lacking a surveyed member.

## Counts and limitations

58 retained records at 58 source coordinate pairs; 2023-07-15 to 2023-07-24. Numeric thaw depths 20–118 cm (median 65); 2 bounded non-detections.

Retained 2023 observations are a different campaign from Hanston 2022 and Moore's through-2022 synthesis; no proximity deduplication. See overlap_review.csv.

Some dictionary-supported 120-cm bounds remain excluded because their group has no usable GPS; this is a position gap, not an ambiguity in 120 semantics.

## Reproduce and review

Run the processor in this folder, then from repository root:

```sh
python scripts/audit_source_overlap.py data/Ely_2024
python scripts/plot_source_review.py data/Ely_2024
```

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv); [statistics](validation_statistics.json); [baseline overlap screen](overlap_review.csv); [same-day overlap candidates](overlap_date_candidates.csv). All repeated observations remain in the processed table. Maps show one point per original coordinate pair, colored by median for display only. Observation limits have a separate panel; no unmeasured permafrost depth is plotted.

## Retrieval and reuse

Issue #65. CC BY 4.0 in ESS-DIVE package metadata. All original authors retained; scientific/release review pending. Original-byte SHA-256 checks are pinned in `input_sha256.json` and verified by the processor. Raw upstream text uses `-text` attributes to preserve checksums across checkouts.

- https://api.ess-dive.lbl.gov/packages/doi%3A10.15485%2F2341585
- https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-6ef611ed021a1e3-20240129T193153974
- https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-2527a106b092e88-20240419T234914974
- https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-292a0c32495a20e-20240129T193153995
