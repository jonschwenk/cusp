# Voigt_2023: completed ingestion review

Prepared **178 measured thaw-depth records** from manual field campaigns. The remaining21 rows have blank thaw depth and remain missing, not absences. Collar, land-cover and repeat-date identities are preserved; automatic chamber timestamps are not imported as additional thaw observations.

Five records have two supplied field dates one day apart. They no longer need to be discarded: use the earlier date as a representative index with DA/DS, preserving both possible endpoints and saying explicitly that the actual thaw-measurement day is not separately recorded. The21 soil-gas-only records likewise preserve their sole event date and assigned-date flags.

**Example:** if the flux and soil-gas dates differ by one day, a depth is retained once, with both dates in provenance. The representative date does not assert which campaign task measured thaw depth, and the discrepancy is not silently removed.

The source describes concurrent manual field campaigns but does not identify the thaw instrument, so method remains unknown with MU. Frozen-front state follows the site's thaw-depth context with PA; no annual maximum or exact persistent table depth is assigned. Five separate Havikpak positions sharing one collar label remain separate; no guessed collar renaming or coordinate collapse is applied.

Original: [PANGAEA953119](https://doi.org/10.1594/PANGAEA.953119). The original export declares **CC BY4.0**. Reported for maintainer reuse decision.

## Reproduce and review

Release clearance: **approved**. Run `python data/Voigt_2023/process_voigt_2023.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.

## Maintainer decision — 5 December 2026

[Issue #68 approval](https://github.com/jonschwenk/cusp/issues/68#issuecomment-7443011856): Approve all obs for ingestion. Best guess on event date OK.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
