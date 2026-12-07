# SMALT / Moore archive update — issue94

**1,338 additional observations approved for ingestion; 20,278 observations in the
updated source.** This updates `Moore_et_al_2025` under its existing DOI and
source key. It does not ingest the synthesis a second time or create a release.
The updated source is `approved` under the [7 December2026 maintainer decision](https://github.com/jonschwenk/cusp/issues/94#issuecomment-7487418016):
“Approved ingestion holding back the253+5observations.” The253 conflicting-date
point records and five unsupported line averages remain excluded. Prior approval
is preserved separately in the protected18,945-row baseline snapshot.

| Accounting | Observations |
|---|---:|
| Previously approved |18,945|
| Historical observations preserved without scientific/flag changes |18,940|
| Historical survey-line means held for unsupported point locations |5|
| Newly usable AlaskaTundraFire local plot/point measurements |914|
| Newly usable Eight Mile Lake point measurements |104|
| New Scotty Creek2023/2024 observations |320|
| Conflicting Rocha point representations held, not appended |253|
| Current processed source |20,278|

## Verified input and references

The maintainer's downloaded CSV is **the correct current archive**. Its
121,883,773-byte size and SHA-256
`d35333c6499d34a866cdf8fd0c50431edec40fad7becc31093166bfbfa44a27f`
match the public NASA UMM granule record exactly. It has529,862 rows and224,200
numeric thaw depths. The older cached snapshot had528,703 rows and223,230 depths.
The unchanged filename and Version2 label alone are insufficient to distinguish
these snapshots. [Input manifest](input_manifest.json) and cached
[granule metadata](upstream_granules_umm_2026_12_06.json) record that verification.
The121.9MB CSV remains gitignored; obtain it through normal Earthdata access and
put it in this folder. A different hash fails before overwriting processed data.

Dataset: Moore et al. (2025), *ABoVE: Soil Moisture and Active Layer Thickness in
Alaska, USA and Canada,2005–2024*, Version2,
[ORNL DAAC DOI10.3334/ORNLDAAC/2369](https://doi.org/10.3334/ORNLDAAC/2369).
Accompanying paper: Moore et al. (2026), *In-situ soil moisture and active layer
thickness in Alaska and Northwestern Canada,2005–2024*, Scientific Data,
[DOI10.1038/s41597-026-08314-9](https://doi.org/10.1038/s41597-026-08314-9).
The source key retains2025; dataset and paper publication years are distinct.

## Coordinates

The1,338 additions have **1,178 coordinate pairs**. AlaskaTundraFire averages
are local probe replicates within a documented **1m² plot or2m-diameter point
footprint**, located by the source plot coordinate. These are not whole10×10m
plot or regional averages. Eight Mile Lake and Scotty Creek have individual
native transect-point identities and source-interpolated positions (CI flag).
The original [AlaskaTundraFire methods](https://data.ornldaac.earthdata.nasa.gov/public/above/Plot_Data_Noatak_Seward_AK/comp/Plot_Data_Noatak_Seward_AK.pdf)
and current SMALT methods support these location interpretations.

Five previous Rocha means instead locate entire survey lines. They fail the
individual-location rule and are preserved in
[deferred_legacy_location_means.csv](deferred_legacy_location_means.csv), outside
the normal processed-input pattern. Published archives are unchanged.

## Time coverage and interpretation

The additions span **22July2016–19August2024**:914 AlaskaTundraFire observations
from2016–2018,104 Eight Mile Lake observations on24August2022, and320 Scotty
Creek observations on23September2023 or19August2024. The1,018 older observations
were present in the old raw file but lacked usable dates; the current provider
supplies those dates. RC records the cleanup; these dates are not CUSP-invented
midpoints. No2023/2024 Douglas rows occur in the supplied file despite broader
paper coverage. All current source output spans2008–2024, a subset of the
archive's2005–2024 coverage.

New values are **seasonal thaw depths,13–234cm** (median49cm), with permafrost
presence inferred from the provider's field-thaw interpretation (PA). They are
not annual maxima or independently established persistent permafrost-front
depths: new `pf_depth` and `obs_limit` remain blank. Historical approved depth
mapping/flags are preserved, rather than silently reinterpreted.
Where the archive omits the instrument, new rows keep `unknown` with the
method-uncertainty flag (MU); no unreported instrument is invented.

Scotty Creek's970 raw ALT entries repeat identical measurements across moisture
rows: **320 native point/date events**, not970 independent probes. Eight Mile
Lake similarly supplies440 rows for104 unique point/date readings. AFT's2473
raw rows support914 located local plot/point means; actual means retain SS,
while merely copied identical depths do not acquire a summary flag. Native
plot/point IDs and original CSV data-row numbers remain in
[new_observation_audit.csv](new_observation_audit.csv). Row1 is the first data
row; its physical CSV line is2.

## Duplication and the Rocha hold

Existing source-specific guards remain unchanged:57,294 Jafarov GPR picks,
1,297 Jafarov probes and1,962 Natali copies are removed before aggregation.
The new archive sorts Farmers Loop plot labels lexically. Stable numeric
ordering restores the validated station sequence **before all14 independent
workbook-vector checks**,1,488 date repairs and1,917 coordinate restorations;
tie ordering and geometry anchors must still pass. The old5m GPR representation
is unchanged. The approved baseline is SHA-pinned; any unexplained historical
event/value change stops the update.

For the1,338 additions, a same-date screen against64,450 non-Moore observations
found no candidates within1km; an original-identity/coordinate/depth check found
no already-dated old Moore copies. Proximity alone was never used for deletion.

**Worked uncertainty example:** current Rocha Mod point0 reports **78cm** at an
individual coordinate on **26August2018**. The point-ID/depth vector exactly
matches the same measurements in a branch labelled **11August2013**, where51
points (each copied twice) had been averaged at one line reference coordinate
to62.4314cm. All253 point/depth pairs match across five sites. The current paper
lists Rocha campaigns2013/2017/2022, so it does not resolve that2013/2018 date
conflict. Appending both representations would double-count the underlying
measurements. The253 point records remain in
[deferred_rocha_date_conflicts.csv](deferred_rocha_date_conflicts.csv), pending
the correct event date and retention decision. They are not counted as additions.

## Reuse terms

NASA CMR's dataset-specific `UseConstraints` links the
[NASA Earth Science Data and Information Policy](https://science.nasa.gov/earth-science/earth-science-data/data-information-policy),
preserved in [collection metadata](upstream_collections_umm_2026_12_06.json).
ORNL supplies the dataset citation above. The article is CC BY4.0; that article
license is not asserted as the CSV license. Prior source approval remains
historical; the maintainer approved the documented updated subset on7December2026.
That approval does not create an upstream license. No reuse term was used to veto processing.

## Reproduction and review files

From the repository root with its Python environment:

```powershell
python data/Moore_et_al_2025/process_moore_et_al_2025.py
python data/Moore_et_al_2025/plot_update_review.py
python -m pytest -q tests/test_smalt_archive_update.py
```

With access to the old raw snapshot, reproduce the full-row comparison using
`audit_raw_snapshots.py --previous PATH_TO_OLD_CSV`. Its previous SHA-256 is
`9779507278d2c16c02502aed2abecfa4b61411f4a4fcd42ffe61b7a977ae9baa`.
The raw comparison distinguishes exact typed-row equality from ancillary field
changes; it does not mislabel every unmatched string as a new observation.

[Update summary and complete stage accounting](update_summary.json),
[validation statistics](validation_update_statistics.json),
[all new observations](validation_new_observations.csv), and
[exact map-location summaries](validation_update_plot_data.csv) accompany the
[validation map](validation_update_map.png). Colors summarize median thaw at a
location for display; all visits remain separate. The five old line means and
253 conflicting point representations are omitted from the eligible map.

## Potential blockers for ingestion

No blocker remains for the approved20,278-observation subset, including the1,338
additions. Resolve Rocha event dates before using the253 alternative point
representations. The five line averages cannot be retained as individually
located observations. Neither the CSV update nor these working withdrawals
changes any published v1.3/v1.4/latest export, creates a new source key, or
publishes a CUSP version.
