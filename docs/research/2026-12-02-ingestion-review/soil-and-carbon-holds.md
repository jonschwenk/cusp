# Soil and carbon candidates needing a maintainer decision

## Issue 55: Central Mongolia — hold collection-date linkage

The actual Table A1 has 54 profiles, including 22 explicit permafrost labels
and 32 non-detections. The paper caption explicitly equates profile depth with
permafrost-table depth for positive profiles. Degree/decimal-minute positions
are recoverable. These are promising field observations; they are not rejected
as out of scope.

The original article's fieldwork section describes two campaigns but gives no
collection year or per-profile dates. On 2 December the original article HTML
and complete supplementary ZIP were retrieved successfully (HTTP 200). The ZIP
contains `Table_S1.xlsx`, `data.xlsx`, `Figure_S1.pdf`, and a title page. The
actual `data.xlsx` is 307 rows by 63 columns; scanning all cells found no
collection dates, date headings, campaign dates or 2010s calendar-year strings.
Table S1 contains pedotransfer-function references, not sampling information.
Publication, reference and satellite-image dates do not date these profiles.

No canonical records are staged. Required review: recover a defensible
collection year/range tied to the profile inventory. The 32 negative labels
would then require profile-bottom/bedrock interpretation, not unrestricted
permafrost absence. Do not assign publication year 2021 to all profiles.

Originals:

- https://soil.copernicus.org/articles/7/563/2021/
- https://soil.copernicus.org/articles/7/563/2021/soil-7-563-2021-t01.xlsx
- https://soil.copernicus.org/articles/7/563/2021/soil-7-563-2021-supplement.zip

Article and table are CC BY 4.0. No author contact made.

## Issue 73: Cherskii larch understory — hold positions and reuse basis

The versioned repository at commit
`67fb5286f3e20d983f9a97723fe79b1b963b60f8` supplies the original workbook and
CSV. Workbook sheet `met` has 87 plot-date records, 15 plot IDs and 72 numeric
thaw depths. `met.flux.csv` repeats the paired measurements and their mean;
it must not become a second set of observations. Four resistivity-transect
files supply another 48 values each, without usable point dates/coordinates.

The paper locates its study in Y3/Y4 watersheds near Cherskii. Its
68°47′N, 161°20′E coordinate refers to the town context, not surveyed plot
positions. The pinned repository tree and measurement tables do not provide
a plot-ID-to-coordinate lookup. Inferring all plots at the town coordinate
would change the scientific support; digitizing a watershed map needs an
explicit geometry/uncertainty decision.

The Zenodo archive labels its software release `other-open`, without a specific
data redistribution license. The paper itself is CC BY and points to this
repository in Data Availability, but that is not by itself an explicit license
for every external measurement file. There is no known evidence of a
redistribution prohibition; the unresolved issue is the positive reuse basis.

No canonical records are staged. Needed review: acceptable plot location
support or a recovered original lookup, and a documented data reuse basis.
The extra 192 transect values also need dated geometry. FireALT's Loranty rows
around 69.47 N, 162.1 E are a different campaign, so author-name overlap is not
a basis to discard these records.

Originals:

- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0194014
- https://github.com/mloranty/lichen_pft/tree/v2.0
- https://zenodo.org/records/1146037

No author contact made; this is a review hold rather than an access failure.
