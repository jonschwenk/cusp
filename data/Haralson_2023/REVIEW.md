# ASTAR 2022 field probe observations — issue 53

Recommendation: stage these 27 observations for scientific review. Clearance is
`needs_review`; no publication approval is implied.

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
The published PDF abstract and background both explicitly say 92 stations, so
the issue's initial 93-site discrepancy is resolved in favor of 92.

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

Exclude 65 stations: 51 blank refusal type, nine Unknown, two Rock, two Other,
and one Bedrock. These are not supported permafrost absences or thaw depths.
All 92 station decisions are retained in `processing_audit.csv`; all 151 raw
intervals remain in the unchanged archive.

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
plots all 27 source station observations once without further aggregation;
exact plot data and map code are included. No permafrost-depth map is possible
because no exact permafrost depths are assigned. The geographic scatter uses
no external basemap. Dense stations can visually overlap; all 27 rows are in
the exact plot CSV.

Shared registry additions needed: source vocabulary `Haralson_2023`, BibTeX key
`Haralson_2023` with the citation above, and source duplication note reflecting
the zero-match event-level screen. Global generated metadata/build/QC/tests are
the batch coordinator's responsibility after registry integration.
