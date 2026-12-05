# DGGS_2025_NPRA: completed ingestion review

Prepared **23 source-classified permafrost presences**, one per original shot hole, after checking all23 original card photos. The full geodatabase contains26,124 holes and31,357 interval notes; those inventory counts are not permafrost-observation counts. Seventeen labelled intervals begin at zero; six begin20–65ft below ground. All retain their actual interval reach, without assigning an exact frozen-front depth.

**Example:** line63-75, hole13 says permafrost in0–15ft. Retain presence with an upper investigation bound of457.2cm, while both exact thaw and permafrost-table depth remain blank. Winter ground frozen from the surface does not establish summer thaw depth. The original hole177 card reads0–40ft, correcting the catalog's0–65ft; preserve both values and the correction. The formerly hard-to-read hole14 is legible in its full-resolution original.

Twenty cards supply month/day. The campaign year1975 is recovered from [NOAA's original1986 seismic catalog](https://repository.library.noaa.gov/view/noaa/13435/noaa_13435_DS1.pdf), printed p33: its table heading explicitly defines the final two line-number digits as the year. Combining line suffix75 with the photographed month/day yields20 complete dates. Three cards lacking month/day use a flagged July1 index within1975, with full-year bounds. No publication year is substituted for fieldwork.

For line63-75/hole39, the card labels permafrost to85ft but the following shale interval appears to start at75ft. The conservative presence bound85ft is usable; that inconsistency is preserved rather than asserting a sharp or unambiguous layer boundary.

Catalog WGS84 positions are preserved, with CF: the provider warns that pre-GPS positions may be wrong by hundreds of metres or more, with no measured error bound. The provider also warns that some cards may have been pre-filled and that interval descriptions vary in quality. These are low-detail historical driller interpretations, flagged PA, not independently verified thermal records. Photos, hashes, raw identifiers and both interval versions are traceable in `card_verification.csv`.

Original citation: Crawford,N.E.;Montayne,Simone;Stokes,T.B.;Hubbard,T.D.(2026), *Catalog of drill log cards and sample images from USGS seismic shothole sites in the National Petroleum Reserve–Alaska(1974–1981)*, DGGS RDF2025-18v2, [DOI10.14509/32137](https://doi.org/10.14509/32137). The key retains the report-series year2025; accessed v2 was published2026. The original ZIP is pinned. DGGS requests citation and identification of modifications and provides accuracy/liability limitations; report those facts for the maintainer's reuse decision.

Reproduce the full original selection with `python docs/research/2026-12-02-ingestion-review/engineering/audit_npra.py data/DGGS_2025_NPRA/catalog.zip --output /temporary/selected.csv`. Compare that factual selection to `catalog_permafrost_intervals.csv`; card corrections are a separate explicit step. Original photo URLs and hashes are retained instead of reposting large specimen photos.

## Reproduce and review

Release clearance: **approved**. Run `python data/DGGS_2025_NPRA/process_dggs_2025_npra.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.

## Maintainer decision — 5 December 2026

[Issue #52 approval](https://github.com/jonschwenk/cusp/issues/52#issuecomment-7443232282): Ingest the 23; assign dataset-partially-ingested.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
