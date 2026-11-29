# Errington2024 overlap review, 2026-11-29

Recommendation: retain the conservative 157-row subset without cross-source proximity filtering. The screen identifies nearby campaigns, but no demonstrated republished Errington observation. Leave clearance needs_review.

## Scope and reproducible method

Read agents/dataset-ingestion.md and the raw audit. Joined all 278 raw quadrats to 18 unique site/transesct coordinate rows (17 sites), with no unmatched keys. Conservative selection: 94 ice + 63 T1 mineral/CS = 157. Coordinates are transect/site support, not reconstructed quadrat positions.

Screened 65 data/*/processed*.csv files: 87,009 existing rows, of which 39 lacked valid finite lat/lon and could not enter the distance screen. Used Python standard-library csv/math/pathlib, double-precision spherical haversine, Earth radius 6371.0088 km, all valid existing rows against all 18 candidate transects. Distances in overlap_review.csv are km rounded to six decimals; threshold was applied to the unrounded value. Candidate coordinates were interpreted as geographic decimal degrees for this screening; datum/accuracy remain source QA concerns. No observation was dropped.

The CSV contains every existing-observation/candidate-transect pair at <=4 km (62 pairs), source paths and physical CSV line numbers, source/site/date/coordinates, and candidate-year counts. A transect may contain multiple quadrats; pair counts are not duplicate counts. Same-year means existing canonical date first four characters equals raw quadrat yr, not exact-date identity.

## Within 4 km

| Existing source | Existing rows | Transects | Transect-row pairs | Candidate retained rows exposed | Same-year existing rows | Same-year retained candidates | Same-year quadrat-row pairs | Minimum km |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Holloway_2019 | 2 | 1 | 2 | 9 | 1 | 3 | 3 | 1.203767 |
| Moore_et_al_2025 | 13 | 1 | 13 | 12 | 1 | 8 | 8 | 1.118659 |
| Pawley_2018 | 1 | 1 | 1 | 9 | 0 | 0 | 0 | 1.523285 |
| Smith_Burgess_2000 | 1 | 1 | 1 | 6 | 0 | 0 | 0 | 0.535934 |
| Smith_Burgess_2002 | 1 | 1 | 1 | 9 | 0 | 0 | 0 | 2.669868 |
| Talucci_2024 | 41 | 3 | 44 | 35 | 16 | 4 | 64 | 0.100459 |

Counts are per source and must not be summed as unique candidate quadrats across sources. Nearby sources concern only FS 02, FS 03, FS 04, WR 02, WR 05 (see CSV for actual transects).

## Closest pairs and provenance evidence

- FireALT/Talucci: closest FS 03 to kakisa_2014/kakiska_2014, 0.100459 km, existing years 2015/2016 versus candidate 2008/2018. WR 02 to camsell_unburn is 0.114966 km. Raw FireAltEstimatedRawData.csv attributes the Kakisa/Camsell observations to submitNm=Olefeldt and lastNm=Gibson. Different survey years establish distinct observations even at a reused landscape site.
- The nearest same-year FireALT pair is FS 03 to SS33-9, 0.127133 km, canonical 2018-09-19. Sixteen 2018 FireALT rows lie within 4 km, representing SS33-9, b1, and SS33-6. Raw SS33-9/SS33-6 entries identify Dieleman / Dieleman_Baltzer_Turetsky, not the Errington/Macdonald/Bhatti campaign. FireALT dates/depths are estimates or summaries; single-record rows often retain measured_date=2018-10-26, later than Errington late June to early September sampling. The b1 raw records separately identify submitNm=Holloway and lastNm=Holloway, with month/day=9/3 in 2018. Thus b1 overlaps the broad Errington sampling season, but has no matching quadrat identifier or demonstrated row identity. These provider/date distinctions support separate campaigns; they do not prove that all field sites are independent. Geographic precision and site reuse still warrant preserving overlap notes.
- Smith_Burgess_2000: FS 02 to Fort Simpson | FS #3, 0.535934 km, 1972-07-01 versus 2007/2017. Historical campaign, not a contemporaneous Errington copy.
- Moore_et_al_2025: closest FS 03 to SS3-29_Bourgeau-Chavez, 1.118659 km in 2012. The one same-year existing row is SS3-200_Bourgeau-Chavez, 2.192471 km, 2008-06-22. Its raw synthesis row identifies team_name=Bourgeau-Chavez, Michigan Tech Research Institute, observer=LBC_DT_NHF, survey_technique=Box, ALT=62.33333333 cm, unlike the Errington contiguous transition quadrats. A separate provider and site at >2 km support an independent campaign.
- Holloway_2019: FS 04 to site 41, 1.203767 km, historical 1962 and canonical 2018 observations. Header documents revisiting Brown 1962 sites in 2017-2018, not importing Errington quadrats. Its canonical 2018 date does not establish exact year identity because the source combines 2017/2018; treat the same-year screen as approximate.
- Pawley_2018: FS 04, 1.523285 km, 1961-09-01. Smith_Burgess_2002: FS 04 to Alberta | 41, 2.669868 km, 1962-07-01. Historical observations, no same-year match.
- Bonnaventure_Whati is not spatially close: nearest is WR 06 to PP129 at 240.048996 km. Its processor and bibliography document an independent August 2019 Whati campaign, described by Daly et al. 2022 and reused in Bonnaventure et al. 2026; it does not represent Errington 2007/2008/2017/2018 sampling. Fisher_2016 nearest is FS 03 to MB1, 205.945245 km, 2014. CALM nearest is WR 07 to CALM_C15A, 20.401365 km.

Errington Dryad metadata (runs/dataset-review-2026-11-24/errington_metadata.json) explicitly describes original sampling of contiguous vegetation quadrats in 2007/2008, revisited 2017/2018; no synthesis import is stated. Local source headers, data/cusp_sources.bib and data/source_duplication_notes.csv were checked. Scanning the two nearby synthesis raw files found zero Errington/Macdonald/Bhatti text mentions. These are local provenance checks, not independent verification of every provider genealogy or a full-paper review.

## Decision and limits

No proven exact or republished observations were identified; do not discard data based on 4 km proximity or same-year coincidence. Preserve distinct repeated campaigns, year precision and transect-level coordinate support. Potential shared landscape sites in FireALT are documented above. If future primary evidence links individual quadrats to provider observations, perform an explicit provider/site/date/depth identity match then. The 39 existing records without usable coordinates remain outside numerical screening. Source CRS/position accuracy and any quadrat-level offset reconstruction remain separate unresolved coordinate QA issues. This bounded review used local evidence only; no broad web research.
