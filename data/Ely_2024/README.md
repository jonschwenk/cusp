# Ely_2024: completed ingestion review

Prepared **62 ground-measurement groups from78 leaf-sample rows**. Explicit co-located sample IDs identify repeated copies of one ground reading; these are grouped once per date. There are57 measured depths and5 bounded non-detections. Five rocky running-stream groups remain excluded because the notes leave frozen-ground versus shallow rocky-stream resistance/reference ambiguous; no binary ground state is invented from that ambiguity.

Four groups lack an individually surveyed member. They explicitly belong to Teller_M27, so they now use a shared representative position calculated from the median of surveyed sample locations labelled that same site. CS/CI/CF distinguish this fallback from sample GPS. No individual plant coordinate or finite point-error bound is asserted. Other groups retain their own sample GPS and reported precision.

**Example:** the source dictionary defines120 as **greater than120cm**, rather than an exact frozen front. CUSP keeps permafrost not encountered to120cm, with `obs_limit=120`, LB, and both exact depth fields blank. Three such bounds were previously held solely for missing individual GPS; they now retain the documented Teller_M27 site support.

Use covariate measurement dates, preserving separate GPS dates. These are2023 field visits, distinct from earlier Seward Peninsula campaigns; no proximity-only removal is made. Original source files and dictionaries remain pinned.

Original: [NGEE Arctic/ESS-DIVE dataset](https://doi.org/10.15485/2341585). Package metadata explicitly declares **CC BY4.0**. Reported for the maintainer's reuse decision.

## Reproduce and review

Release clearance: **needs_review**. Run `python data/Ely_2024/process_ely_2024.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.
