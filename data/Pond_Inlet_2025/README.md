# Pond Inlet 2025 thaw-depth survey

Prepared for [CUSP issue #56](https://github.com/jonschwenk/cusp/issues/56).
The source is Kent, Trangmoe, and Murphy's Arctic Data Center dataset,
[Ecological Survey of Thaw Depth … near Mittimatalik (Pond Inlet), Nunavut](https://doi.org/10.18739/A2VM4304T).
The EML declares CC0 1.0. Raw ODS and EML files are pinned here; the processor
checks their provider MD5 and local SHA-256 hashes.

Run from the repository root:

```powershell
python data/Pond_Inlet_2025/process_pond_inlet_2025.py
python data/Pond_Inlet_2025/plot_ingestion_review.py
```

## Row accounting and representation

The ODS contains 40 attempted records. The processor retains 36 numeric thaw
depths (35–93 cm; median 69.5 cm; mean 68.46 cm) and records four NA probes in
`processing_audit.csv`. The EML says those NA values indicate gravel, rock, or
hard ground that was not believed to be the permafrost table, so they are not
encoded as detections or bounded absences.

The provider calls the numeric values thaw depth measured with an approximately
122 cm probe. CUSP stores the values in `thaw_depth`; `pf_depth` remains blank.
`pf_observed=1` is paired with the registered `pf_state_assumed` flag because
the source supplies no separate row-level state field. These are seasonal
measurements from 30 July–4 August 2025, not annual-maximum active-layer
thickness. CUSP uses 2025-08-02 as the range midpoint and flags the assigned,
approximate date.

The EML provides a tower coordinate (72.6695, -77.9981) and describes four
cardinal transects. Each numbered marker is a 10 m offset from the tower. The
processor uses WGS84 geodesics on true cardinal bearings and flags each
reconstructed coordinate as `coord_lookup_or_interpolated` and
`coord_source_flagged`. The tower coordinate is rounded, and individual GPS
positions are unavailable. Distinct marker positions are preserved; no
aggregation is applied.

The v1.4 source-folder screen found no CUSP processed observation within 5 km of
the reported tower. No cross-source records were removed.

The map uses all 36 retained rows, colored by measured seasonal thaw depth.
The exact plotted rows are in `review_plot_data.csv`; the full 40-row
accounting is in `processing_audit.csv`. `plot_ingestion_review.py`
recreates `pond_inlet_2025_review.png`.

Release clearance is `approved` for the staged subset.

## Maintainer decision — 5 December 2026

[Issue #56 approval](https://github.com/jonschwenk/cusp/issues/56#issuecomment-7443148175): Reconstructed coordinates method is ok here; best-guess or midpoint method for assigning dates (make sure to update the quality flags appropriately). Ingest.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
