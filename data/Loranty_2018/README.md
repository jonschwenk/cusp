# Loranty_2018: completed ingestion review

Prepared **72 dated plot means** from 15 flux plots in one Y4 watershed larch stand near Cherskii. The two metal-rod readings on opposite plot sides are preserved; their published mean is checked to its reported precision (including one-decimal rounding). The workbook repeats these measurements and is not counted again. Fifteen rows have no measured depth.

The original paper's Figure1 and methods place the stand in Y4. [The companion watershed study cited there](https://doi.org/10.5194/bg-14-4279-2017), Table1, publishes 20 Y4 sample coordinates. `y4_published_sites.csv` transcribes those checked pairs; the processor uses their geographic envelope center as a **coarse watershed representative position**, with CS/CI/CF. This is neither the Cherskii town coordinate nor a reconstructed stand/plot GPS. A sample envelope is not a surveyed watershed boundary or an independently measured error bound. This deliberately coarse support is retained rather than discarding dated measurements because individual GPS are absent.

**Example:** plot1.1 on 1August2013 reports probes72.5 and89cm, whose mean is80.75cm; the archive reports80.8cm. CUSP keeps80.8cm with SS, retaining both original readings.

The four separate transect files contain another192 depths. They have distance and vegetation, but no dates. The paper says that survey was in mid-July; its calendar year is not explicitly linked to those files, unlike the clearly dated flux measurements. These192 remain in the audit with that specific temporal gap after inspecting repository files, methods, results and Figure3. No individual flux date is transferred to a different survey.

Originals: [measurement repository v2.0](https://github.com/mloranty/lichen_pft/tree/v2.0), [Zenodo record](https://doi.org/10.5281/zenodo.1146037), [field methods paper](https://doi.org/10.1371/journal.pone.0194014). Zenodo labels the software release **other-open** without a specific data license; the paper is CC BY and links the repository. This distinction is reported for the maintainer's decision and does not block processing. No upstream analysis software is copied.

## Reproduce and review

Release clearance: **needs_review**. Run `python data/Loranty_2018/process_loranty_2018.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.
