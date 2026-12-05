# ASTAR 2022 field probe observations — issue 53

**29 observations approved for ingestion; 63 stations remain excluded.**
The maintainer's [5 December decision](https://github.com/jonschwenk/cusp/issues/53#issuecomment-7443212426)
requested another endpoint review before ingestion. That review recovered two
logged-ice presence bounds in addition to the original 27 probe depths.
Clearance is `approved`; no new CUSP version is created by this source update.

Original source: Haralson, M.D., Hubbard, T.D., Hoffman, H.A., and Montayne,
Simone (2023), DGGS RDF 2023-12, [DOI 10.14509/31010](https://doi.org/10.14509/31010).
Downloaded 2026-12-02:

- [Original ZIP](https://dggs.alaska.gov/webpubs/data/rdf2023_012_2022-astar-field-station-data.zip):
  SHA-256 `f50ac0909c4b907e2a293715e1a79c0de0d2cca3e5d35f6813edbc449c12b301`.
- [Methods PDF](https://dggs.alaska.gov/webpubs/dggs/rdf/text/rdf2023_012.pdf):
  SHA-256 `a47d89a82b6fc7873c3ae7c2885f9690bbbf275c79ceb2333e9eeb4133813427`.
- [Data-specific terms and metadata](https://dggs.alaska.gov/webpubs/metadata/RDF2023-12.faq.html).

## Observation accounting and interpretation

The archive actually contains Excel files despite the landing page's CSV/ASCII
wording. The field workbook contains 151 sediment-interval rows at 92 stations.
The field PDF abstract and background explicitly say 92 stations, agreeing with
its metadata and table. The companion sample report says 93; preserve that
cross-publication discrepancy without inventing another field record.

Retain one station-level probe measurement for each of 27 stations explicitly
classified `Frozen ground (ice)`. The dictionary defines `refusal_depth_cm` as
an ice-probe measurement independently of sediment sampling method. Its
`data_collection_method` column describes auger, pit, outcrop, or surface
sediment observations; mapping those labels into the probe instrument would
misrepresent this particular measurement. All retained CUSP methods are `tp`.

The 27 depths range from 19–112 cm (mean 42.2407407407 cm). Dates are exact local
field days from 28 July to 7 August 2022. Coordinates are native WGS84, latitude
70.64871707–71.19047417, longitude -157.96712877–-156.78510525. The provider
reports approximately 10 m horizontal error; CF and the original coordinates
are retained. All are station-level probe positions/means (CS).

The late-summer frozen endpoints are interpreted as seasonal thaw detections
with PA. `thaw_depth` holds the probe depth; `pf_depth` remains blank because
the data do not establish an exact persistent permafrost boundary. Nothing is
promoted to annual maximum active-layer thickness. The 17 auger stations follow
the published mean-of-three-probes protocol and carry SS; the remaining ten do
not receive an invented replicate count. Sediment intervals are provenance,
not additional probe observations. A deeper frozen interval in a nearby auger
is not used to overwrite the probe's reported mean.

### Additional endpoint recovery, 5 December 2026

The first pass used only the refusal fields and missed two informative auger
logs. We reviewed **all 151 interval descriptions**, station descriptions and
the **83 companion sample descriptions**, joining samples to original station
and interval IDs. Forty-four of the 65 formerly excluded stations have companion
samples. Both source dictionaries and methods were rechecked. The laboratory
descriptions were made after air drying: their wet/dry/moist terms and later
description dates cannot establish a field frozen endpoint.

- **22HAH001, 30 July 2022:** the 5–225 cm interval says ice is present, and
  225–250 cm is explicitly labelled Ice. This supports frozen presence by
  **225 cm**; it does not establish that 5 or 225 cm is the permafrost table.
- **22HAH002, 30 July 2022:** the 75–276 cm interval is sandy silt and ice.
  This supports frozen presence by **276 cm**, not an exact boundary at 75 cm.

Both use `pf_observed=1`, `obs_limit=225/276`, `method=aug`, upper-bound-presence
and assumed-permafrost-state flags, with **thaw_depth and pf_depth blank**. The
late-summer ice is direct field evidence; persistent permafrost is still an
explicit interpretation rather than a two-year temperature demonstration.
Original individual station coordinates and actual collection dates are retained.
These are not probe means and receive no summary-statistic flag or invented
replicate count. The original 27 probe observations are unchanged.

**63 stations remain excluded:** 49 blank refusal types, nine Unknown, two Rock,
two Other and one Bedrock. Rock resistance by itself is not explicit permafrost
absence. For example, **22HAH003** describes the 5–30 cm interval as unfrozen,
but does not establish permafrost absence through the whole 0–276 cm hole; a
continuous negative observation is not invented from one layer. Surface
sediment descriptions generally provide neither a frozen endpoint nor a
positive investigation limit. All 92 station decisions remain in
`processing_audit.csv`; all raw field intervals are unchanged.

[Endpoint recovery audit](endpoint_recovery_audit.json) records every formerly
excluded station, its complete field descriptions and any companion samples.
Reproduce with `python data/Haralson_2023/audit_endpoint_recovery.py`.
The provider's photo-browser links were also checked, but its interactive
endpoint was inaccessible to the web reader; no photograph interpretation is
claimed. The recovered observations rely on explicit tabulated field ice.

Additional original evidence retrieved on 5 December:

- [Companion sample ZIP](https://dggs.alaska.gov/webpubs/data/rdf2023_013_2022-astar-sample-descriptions.zip),
  SHA-256 `e95cec5974d846baabedc48bd9fcc340b6780c2313370e2c84e31326e767639b`.
- [Companion methods PDF](https://dggs.alaska.gov/webpubs/dggs/rdf/text/rdf2023_013.pdf),
  SHA-256 `541784d256c53ba92492b50550e5d4e212017784e540f86ea773240171634dbe`.

The companion report calls the campaign 93 stations, while the field report,
its metadata and actual field table agree on 92. This is a documented
cross-publication discrepancy, not evidence for a missing 93rd observation.

## Overlap, permission, and reproducibility

`audit_overlap.py` compares exact original station IDs anywhere in existing
processed rows and screens 2022 observations within 100 m using normalized
coordinate/date fields. At audit time it checked 70 processed files and 88,528
rows, including concurrent batch work: zero matching station IDs and zero
same-year nearby rows. No rows are removed by proximity. This diagnostic can
miss non-normalized columns; the source registry/bibliography also contains
no Haralson/31010/22ATG/22MDH/22TDH source identity. Older NPR–A drilling and
other years at nearby North Slope sites are distinct investigations.

DGGS explicitly permits reuse with source attribution, disclosure of
modifications, and no implication of State approval. CUSP's modifications are
station-level filtering, date conversion, semantic mapping, provenance fields,
quality flags, and CSV export. Those modifications are CUSP's; they have not
been approved by the State of Alaska. This is not a Creative Commons license.

Run the processor, overlap audit, then plot script from the repo root. The
processor pins input bytes and asserts station consistency, exact counts,
positive frozen depths, native station uniqueness and expected range. The map
plots all 29 source station observations once without further aggregation;
exact plot data and map code are included. No permafrost-depth map is possible
because no exact permafrost depths are assigned. The two presence bounds use
separate triangles and investigation-limit labels, outside the measured-thaw
color scale. The geographic scatter uses no external basemap. Dense stations
can visually overlap; all 29 rows are in the exact plot CSV.

The source is registered as `Haralson_2023`. Global generated metadata/build/QC
are the batch coordinator's responsibility. Focused tests protect the two new
bounds, the unchanged 27 probe interpretations and the 63 still-excluded stations.
