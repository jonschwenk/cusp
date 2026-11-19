# Implementation plan for custom aggregation grids

Prepared 2026-11-17 against commit `1599bbf`.

## Implementation status on 2026-11-19

Implemented on `feature/custom-grid-aggregation`. The reporter supplied an
Arctic MPAS mesh with 13,896 valid polygons in EPSG:4326. Committed test inputs
contain four of those cells and five synthetic irregular cells in EPSG:3338,
about 5 KB per fixture. Fixture provenance is recorded in
`tests/fixtures/grids/README.md`.

The full reporter mesh and all 81,237 v1.3 observations completed in 16.1
seconds on this workstation. There were 57,226 retained observations in
2,911 aggregates and 24,011 recorded `outside_grid` exclusions. Aggregate QC
passed. A clean validation checkout passed 153 tests and 200 subtests, with
one expected Windows Bash-syntax skip. The complete local CI command sequence,
including canonical build, default aggregation, both QC commands, metadata
and README checks, and strict MkDocs, passed. The 30 m and 100 m CSV bundles
match their pre-refactor baselines byte for byte, with equal GeoPackage
content, manifest parameters, and summaries.

The following implementation choices resolve the open design details.

| Decision | Implemented behavior and reason |
| --- | --- |
| Boundary ties | Prefer a unique interior match, then choose the smallest normalized string cell ID on shared boundaries. This produces one deterministic membership per retained observation. |
| Overlapping interiors | Raise an error with observation and cell IDs for actual ambiguous matches. This makes overlapping support explicit. |
| Regional coverage | Write every uncovered observation once to exclusions with `outside_grid`. This supports grids covering a subset of CUSP. |
| Output identifiers | Use `cusp_agg_id` and `grid_id` for custom runs, with a separate default artifact stem. Existing generated-grid callers use the legacy schema and IDs. |
| Output coordinates | Use the observed member nearest the group's mean grid coordinates, with observation-ID tie breaking. This supplies a representative point on the assigned spatial support for concave and multipart cells. |
| Publishing | Stage files, take OS locks for the destination paths, and publish the manifest last. Copy an existing GeoPackage into staging to retain its other layers. |
| Library requirement | Require GeoPandas 1.0 or newer for its vector-layer inspection API. |

Windows Application Control still blocks the workstation's conda pandas
binary. Validation used the official pandas 2.2.3 wheel in the temporary
`runs/issue-49/runtime` directory through `PYTHONPATH`. The application code
uses the normal package entry points and dependencies.

## Outcome

Extend `python -m cusp.aggregate` to accept a user-supplied polygon layer with
cell identifiers and a coordinate reference system. Observations assigned to
the same cell then enter CUSP's existing calendar-year separation, temporal
linkage, field summaries, membership tracking, and quality-flag aggregation.
One aggregation workflow serves the generated square grid and supplied grids.

The initial implementation and tests can use a synthetic grid of irregular
polygons in EPSG:3338, Alaska Albers. CUSP observations enter in EPSG:4326 and
the current generated grid uses EPSG:3413, so this fixture exercises an actual
change of CRS. Add the reporter's dataset as an integration case when it arrives.

The issue discussion establishes that users want control over cell shape,
alignment, and projection while using CUSP's aggregation methods. The original
plan used a synthetic fixture while the example grid was pending. The
implementation status above records the subsequently supplied reporter mesh.

