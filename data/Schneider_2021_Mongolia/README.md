# Central Mongolia soil profiles — issue 55

Approved for ingestion (`approved`): all 54 profiles in the original
Table A1. There are 22 detections at 58–180 cm and 32 non-detections with observed
profile-bottom limits of 52–130 cm. These are field measurements, not soil-carbon
model output. Coordinates are the table's degrees/decimal minutes, converted to
decimal degrees. No existing CUSP source has observations within 5 km in the
baseline overlap screen; no records were removed as duplicates.

For example, **FOR_01** encountered permafrost at 165 cm. The table caption says
that a positive profile's depth is the permafrost-table depth, so CUSP stores
165 cm as the measured boundary. **STE_03** did not encounter permafrost before
bedrock at 90 cm. CUSP stores a non-detection with `obs_limit=90`, leaving both
detected-depth columns empty. This says nothing about ground below 90 cm.

The dates need special care. The original table omits collection dates. The
original authors' [EGU abstract](https://doi.org/10.5194/egusphere-egu2020-21125)
identifies the two field campaigns as 2017 and 2018. It describes the same
four-category soil-hydrology/regrowth study and laboratory work, with 57 profiles
before the final 54-profile selection. The
[companion paper, section 3.1 and Figure 2](https://doi.org/10.1002/esp.5116),
places that project's soil-pit fieldwork in July and August of those years.
Individual profile years could not be recovered from the article, complete
supplement, original conference abstract or poster, or companion methods.

Every row therefore preserves the inclusive uncertainty bounds **2017-07-01 to
2018-08-31**, possible campaign years `2017;2018`, and actual field season
`July;August`. The canonical date **2018-01-30** is the midpoint of that entire
range, an assigned date index flagged DA/DS. It is **not a January field visit**
and does not assign every profile to the 2018 campaign. For instance, FOR_01 was
measured in July/August of either 2017 or 2018; its exact year remains unknown.
Do not infer winter conditions, an annual maximum, or time-dependent covariates
from the assigned month. This uncertainty is visible in every all-fields row.

Original evidence:

- [Article and Table A1](https://doi.org/10.5194/soil-7-563-2021), Schneider,
  Klinge, Brodthuhn, Peplau and Sauer (2021), SOIL 7, 563–584.
- [Original table download](https://soil.copernicus.org/articles/7/563/2021/soil-7-563-2021-t01.xlsx).
  `table_a1.xlsx` is unchanged; `input_sha256.json` pins its bytes.
- `source_evidence.json` records the date linkage, exact primary-source links,
  and the distinction between evidence and inference.

The article/table state CC BY 4.0. This is a reuse fact for the maintainer's
decision; scientific staging does not constitute release approval.

Reproduce from the repository root:

```powershell
./runs/python.ps1 data/Schneider_2021_Mongolia/process_schneider_2021_mongolia.py
./runs/python.ps1 scripts/audit_source_overlap.py data/Schneider_2021_Mongolia
./runs/python.ps1 data/Schneider_2021_Mongolia/plot_review.py
./runs/python.ps1 -m unittest tests.test_schneider_2021_mongolia
```

`processing_audit.csv` accounts for every published profile.
`validation_statistics.json` contains counts and ranges.
`validation_map.png` shows support and measured depths/limits; the map's dates
are assigned indices as explained above. `validation_plot_data.csv` contains
every plotted value. Source-specific map code is `plot_review.py`; the figure
itself explicitly shows the actual field-season/date uncertainty.
`overlap_review.csv` and `overlap_date_candidates.csv` retain the baseline screen.

## Maintainer decision — 5 December 2026

[Issue #55 approval](https://github.com/jonschwenk/cusp/issues/55#issuecomment-7443161384): Midpoint index OK with appropriate flagging. Approved for ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
