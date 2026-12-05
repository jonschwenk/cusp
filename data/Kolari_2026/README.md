# Kolari_2026: completed ingestion review

Prepared **all20 original core events**, rather than treating1257 laboratory sections as independent permafrost observations:12 measured summer thaw depths,7 source-classified non-permafrost cores bounded at their observed penetration, and1 explicit winter permafrost classification with unknown thaw depth.

The seven non-permafrost labels are retained only for the observed core reach. One is explicitly a winter classification: HLG-1 was collected18March2025 by SIPRE, labelled no permafrost, with52cm penetration. That is the provider classification within the observed reach, not an observed unfrozen summer profile. Where summer box cores end at mineral soil, that ends the observation; it does not make the point worthless or establish absence deeper in mineral ground. LB/PB preserve this limit. These represent the provider's field classification, not an independent two-year temperature test.

**Example:** CF7 is explicitly labelled no permafrost and was cored to28cm. CUSP records no detection to28cm, leaving exact thaw/permafrost depths blank. It makes no claim about29cm or deeper. SKID1 explicitly says permafrost and winter collection with no thaw measurement: retain presence, but leave both exact depths and observation limit blank. Neither the March core depth nor seasonal freezing becomes a summer thaw boundary.

Actual collection dates, core positions and verbatim device/comment fields remain attached. WAP34A's original `Permaforst` typo is explicitly recognized with RC. Laboratory densities/carbon fractions are not transformed into permafrost measurements.

Original: [PANGAEA997772](https://doi.org/10.1594/PANGAEA.997772). The original export explicitly declares **CC BY4.0**. Reported for maintainer reuse decision.

## Reproduce and review

Release clearance: **approved**. Run `python data/Kolari_2026/process_kolari_2026.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.

## Maintainer decision — 5 December 2026

[Issue #67 approval](https://github.com/jonschwenk/cusp/issues/67#issuecomment-7443017713): Approve all obs for ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
