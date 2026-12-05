# Leffler_2025_Old_Chevak: ingestion review

Issue: 64. Release clearance: **approved**.

Leffler, A. Joshua; Beard, Karen; Kelsey, Katharine (2025). Soil pH, salinity, thaw depth, and respiration during summer 2023 near Old Chevak, Alaska. Arctic Data Center. https://doi.org/10.18739/A2DZ03380

## Source evidence and interpretation

Average the two source rod-to-resistance thaw readings in each 1-square-metre plot, preserving both raw values and SS. These are seasonal thaw depths on the source-described permafrost plateau; no annual maximum or independently measured permafrost depth is assigned.

Use 2023-07-09: CSV date_collected agrees with the methods. This CSV field is missing from the EML attribute inventory.

Preserve each plot's geographic coordinates; CS identifies the shared position supporting the two within-plot readings.

## Counts and limitations

54 retained records at 54 source coordinate pairs; 2023-07-09 to 2023-07-09. Numeric thaw depths 22–42.5 cm (median 30); 0 bounded non-detections.

Rod resistance is the source operational thaw endpoint, not a thermal persistence measurement. No obstruction or cap code is supplied for these 54 plots.

Overlap screening uses original campaign, date, plot identifiers and values. Whitley_2018 and Jones_2025 concern different 2016 and 2024 investigations; no proximity deduplication is applied. See overlap_review.csv for comparison against all baseline sources.

## Reproduce and review

Run the processor in this folder, then from repository root:

```sh
python scripts/audit_source_overlap.py data/Leffler_2025_Old_Chevak
python scripts/plot_source_review.py data/Leffler_2025_Old_Chevak
```

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv); [statistics](validation_statistics.json); [baseline overlap screen](overlap_review.csv); [same-day overlap candidates](overlap_date_candidates.csv). All repeated observations remain in the processed table. Maps show one point per original coordinate pair, colored by median for display only. Observation limits have a separate panel; no unmeasured permafrost depth is plotted.

## Retrieval and reuse

Issue #64. CC BY 4.0 in the original EML; retain Leffler, Beard and Kelsey attribution. Not approved for release. Original-byte SHA-256 checks are pinned in `input_sha256.json` and verified by the processor. Raw upstream text uses `-text` attributes to preserve checksums across checkouts.

- https://arcticdata.io/metacat/d1/mn/v2/object/doi%3A10.18739%2FA2DZ03380
- https://arcticdata.io/metacat/d1/mn/v2/object/urn:uuid:d07982ed-c6bc-4e01-8566-2b7334141b96

## Maintainer decision — 5 December 2026

[Issue #64 approval](https://github.com/jonschwenk/cusp/issues/64#issuecomment-7443046623): All obs approved for ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
