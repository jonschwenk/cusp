# Palmtag 2022 pedons — issue 54

**270 individually located observations approved for ingestion:** 201 measured
permafrost boundaries, 33 presence bounds and 36 bounded non-detections. Of these,
69 also have separate seasonal thaw depths. All depths and bounds are cm. The
processor audits all 651 pedons and excludes 50 proven original Lena copies.

## Maintainer decision and dates

The [5 December decision](https://github.com/jonschwenk/cusp/issues/54#issuecomment-7443193798)
approves ingestion after further date recovery, excluding observations still
supported only by a year or year range. The output now has **206 day-level dates,
30 month-level dates and 34 within-year campaign ranges**. No year-only row
remains. Month/range midpoints retain full bounds and date-assigned/source-
approximate quality flags; they are not exact field visits.

Further searches recovered narrower bounds for 18 of the 19 formerly year-only
rows. The [original Herschel paper](https://doi.org/10.1029/2020GB006659) identifies
the Yukon Coast Expedition 2015. The [primary PANGAEA campaign catalog](https://www.pangaea.de/expeditions/bybasis/AWI%20Arctic%20Land%20Expedition)
dates that campaign to **15 July–23 August 2015**. Linking that explicit expedition
identity bounds the 17 Herschel rows with blank original dates; it does not reveal
their individual sampling days. For example, **HE-T1-5** now uses **3 August 2015**
as the full expedition midpoint, with the entire range preserved, rather than a
midpoint of the whole calendar year. Seventeen other Herschel rows retain their
reported day/month with the source-established 2015 campaign year.

The [Zackenberg 2012 annual report](https://zackenberg.dk/fileadmin/Resources/DMU/GEM/Zackenberg/Nye_Zac_files/ZERO_2013_19_Juni.pdf)
explicitly shows **ZK12-12** in Figure 6.12 (printed page 85), within the September
soil/permafrost campaign account. Its September 2012 midpoint is **15 September**,
with bounds 1–30 September and both date flags. **ZK12-5** remains held: the raw
date establishes 2012, but no individual crosswalk establishes its month. The
[contributor paper](https://doi.org/10.5194/tc-12-1735-2018) describes multiple
late-summer campaigns and cannot provide that missing precision. Two other
profiles still lack a usable collection-date linkage. See
`date_recovery_audit.csv` for all 19 reviewed year-only rows and
`source_evidence.json` for the search/evidence trail.

## Coordinates

Thirty otherwise usable observations remain coordinate-held: 14 Abisko T11/T12
profiles, one Herschel profile absent from the original pedon inventory, and 15
Tulemalu profiles sharing a study-area point. No area center is substituted.
Original [47-pedon Abisko data](https://doi.org/10.1594/PANGAEA.887418) do not supply
the missing T11/T12 positions. Source strings and decisions remain in the audit.

Thirty-eight retained Herschel positions link exact native pedon IDs to eleven
constructed subpedon coordinates representing one physical pit each. Their
centroid locates that pit, not the study area or eleven independent observations.
Eighty-five other retained positions use native UTM zones with datum uncertainty
flagged; two Aktru positions are degrees/minutes recodings.

## Measurement accounting and reuse

The 351 non-coordinate exclusions are 50 proven copies, 279 profiles without
usable permafrost state/boundary, 14 qualified boundaries, one conflicting state,
four nonpositive investigation limits, two missing collection-date linkages and
the one remaining year-only profile. These are separate from the 30 coordinate
holds. Seasonal frozen active layer and permafrost boundaries remain distinct.

The [Bolin archive](https://doi.org/10.17043/palmtag-2022-pedon-1) reports ODC-By;
the [Herschel contributor](https://doi.org/10.1594/PANGAEA.927861) reports CC BY 4.0;
the [compilation paper](https://doi.org/10.5194/essd-14-4095-2022) is CC BY 4.0.
These upstream terms are distinct from the maintainer's recorded approval of the
supported subset. Clearance is `approved`; the coordinate/date-held records are
not part of that output. Pinned original data bytes are unchanged.

Reproduce with `python data/Palmtag_2022/process_palmtag_2022.py`, then
`python scripts/plot_source_review.py data/Palmtag_2022`. The current validation
map, plotted data and statistics contain only the 270 eligible rows.
`pre_coordinate_rule_*` preserves historical outputs outside canonical inputs.
