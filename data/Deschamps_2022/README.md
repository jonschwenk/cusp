# Deschamps_2022: completed ingestion review

All **430 subplot-date thaw-depth means** from four experimental blocks on Bylot Island are prepared. These are summer visits in 2017–2019, with 2–4 steel-probe readings averaged by the original investigators. Treatment and grazing categories remain attached to each record.

The paper supplies the Qarlikturvik study-site coordinate (73°08′N,80°00′W), but no individual block GPS. That documented location is useful coarse support: all records share it and carry CS/CI/CF. Blocks were at least 500 m apart within a roughly 70 km² valley/upland study area. The map must not be interpreted as a precisely surveyed plot or a 30 m sample. No finite coordinate-error bound is invented.

**Example:** a date written `0017-07-…` with Year `17` is corrected to the same month/day in 2017, after checking the paper's explicit 2017–2019 measurement years. The original date and Year remain in the output; RC marks the repair. Means are retained once, with SS, rather than expanded into invented individual probes.

Originals: [Figshare v2](https://doi.org/10.6084/m9.figshare.21551970.v2), [methods paper, sections2.1/2.2/2.3.2](https://doi.org/10.1111/1365-2745.14037). The Figshare record explicitly declares **CC BY4.0**. Original creator names are preserved in the pinned metadata and source citation. This is reported for the maintainer's reuse decision.

## Reproduce and review

Release clearance: **needs_review**. Run `python data/Deschamps_2022/process_deschamps_2022.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.
