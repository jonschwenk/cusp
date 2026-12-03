# Schuuring_2024: completed ingestion review

Prepared **557 seasonal frost-tube measurements from79 plots**, all numeric depths in the632-row original workbook. The remaining75 literal `-` values are missing readings, not permafrost absences. Dates are actual2021 field visits; no annual maxima or exact persistent permafrost-table depths are assigned.

The user-supplied original Supporting InformationS1 resolves the published grid locations. Native grids1/2 match the same paper labels and independently matching vertical ranges6.51/4.58m. Native5/6 do not have an individually verified crosswalk to paper3/4: native6 matches a2.24m vertical range, but native5's6.28m conflicts with paper4's5.01m. Do not force an individual identity from that evidence.

Both the paper and workbook cover four grids. The **two remaining published locations jointly support the remaining282 measurements**. Those rows use their shared midpoint as a coarse two-grid site location, retain both candidate coordinate strings, and leave individual `paper_grid` blank. This locates the observations at the documented site without inventing which grid each native ID represents. CS/CI/CF are explicit. The midpoint is not a measured plot GPS, and no survey-error bound is claimed.

**Example:** a numeric measurement in native grid5 keeps its measured date and depth. Its provenance says the location is jointly supported by paper grids3/4, rather than asserting that grid5 equals paper grid4. Missing `-` measurements never become zero or absence.

The source dictionary defines cm and the observers already corrected tube readings to ground surface. No second reference correction, undocumented bias adjustment or universal100cm cutoff is imposed. Tubes were installed100–140cm deep but per-tube limits are absent; no absence threshold is manufactured.

Originals: [author's usable workbook archive](https://doi.org/10.5281/zenodo.11402162), [NIRD deposit](https://doi.org/10.11582/2024.00092), [paper and corrected supplement positions](https://doi.org/10.1029/2023JG007880). The nominal NIRD NetCDF matches its provider checksum but has no usable thaw variable. The companion author's workbook supplies the measurements. NIRD declares **CC BY4.0**, and the author explicitly links these measurements to that deposit; bundled software GPL terms are separate. The downloaded original DOCX is pinned at SHA256194abd25c39e46a08d0e325db41eab120bca47aef974e54634ae86f76bf8acf2. Reuse evidence is reported for maintainer decision.

## Reproduce and review

Release clearance: **needs_review**. Run `python data/Schuuring_2024/process_schuuring_2024.py` from the repository root, then the shared `scripts/plot_source_review.py` and `scripts/audit_source_overlap.py` with this source directory. Raw input hashes are checked by the processor; all retained rows remain separate in the processed table.

[Complete row audit](processing_audit.csv) · [Validation statistics](validation_statistics.json) · [Exact plotted values](validation_plot_data.csv) · [Baseline overlap screen](overlap_review.csv) · [Same-day candidates](overlap_date_candidates.csv). Proximity alone is not a duplicate decision.

![Validation map](validation_map.png)

Shared-location points are representative support, not independent surveyed plot positions. Repeat observations are summarized only for map display; bounds and measured depths have separate panels. Final release and reuse decisions remain with the maintainer.
