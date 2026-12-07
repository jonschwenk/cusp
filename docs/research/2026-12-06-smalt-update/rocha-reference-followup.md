# Rocha original monitoring archive — 7 December 2026 follow-up

The maintainer supplied `2008-2014ARF_ThawDepths.csv` after the older
[Rocha/Shaver EDI archive](https://doi.org/10.6073/pasta/93121fc86e6fbcf88de4a9350609aed6)
was identified. The earlier failed automated metadata request is no longer a
barrier to inspecting this measurement table. Its local SHA-256 is
`ed8fc1f430fffc12256a18246ebde6c2bba336731ce73e439e2c3edfd0a8e164`;
this is a recorded local checksum, not an independently verified provider hash.

The 73,972-byte table has **3,320 rows across42 dates**, from22June2008 to
1September2014. Columns are Date and thaw depths for Unburned, Moderate and
Severe categories. It has no point IDs or coordinates with which to crosswalk
the five disputed Mod/Sev1/SevN/Unb/UnbN transects.

The2013 visits are **21June,19July,4August,24August and2September**. There is no
11August2013 entry. This does not prove that a separate transect survey was not
conducted that day; the supplied monitoring table need not cover every campaign.
Its coverage ends in2014, so it cannot confirm the2018 date by itself.

Comparisons of the reported numerical depths across all42 dates found no
complete49/51-point value multiset or ordered vector for any of the five held
transects in the corresponding burn-severity column. Partial overlaps are
unsurprising for integer-valued depths and are not date estimates. The CSV does
not itself provide unit metadata or prove correspondence between the named burn
categories and every north/south transect; these limitations prevent treating a
nonmatch as proof of a different year.

**Outcome:** useful negative check, but the2013/2018 conflict remains unresolved.
No new dates, source observations, clearance changes or releases are justified
by this file alone. The253 point alternatives and five line-location means
remain withheld. A dated original table for these particular five transects,
or source-provider confirmation of their lineage/date, is still needed.

Reproduce using the source's `audit_rocha_reference.py --reference PATH_TO_CSV`.
The machine-readable `rocha_reference_comparison.json` records all dates, the
comparison assumptions and the strongest numerical overlaps, without turning
them into inferred survey dates. The original CSV remains in the maintainer's
Downloads folder and is not added as a new CUSP input.