[Issue #49 and discussion](https://github.com/jonschwenk/cusp/issues/49)

## Existing implementation

| Area | Current behavior | Implementation consequence |
| --- | --- | --- |
| `cusp/aggregate.py`, `assign_spatial_cells` | Projects observations into EPSG:3413 and computes `floor(x / distance_m)` and `floor(y / distance_m)`. | Generated cells are implicit. A custom assignment function can supply polygon IDs. |
| `assign_temporal_groups` | Groups by `_cell_x`, `_cell_y`, and year, then starts a group when a consecutive date gap exceeds the threshold. | Parameterize the spatial grouping columns. |
| `aggregate_groups` | Uses the same spatial columns, year, and temporal group to calculate summaries. | Reuse this reducer for both assignment methods. |
| Output tables and writer | Use `cusp_30m_id`, `agg30m_` IDs, and `aggregated_30m` artifact names. | Give custom output an explicit schema and artifact stem. |
| `cusp/qc/aggregate.py` and `cusp/qc/cli.py` | Validate the exact existing schema and ID column. Membership checks verify parents and duplicate pairs. | Recognize the custom schema and validate single assignment and group sizes. |
| `cusp/features/io.py` | Automatically recognizes `cusp_obs_id` and `cusp_30m_id`. | Recognize the custom aggregate ID for subsequent point sampling. |

The existing summaries use mean `pf_observed`, median nonmissing `thaw_depth`
and `pf_depth`, maximum nonmissing `obs_limit`, latest member date, unique
source attribution, mixed-method labeling, and the union of quality flags.
Temporal linkage is single linkage within a calendar year. A chain of date
gaps can span longer than the linkage threshold.

## Input contract and interface

Add the following CLI options.

| Option | Behavior |
| --- | --- |
| `--grid PATH` | Read one polygon layer using GeoPandas. Initial documented formats are GeoPackage, GeoJSON, and Shapefile. A Shapefile input includes its companion files. |
| `--grid-layer NAME` | Select a layer in a multilayer container. Require a choice when a container has multiple candidate spatial layers. |
| `--grid-id-column COLUMN` | Select the stable cell identifier. Default to `grid_id`. |

Treat explicitly supplied `--grid` and `--distance-m` as mutually exclusive.
Apply the effective 30 m default to generated-grid runs. Validate options that
depend on `--grid` and explain conflicting or incomplete combinations before
writing output.

The Python entry point accepts a preloaded GeoDataFrame and an ID-column name
through keyword arguments. File reading belongs at the CLI boundary. Keep the
existing positional calling convention for generated-grid callers.

The selected layer must have a defined CRS, at least one feature, valid
nonempty Polygon or MultiPolygon geometry, and unique nonmissing cell IDs.
Normalize supported string and integer IDs to strings, preserve leading zeros
in string IDs, and reject collisions after normalization. Report offending
IDs for invalid features or duplicate identifiers. Repeated feature IDs can
be represented by a single MultiPolygon prepared by the caller.

Load only the identifier and geometry needed for assignment. Accept extra
source attributes without copying them into aggregate rows. Reproject the
observation points into the layer CRS, and report any transformation that
produces invalid or nonfinite coordinates.

The spatial operation follows the geometry as encoded in that CRS. Document
the handling required for geographic layers that cross the antimeridian or a
projection seam. Cover a conventional geographic layer in tests as well as
the primary projected fixture.

Proposed invocation after implementation.

```text
python -m cusp.aggregate \
  --input exports/latest/cusp_v1.3.csv \
  --grid my_grid.gpkg \
  --grid-layer cells \
  --grid-id-column basin_id \
  --data-dir runs/custom-grid \
  --temporal-link-days 31

python -m cusp.qc validate-aggregated \
  --input runs/custom-grid/aggregated_custom_grid.csv \
  --membership runs/custom-grid/aggregated_custom_grid_membership.csv
```

## Spatial assignment rules

Use the existing GeoPandas and Shapely dependencies. An indexed spatial join
with `covered_by` identifies candidate polygons, including boundaries. Resolve
multiple candidates by examining strict interior membership.

| Match | Action |
| --- | --- |
| One covering polygon | Assign its cell ID. |
| One strict interior match plus boundary matches | Assign the interior match. |
| Multiple covering polygons and zero interior matches | Choose the lexicographically smallest normalized cell ID and count the boundary tie in the manifest. |
| Multiple strict interior matches | Fail with observation IDs and candidate cell IDs so the overlap can be resolved. |
| Zero covering polygons | Record the observation once in the exclusions CSV with reason `outside_grid`. |

These rules assign each retained observation to exactly one cell. A point in
a polygon hole follows the same zero-match rule unless another supplied cell
covers it. Grid row order and spatial-index query order have no effect on the
chosen cell. Grids may cover a regional subset of CUSP, and unused cells
produce zero aggregate rows.

Evaluate ambiguity at observation locations. Test overlapping polygons with
an observation in their common interior. Spatial assignment validates the
geometry and actual memberships used by the run.

## Shared aggregation and output contract

Parameterize the spatial grouping columns in `assign_temporal_groups` and
`aggregate_groups`. Generated-grid calls use the existing coordinate-index
pair, and custom-grid calls use `grid_id`. Pass the selected columns through
`build_aggregation_tables` into the same temporal and reduction functions.
Keep source rows ordered by date and observation ID within each group so
floating-point reductions and group IDs are reproducible.

Define the custom aggregate columns in this order.

```text
cusp_agg_id, grid_id, year, date, lat, lon, pf_observed, thaw_depth,
pf_depth, obs_limit, method, quality_flags, aggregated_sources, n_grouped
```

Custom membership contains `cusp_agg_id` and `cusp_obs_id`. The aggregate table
provides the cell lookup. Custom QC flags contain `cusp_agg_id`, `flag`, and
`detail`. Reuse the existing exclusions columns, populate `year` and
`exclusion_reason`, and leave inapplicable temporal fields empty.

Build `cusp_agg_id` with an `agg_` prefix and a SHA-256 digest of an unambiguous
serialization of the normalized grid ID and sorted member observation IDs.
Use the existing digest length. Grid file ordering and source row ordering
must produce equal IDs and equal sorted output tables. Record the grid file
checksum separately for reproducibility.

For custom-grid output coordinates, select the observed member nearest the
mean member location in grid coordinates, breaking ties by `cusp_obs_id`.
Write that member's original WGS84 latitude and longitude. This gives each
group an observed representative point inside or on its assigned polygon,
including concave and multipart cells. Record the coordinate rule in the
manifest and explain its meaning for subsequent feature sampling.

The output GeoPackage contains the aggregate points in EPSG:4326. Users can
join the table to the supplied polygons by `grid_id`. Empty aggregate tables
and zero-coverage runs must retain their declared schemas and produce a
readable bundle.

Use `aggregated_custom_grid` as the default stem for custom CSVs, the
GeoPackage layer, and the manifest. Existing explicit path overrides continue
to take precedence. Declare both supported output schemas in one place and
import them into QC, including the existing exported schema constant used by
callers.

## Manifest and validation

For custom runs, record the aggregation mode, observation input path and
SHA-256, grid path, selected layer, ID column, complete CRS definition, grid
feature count, and checksums for all input grid files. Include Shapefile
companions in that record. Also record the temporal linkage threshold,
boundary and overlap rules, output coordinate rule, input count, retained
count, excluded count, boundary-tie count, aggregate count, and artifact
hashes. Use a custom-grid build scope and mode-appropriate artifact names.
Describe temporal linkage directly in the custom manifest.

The builder must establish the following accounting invariants before
publishing outputs.

- Each input `cusp_obs_id` appears exactly once in membership or exclusions.
- Membership and exclusions are disjoint.
- Each retained observation has exactly one grid ID.
- Summed `n_grouped` equals the membership row count.
- Each group's `n_grouped` equals its membership count.

Extend `validate-aggregated` to recognize the two supported schemas from their
columns and select the corresponding aggregate ID. Give unsupported schemas
a clear validation result. Parameterize shared checks and retain existing
public helper calling conventions. For custom output, require nonblank
`grid_id`, unique aggregate IDs, valid member parents, unique observation
membership across the whole table, and exact membership counts for every
aggregate. Return useful diagnostics for missing membership columns.

Add `cusp_agg_id` to feature-sampling ID detection and cover the existing
explicit ID override and ambiguous-column behavior. Citation extraction
already uses `aggregated_sources`; verify that it accepts the custom table.

Complete input validation and spatial assignment before output writing. Stage
the custom bundle in temporary files, verify its row accounting, and publish
its manifest last as the completion record. Exercise a failed write followed
by a retry. Readers can verify the committed bundle against its manifest
hashes. Runs writing the same artifact paths require exclusive ownership of
those paths during publication.

## Synthetic fixture and acceptance tests

Create the fixture in test code and write the vector input into a temporary
directory for CLI tests. Use EPSG:3338 coordinates near an Alaska location,
with explicitly specified local offsets. The grid includes an irregular
quadrilateral, a concave polygon, a polygon with a hole, and a MultiPolygon.
Give cells shared edges where useful. Include string IDs with leading zeros
and an integer-ID variant.

Create a small canonical-format observation table with stable IDs and known
memberships. Transform fixture point locations to WGS84 for the input CSV.
Place ordinary interior points well away from boundaries. Test exact edge
and vertex predicates in a common CRS so round-trip coordinate noise does
not determine those expected results. Use separate invalid-grid variants
for overlapping interiors and malformed inputs.

| Test | Required evidence |
| --- | --- |
| CRS conversion and irregular membership | Independently specified expected observation-to-cell mapping survives the full file-reading and CLI path. |
| Shape cases | Points in both MultiPolygon components join the same cell, and hole and concave-cutout points follow the expected exclusions. |
| Edges and overlaps | Shared edges and vertices use the documented tie rule, while multiple interior matches produce actionable errors. |
| Temporal linkage | Same-cell observations 31 days apart link, a 32-day gap splits, a chain can exceed 31 total days, and the year boundary splits. |
| Field summaries | A hand-computed mixed-source group verifies fractional presence, depth medians, maximum limit, latest date, mixed methods, and flag union. |
| Reproducibility | Shuffle observation and grid rows independently and compare IDs, representative coordinates, membership, exclusions, and sorted table content. |
| Representative point | A concave-cell case whose arithmetic mean lies outside the cell produces the documented observed member location. |
| Input failures | Missing CRS, invalid or empty geometry, nonpolygon geometry, empty layers, missing ID columns, blank or colliding IDs, invalid transformed points, and conflicting CLI options produce clear errors. |
| Empty results | A valid regional grid with zero matching observations writes a readable empty point layer and excludes every input row exactly once. |
| Bundle integration | Default and overridden paths, layer selection, grid sidecar hashes, manifest counts, QC, citation extraction, and feature-input loading work together. |
| Membership corruption | Duplicate observation assignment, missing parents, missing members, and incorrect `n_grouped` fail validation. |
| Retry | A simulated custom-bundle write failure followed by a rerun yields one complete bundle matching its manifest. |

Use the published v1.3 observation CSV for a default-mode regression before
and after the refactor. Compare sorted aggregate, membership, exclusion, and
flag tables, their IDs and column order, and the GeoPackage's CRS and feature
attributes. Compare semantic GeoPackage content because container metadata
can vary. Include an existing nondefault `--distance-m` run to cover that
entry point. Document baseline manifest behavior and compare its stable
fields separately from timestamps.

The earlier feasibility probe exercised 81,237 published v1.3 observations
against 69 synthetic diamond polygons through Shapely's spatial index in
about 0.08 seconds. That measurement covers spatial assignment. Measure the
full CLI run separately during implementation, recording polygon count,
vertex complexity, retained rows, and total time for the selected fixture.

## Implementation sequence

1. Capture default aggregation baselines from the published v1.3 input in a
   working runtime. Add the synthetic fixture and independently expected
   memberships to `tests/test_aggregate.py`.
2. Implement grid loading, option validation, geometry and identifier checks,
   and deterministic polygon assignment in `cusp/aggregate.py`.
3. Generalize the spatial grouping arguments in the shared temporal and
   reduction functions. Add custom IDs, representative points, exclusions,
   output schemas, artifact paths, and manifest metadata.
4. Extend aggregate QC and feature ID detection. Add the membership corruption
   and CLI integration tests, including readable empty output and write retry.
5. Update `docs/user/aggregation-guide.md` and `docs/user/cli-examples.md` with
   custom-grid preparation, the proposed CLI, matching rules, coordinate
   interpretation, and provenance. Add the new ID to the relevant feature
   sampling documentation.
6. Run the focused aggregation, QC, feature, citation, and documentation tests.
   Compare both generated-grid regressions, run custom output through QC, and
   build MkDocs strictly. Complete the repository CI checks in a clean feature
   checkout. Review the reporter's grid when available and add a minimal
   reproducible case if it exposes a missing behavior.

Expected affected files are `cusp/aggregate.py`, `cusp/qc/aggregate.py`,
`cusp/qc/cli.py`, `cusp/qc/__init__.py` if exports change,
`cusp/features/io.py`, the corresponding existing test modules, and the
aggregation and feature-sampling documentation.

The existing workstation environment previously failed importing pandas
because Windows Application Control blocked its compiled `hashtable`
component. Implementation verification needs a working CUSP environment or
Linux CI. The Shapely assignment probe completed successfully in that same
session. Budget approximately one to two development days for implementation,
tests, and documentation, with runtime repair and reporter-specific geometry
issues tracked separately from that estimate.

Completion requires a custom-grid CLI run that passes QC and row accounting,
deterministic output under row reordering, successful downstream input
loading, and equality of the generated-grid regression results. The reporter's
example provides an additional real-world check when supplied.
