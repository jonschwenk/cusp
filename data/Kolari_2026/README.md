# Kolari_2026: ingestion review

Issue: 67. Release clearance: **needs_review**.

Kolari, Tiina Hilkka Maria and colleagues (2026). Bulk density and loss-on-ignition data for peat cores collected in 2023-2025 from the northwestern Hudson Bay Lowlands, Canada. PANGAEA. https://doi.org/10.1594/PANGAEA.997772

## Source evidence and interpretation

Extract one observation for each of the 12 events explicitly reporting permafrost and a numeric thaw depth. Laboratory intervals are not permafrost replicates.

Do not ingest seven no-permafrost labels: coring peat to mineral soil does not document a complete frozen-ground investigation to the penetration depth. Preserve them in the audit for review.

Exclude SKID1 winter presence for now: source permafrost classification is explicit but its March core does not independently establish persistence or thaw depth. No artificial exact depth is assigned.

Recognize the original WAP34A Permaforst typo explicitly; retain raw comment and RC flag.

Preserve each event's actual collection date and verify all its laboratory-row dates agree.

Use the consistent laboratory-row geographic coordinate pair for each event, preserving its precision. Verify rounded header coordinates agree within 0.000006 degree; preserve both in audit. CS marks the event-level core position.

## Counts and limitations

12 retained records at 12 source coordinate pairs; 2023-08-10 to 2025-08-17. Numeric thaw depths 28–50 cm (median 41.5); 0 bounded non-detections.

Summer thaw depths are field observations, not annual maximum ALT. The canonical method is unknown with MU: combined metal-box/SIPRE collection is preserved verbatim but does not map exactly to an existing method code.

The 2023-2025 campaigns postdate Palmtag 2022. No matching source event identity was found among baseline Canadian data; no proximity exclusions. See overlap_review.csv.

## Reproduce and review

Run the processor in this folder, then from repository root:

```sh
python scripts/audit_source_overlap.py data/Kolari_2026
python scripts/plot_source_review.py data/Kolari_2026
```

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv); [statistics](validation_statistics.json); [baseline overlap screen](overlap_review.csv); [same-day overlap candidates](overlap_date_candidates.csv). All repeated observations remain in the processed table. Maps show one point per original coordinate pair, colored by median for display only. Observation limits have a separate panel; no unmeasured permafrost depth is plotted.

## Retrieval and reuse

Issue #67; CC BY 4.0 in the original export. All 20 events audited; twelve retained. Needs scientific and release review. Original-byte SHA-256 checks are pinned in `input_sha256.json` and verified by the processor. Raw upstream text uses `-text` attributes to preserve checksums across checkouts.

- https://doi.pangaea.de/10.1594/PANGAEA.997772?format=textfile
