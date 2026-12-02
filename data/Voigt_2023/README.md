# Voigt_2023: ingestion review

Issue: 68. Release clearance: **needs_review**.

Voigt, Carolina; Sonnentag, Oliver; Virkkala, Anna-Maria; Bennett, Kathryn A; Marushchak, Maija E; Saarela, Taija; Wilcox, Evan James; Chevrier-Dion, Charles; Marquis, Charlotte (2023). Atmospheric methane consumption by upland soils - dataset 2: campaign-based manual chamber measurements. PANGAEA. https://doi.org/10.1594/PANGAEA.953119

## Source evidence and interpretation

Use numeric manual-campaign thaw depths only; blank depths are unknown. Preserve collar and landcover identifiers. Supplementary methods describe concurrent manual-campaign measurements but do not specify the thaw instrument: method unknown with MU. PA identifies permafrost state inferred from field thaw depth and site context.

Do not import automatic flux timestamps or summarize away repeat manual visits. No generic 100/120-cm cap threshold is imposed.

Retain 96 rows with identical flux/gas dates and 56 with only flux date. For 21 soil-gas-only rows use the sole supplied local field date, retain its association and flag DA/DS because the archive does not separately date the thaw probe.

Hold five Scotty Creek rows whose flux and gas dates differ by one day; the thaw-date linkage is unresolved. No choice between the two dates is silently made.

Preserve reported collar-level geographic coordinates; CS marks adjacent thaw measurements supported by collar coordinates. Repeated visits remain separate. Five distinct Havikpak lichen positions share native collar ID HPC_L1; preserve their distinct coordinates and replicate fields without collapsing them or guessing corrected collar IDs.

## Counts and limitations

173 retained records at 53 source coordinate pairs; 2018-08-31 to 2021-08-26. Numeric thaw depths 10.3–102.3 cm (median 41.7); 0 bounded non-detections.

These are seasonal campaign observations, not annual maxima; depth to frozen layer does not independently establish two-year thermal persistence.

Overlap compared with Wilcox, Errington, CALM/myThaw and all processed baseline sources by dated coordinate/value and native campaign identifiers. No proven copies removed; shared sites do not establish duplication. See overlap_review.csv.

## Reproduce and review

Run the processor in this folder, then from repository root:

```sh
python scripts/audit_source_overlap.py data/Voigt_2023
python scripts/plot_source_review.py data/Voigt_2023
```

![Validation map](validation_map.png)

[Exact plotted data](validation_plot_data.csv); [statistics](validation_statistics.json); [baseline overlap screen](overlap_review.csv); [same-day overlap candidates](overlap_date_candidates.csv). All repeated observations remain in the processed table. Maps show one point per original coordinate pair, colored by median for display only. Observation limits have a separate panel; no unmeasured permafrost depth is plotted.

## Retrieval and reuse

Issue #68. CC BY 4.0 explicitly stated in original export. Attribution is to the dataset creators, not just the paper author list. Review pending. Original-byte SHA-256 checks are pinned in `input_sha256.json` and verified by the processor. Raw upstream text uses `-text` attributes to preserve checksums across checkouts.

- https://doi.pangaea.de/10.1594/PANGAEA.953119?format=textfile
- https://static-content.springer.com/esm/art%3A10.1038%2Fs41558-023-01785-3/MediaObjects/41558_2023_1785_MOESM1_ESM.pdf
