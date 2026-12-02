# McLaren_2024_Herbivory: ingestion review

Issue: 66. Release clearance: **needs_review**.

McLaren, Jennie; Uccello, Andrew; Boelman, Natalie; Griffin, Kevin; Gough, Laura; Rastetter, Edward; Rowe, Rebecca; Roy, Austin. Thaw depth measurements from a small mammal experiment near Nome, Toolik and Utqiagvik, 2018-2022. Arctic Data Center. DOIs 10.18739/A2S17SV3G, 10.18739/A2WS8HN8S, 10.18739/A21J97948. Publication dates verified using original DataCite DOI records.

## Source evidence and interpretation

Retain positive numeric surface-to-frozen-soil thaw depths as field probe detections; retain each treatment/replicate/date measurement independently. Missing values mean unavailable, not absence.

Exclude underwater-noted measurements until depth reference is resolved, even if numeric; preserve them in the audit.

Use each actual Date field; verify Year agrees. No entries are manufactured for missing years.

Use the matching named site's point bounding coordinates from each original EML. CS marks all rows: neither treatments nor replicates have surveyed coordinates here. No transect bearings or point positions are invented.

## Counts and limitations

1238 retained records at 9 source coordinate pairs; 2018-08-26 to 2022-08-23. Numeric thaw depths 13–114 cm (median 40); 0 bounded non-detections.

The experimental fencing treatment can change ground conditions and is retained in provenance. Ten replicate positions span a 10-m transect inside each treatment; the map summarizes source-site support only.

CALM/myThaw and other Toolik/Barrow/Seward data may share regional support but not this fenced herbivory experiment. Original treatment/date/replicate keys are unique. No proximity deduplication; see overlap_review.csv.

Kling_2025 has one Imnavait watershed summary on the same day as 40 Imnavait experimental probes (2022-08-23). None has equal thaw depth; separate watershed survey and treatment/replicate support are retained. No copied-event evidence was found; shared regional sampling support remains possible.

## Reproduce and review

Run the processor in this folder, then from repository root:

```sh
python scripts/audit_source_overlap.py data/McLaren_2024_Herbivory
python scripts/plot_source_review.py data/McLaren_2024_Herbivory
```

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv); [statistics](validation_statistics.json); [baseline overlap screen](overlap_review.csv); [same-day overlap candidates](overlap_date_candidates.csv). All repeated observations remain in the processed table. Maps show one point per original coordinate pair, colored by median for display only. Observation limits have a separate panel; no unmeasured permafrost depth is plotted.

## Retrieval and reuse

Issue #66. CC0 1.0 in each EML. Preserve original creator lists in XML; publication years come from the pinned DataCite DOI records. Source-key year is not a collection date. Release review pending. Original-byte SHA-256 checks are pinned in `input_sha256.json` and verified by the processor. Raw upstream text uses `-text` attributes to preserve checksums across checkouts.

- https://doi.org/10.18739/A2S17SV3G
- https://doi.org/10.18739/A2WS8HN8S
- https://doi.org/10.18739/A21J97948
