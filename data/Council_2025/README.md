# Council 2025 tower-footprint thaw-depth survey

Prepared for [CUSP issue #57](https://github.com/jonschwenk/cusp/issues/57).
The source is Kent, Trangmoe, Lynoe, Arndt, Natali, and collaborators'
[Arctic Data Center dataset](https://doi.org/10.18739/A2MW28H0H). Its EML
declares CC0 1.0. The original CSV and EML are pinned here; the processor checks
the EML's CSV MD5 and local SHA-256 hashes.

Run from the repository root:

```powershell
python data/Council_2025/process_council_2025.py
python data/Council_2025/plot_ingestion_review.py
```

## Row accounting and representation

All 40 raw values are numeric (19–34 cm; median 26 cm; mean 25.85 cm), with ten
measurements on each of the north, south, east, and west transects. The EML
dictionary defines them as thaw depth from soil surface to hard ground. Its
method says the probe was tested repeatedly to verify the endpoint was
non-penetrable ground rather than a talik or thin frozen ice layer. The
processor retains the provider's numeric thaw-depth interpretation and marks
`pf_state_assumed` because no independent row-level frozen-ground state is
given. There are no explicit non-detections or observation limits. The values
are June seasonal depths, not annual-maximum active-layer thickness.

The date is reported by the EML abstract and thaw-file description as June
24–30, 2025, so CUSP uses the range midpoint 2025-06-27 and flags both
`date_assigned` and `date_source_approximate`. The parent EML
`temporalCoverage` field says 2024; its title, abstract, child thaw-file name,
and child description all say 2025. This internal metadata conflict is
documented in the processor and retained in the source EML for review.

The EML gives the tower coordinate (64.8618, -163.7008), four cardinal transects,
and marker positions 10–100 m from the tower. The processor reconstructs
WGS84 positions along the cardinal bearings and flags them as
`coord_lookup_or_interpolated` and `coord_source_flagged`. Individual GPS
positions are not supplied.

The v1.4 source-folder screen found 220 historical observations within 5 km:
196 Moore_et_al_2025 observations (0.47–2.34 km), 22 CALM records (2.16 km),
and two NCSS_Lab_Data_Mart records (2.18–4.63 km). The nearest Moore records
are associated with the reused NGEE tower, and their available campaign dates
are 2013, 2017, and 2022. These are independent earlier measurements, not
copies of the June 2025 survey. No rows were removed by proximity.

The map displays all 40 points individually and colors them by measured
seasonal thaw depth. The exact plotted rows are in `review_plot_data.csv`;
the full input-to-output accounting is in `processing_audit.csv`.
`plot_ingestion_review.py` recreates `council_2025_review.png`.

The probe endpoint interpretation and 2024/2025 EML date conflict remain
visible limitations for maintainer review. Release clearance is `approved` for the staged subset.

The official DataCite DOI record gives publication year **2026**, preserved in
`upstream_DOI.json` and the bibliography. This is distinct from the June **2025**
field campaign and the erroneous **2024** EML temporal-coverage field. The source
key names the campaign; it does not supply the citation or measurement year.

## Maintainer decision — 5 December 2026

[Issue #57 approval](https://github.com/jonschwenk/cusp/issues/57#issuecomment-7443130307): Review to make sense of the 2024/2025 discrepancy, but assume 2025 if no additional evidence found. Ingest approved.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.

The follow-up fetched the provider's current EML again on 5 December 2026:
its SHA-256 still matches the pinned original
`48dfefeb0c8ba09e2c1012082b573bd03f8ef4bbdc47ca1491193428217f7630`.
The abstract distinguishes the tower's establishment in **2024** from this
ecological survey on **24–30 June 2025**; title, thaw filename and thaw-file
description also specify 2025. The range field alone says 2024. This supports
retaining 2025-06-27 as the representative date, with DA/DS flags and both the
campaign bounds and conflicting original metadata preserved. It does not
establish an exact measurement day.
