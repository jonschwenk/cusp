# SMALT update: bounded scientific review — 6 December 2026

**The supplied file is consistent with the current archive. The bounded update
supports 1,338 additional observations:320 new visits in2023–2024 and1,018
historical point/plot observations made usable by recovered dates.** A further
253 individually positioned Rocha records repeat the measurements behind five
existing coarse-location means and have conflicting dates; they are not253
independent additions.
This review checks scientific interpretation; the update's reproducible old/new
record comparison and complete output accounting are separate checks.

## File and primary evidence

The supplied CSV has **121,883,773 bytes**, matching NASA CMR's decimal-MB granule
size, **529,862 rows**, and **224,200 nonmissing numeric ALT values**, matching the
current provider summary. Its local SHA-256 is
`d35333c6499d34a866cdf8fd0c50431edec40fad7becc31093166bfbfa44a27f`.
NASA's subsequently fetched UMM granule record supplies this same SHA-256 and
121,883,773-byte size; the maintainer's download is verified against both.
The filename and version-2 label alone do not identify an archive snapshot.

Primary sources: [ORNL DAAC documentation](https://data.ornldaac.earthdata.nasa.gov/public/above/ABoVE_Soil_ThawMoisture/comp/ABoVE_Soil_ThawMoisture.pdf),
[Scientific Data paper](https://doi.org/10.1038/s41597-026-08314-9), and
[NASA CMR granule metadata](https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id=C3565295489-ORNL_CLOUD&page_size=20).
The inspected local text cache is
`D:/Research/cusp/catalog-search-benchmark/2026-12-06-smalt/`:
`current-guide.txt` lines93–121 define dates, coordinates and ALT;
`paper.txt` lines233–234 describe endpoint-based coordinate interpolation.

## New measurements and coordinates

All **970 numeric ALT rows explicitly dated 2023/2024** belong to Scotty Creek:

| Date | Site | Raw ALT rows | Individual coordinate/date points |
|---|---|---:|---:|
| 2023-09-23 | Burn | 240 | 80 |
| 2023-09-23 | Unburn | 237 | 79 |
| 2024-08-19 | Burn | 248 | 80 |
| 2024-08-19 | Unburn | 245 | 81 |
| Total | | 970 | 320 |

There are315 groups with three rows and five groups with five rows. **Every
group contains exactly one original `(plot, point)` identity and one distinct
ALT value.** Collapsing those rows preserves the original reading; it does not
average different probe depths or place independent points at a site centroid.
Depths span **39–234cm**, with no zero values. A numeric120 is not evidence of a
120cm probe limit: no source-defined censoring rule was established, and larger
reported measurements occur. Preserve exact visit dates and provider units.

The paper explicitly permits source interpolation between transect endpoints.
Such individual point reconstruction is compatible with CUSP's location rule;
it must not be described as independently surveyed GPS. The paper's broader
Douglas coverage through2024 is not proof of new Douglas ALT rows: none of the
supplied CSV's explicitly dated2023/2024 numeric ALT rows belongs to Douglas.

## Historical records made usable by date corrections

The parent comparison identifies2,913 previously undated raw ALT copies that
now have dates:2,473 AlaskaTundraFire rows and440 Eight Mile Lake rows. Independent
coordinate/identity checks give:

- **AlaskaTundraFire:914 located plot/date observations**, each containing exactly
  one native plot ID. There are757 groups with three labelled thaw replicates,
  eight with six, one with two, one with five and147 singles. The original
  [ORNL DAAC1919 field guide](https://data.ornldaac.earthdata.nasa.gov/public/above/Plot_Data_Noatak_Seward_AK/comp/Plot_Data_Noatak_Seward_AK.pdf)
  identifies the actual small plots as1m×1m or within2m diameter of a transect
  point, and defines the thaw-depth replicates and average for those plots/points
  (Table1 and Methods, “Data Collection”). Thus a local mean at the actual plot
  is supported; the region names NOAT/SEWP/NS are not the coordinate support.
- **Eight Mile Lake:104 individual points**,26 each across four sites, dated
  24August2022. Each coordinate/date group has one native `(plot, point)` ID and
  one distinct thaw depth; repeated rows copy that value. North/South transects
  have point labels0,5,…,60 and correspondingly distinct interpolated positions
  at approximately5m spacing. These are individual points, not site centroids.

These two cases differ: AlaskaTundraFire combines actual local replicate depths;
Eight Mile Lake removes repeated copies of the same point depth. Preserve that
distinction and the raw counts in provenance.

## Preserve guarded repairs and the bounded update

The [pre-update processor](https://github.com/jonschwenk/cusp/blob/694780c63e80487fb1e15c715c390968cd603bc2/data/Moore_et_al_2025/process_moore_et_al_2025.py#L382)
removes proven Jafarov copies before aggregation (57,294GPR/1,297probe rows) and
1,962Natali rows represented by their direct source. Keep these guarded rules.
Farmers Loop repairs require all14 original-workbook year vectors, native
station counts, zero-stripped label order, and coordinate anchors to agree.
Restoring a changed import sort is defensible only while those independent
checks continue to pass; merely relaxing expected counts is insufficient.

The established [5m GPR helper](https://github.com/jonschwenk/cusp/blob/694780c63e80487fb1e15c715c390968cd603bc2/cusp/data_utils.py#L56)
uses individually located picks within separate survey/date groups. Preserve
that documented representation and native counts. The970 new ALT rows are probe
measurements, so no new GPR aggregation is needed for that dated extension.

## Legacy caveats needing separate visibility

The old processor averages every same-site/coordinate/date group, ignoring
original plot/point identities in its grouping key. A restricted old-raw check
**requiring an actually parseable old date**, excluding Natali/Schaefer and the
known Farmers Loop repair cases, found297 groups with multiple native identities;
19 also contain different depths. These are review flags, **not297 demonstrated
invalid locations**: some Zhang
crosses have centimeter-labelled offsets within a small local footprint.

A clearer broad-support example is Rocha `Mod`,2013-08-11, at
68.95141278N,150.2115191W:102rows represent51 point IDs0,2,…,100 with depths43–90cm,
collapsed into one62.4314cm mean. A coordinate shared by a whole survey line
does not establish each constituent point location.

**All253 newly dated2018-08-26 Rocha point records exactly match the native point
IDs and depth vectors behind five such2013-08-11 means:** Mod51points,
Sev1 51, SevN49, Unb51 and UnbN51. In the2013 branch each point is copied twice
at one line coordinate; the2018 branch has one row at each distinct interpolated
position. This is strong duplicate-event evidence despite the conflicting dates,
not proof of two independent visits. The paper's Table1 lists Rocha campaigns
2013/2017/2022 rather than2018, so the source does not resolve the conflict here.

The parent implementation should preserve the old snapshot, explicitly withhold
the five line-location means under the coordinate rule, and preserve the253
point-specific records outside canonical input pending the date/retention
decision. The five old mean depths are62.43137255,57.64705882,49.10204082,
48.76470588 and50.60784314cm for Mod,Sev1,SevN,Unb and UnbN respectively. Other
approved historical observations should not be silently changed as part of this
bounded update.

The old processor also copies seasonal thaw depth into `pf_depth` and asserts
presence, although the paper explicitly warns that ALT means thaw at the visit,
not necessarily confirmed annual maximum (`paper.txt`60–63,429–440). Its header
claims state assignment is flagged, but the old output lacks an explicit
`quality_flag_pf_state_assumed` column. Describe this existing mapping honestly;
a wholesale semantic correction needs a separately documented decision.

## Checks and limitations

Independent streaming CSV checks established the counts, native identities,
identical repeated depths and date/site breakdown above. A same-date screen of
all1,338 eligible new points/plot means against64,450 non-Moore processed
observations with coordinates found **zero pairs within1km**. A separate old-raw
check found zero already-dated Moore rows matching the new records on normalized
team/site/plot/point, coordinates rounded to6decimals and depth to0.0001cm.
FireALT's raw contributor fields contain no Loboda/AlaskaTundraFire attribution;
its Rocha contributions are distinct from the1,338 eligible additions. These
checks do not prove absence of copies with wrong/approximate dates or changed
identifiers; original provider/event identity remains decisive. Do not
deduplicate independent visits by proximity.

The paper is CC BY4.0; that article license alone does not establish the CSV's
terms. Preserve ORNL/NASA's data-specific use/citation evidence and the existing
approval separately from approval of additional observations. No reuse condition
was used to veto processing. This review made no processor, source-data, issue
or clearance changes.
