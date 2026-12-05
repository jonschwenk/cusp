# Adding New Data To CUSP

## Processing and reuse are separate decisions

For authorized ingestion, complete the scientific extraction and stage usable
observations even when reuse terms are unclear or restrictive. Report the exact
terms and evidence; the maintainer makes the final reuse/release decision. Keep
new-source clearance at `needs_review`. Do not use a reuse question as a reason
to abandon processing, and do not repost a source report merely to stage its
factual observations. No release is implied by staging.

For every staged dataset, use the
[consistent ingestion issue review](ingestion-issue-review-template.md): a
supported-observation-count headline, then short sections for coordinates,
time coverage, duplication, interpretation/examples, reuse, validation and
files, and finally potential blockers. Apply the
[observation-location rule](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/agents/dataset-ingestion.md#observation-locations)
and make withheld records or assigned dates visible without requiring a reviewer
to inspect the processor.

Recoverable location, date, format and interpretation work belongs to the
ingestion task. Complete it and prepare defensible subsets rather than stopping
because a source is not already a clean table with exact GPS positions.

CUSP maintainers and invited collaborators use this workflow after a candidate
source has been reviewed through the
[data-intake process](../contributing/index.md). The CUSP team owns
the canonical processing decisions, quality flags, deduplication, validation,
and release integration.

## What To Add

For a new source called `Example_2026`, create:

```text
data/
  Example_2026/
    raw source files...
    process_example_2026.py
    processed_example_2026.csv
```

Use the source directory name as the canonical `source_key`.
Register that key by appending it to the `source` vocabulary in
`cusp/canonical_observation_schema.json`. This is an intentional registry
update, not a schema change.

## Step 1: Create The Process Script

The processing script must be lowercase and start with `process_`:

```text
data/Example_2026/process_example_2026.py
```

## Step 2: Add The Metadata As A Docstring

Add the metadata as a docstring at the top of the process script. Use the
template and field definitions in
[Process script header guidelines](process-script-header-guidelines.md).

If a source needs manual preprocessing, external downloads, a date assumption,
or source-specific deduplication, record that in the docstring. Duplication
notes should identify the compared source, the match fields and counts, which
source was retained, and whether any non-exact overlap remains.

## Step 3: Produce The Processed CSV

Your script should write:

```text
data/Example_2026/processed_example_2026.csv
```

The easiest path is to use the helpers in
[data_utils.py](https://github.com/jonschwenk/cusp/blob/main/cusp/data_utils.py)
where they fit, then finish with `data_utils.check_columns(df)` before
writing.

## Minimum Processed-Table Contract

The processed CSV must include these columns:

- `lon`
- `lat`
- `date`
- `source`
- `site_id`
- `pf_observed`
- `pf_depth`
- `thaw_depth`
- `obs_limit`

It should also include:

- `method`

The build currently fills a missing `method` column if necessary, but new
contributions should provide it directly whenever possible. If the observation
tool is truly unknown, set:

- `method = "unknown"`

Processors may also add observation-quality flags using boolean columns named
`quality_flag_<flag>`, where `<flag>` is listed in
`data/quality_flag_definitions.csv`. The build validates these names and writes
semicolon-delimited flag codes into the main-table `quality_flags` column.

The canonical 12-column table is frozen. Do not add source-specific columns to
it. Keep source-specific provenance in the processed and all-fields tables or
publish new release information as a sidecar. New source, method, or quality
flag codes may be appended to the machine-readable contract, but existing
codes and meanings must not be changed. A new quality flag must also be added
to `data/quality_flag_definitions.csv`.

Important expectations:

- `lat`, `lon` should be decimal degrees in `EPSG:4326`
- `date` should be `YYYY-MM-DD`
- `pf_observed` should be integer `0` or `1`
- `pf_depth`, `thaw_depth`, and `obs_limit` should be in centimeters
- `site_id` may be null if the source truly does not provide one
- a numeric detected thaw depth or permafrost depth should be represented as
  `pf_observed = 1`, regardless of the depth value
- `pf_observed = 0` should normally represent an explicit no-detection result
  and must have a positive `obs_limit`
- a visual presence/absence classification may leave `obs_limit` blank only
  when `quality_flag_visual_interpretation = True`; document why no
  point-specific observation limit exists
- absence rows should leave canonical `pf_depth` and `thaw_depth` blank; retain
  supporting source values in clearly named provenance columns

## Step 4: Resolve Source Interpretation

Your `process_<source>.py` script should handle source-specific interpretation
as clearly as possible, including:

- source-specific sentinel values
- unit conversion
- approximate or campaign-level dates
- method mapping to the CUSP vocabulary
- obvious within-source duplicates
- known cross-source overlap and the exact rule used to resolve it
- obvious invalid rows requiring source-specific interpretation or follow-up
  with source contacts
- row-level quality flags for approximate dates, bounded observations,
  interpolated coordinates, summary statistics, source quality flags, or other
  caveats defined in `data/quality_flag_definitions.csv`

Dense GPR picks should normally be aggregated with
`data_utils.aggregate_gpr_points()` at the CUSP default of 5 m. The grouping
columns must identify independent surveys, including observation date or thaw
year, so repeated measurements of the same footprint remain distinct. Any
different spacing must be justified in the process-script header.

Do not remove records solely because two surveys overlap in space. When a
synthesis contains identifiable copies of an original source, keep the
original-source rows and implement the filter inside the synthesis processor.
Record the compared sources, match fields, expected match counts, date handling,
and remaining uncertainty in both process-script headers.

If original provider files are available only by contacting authors but the
observations are downloadable in a published synthesis, use the accessible
synthesis after checking its measurement semantics, permissions, and overlap.
Author contact is not a prerequisite. Identify the synthesis and version actually
used, preserve provider identifiers and attribution, and keep native-source
records already in CUSP rather than adding their copies. Inaccessible finer-scale
or longer records can remain optional follow-ups; see the
[dataset-ingestion runbook](https://github.com/jonschwenk/cusp/blob/main/agents/dataset-ingestion.md).

## Step 5: Validate The Metadata

Check that the metadata docstring is parseable and complete:

```bash
python -m cusp.generate_process_script_metadata --check --strict data/Example_2026/process_example_2026.py
```

## Step 6: Run The Source Script

```bash
python data/Example_2026/process_example_2026.py
```

## Step 7: Rebuild And Validate CUSP

```bash
python -m cusp.build
python -m cusp.qc validate-observations
python -m cusp.aggregate
python -m cusp.qc validate-aggregated
```

## Step 8: Post Public Spatial Review

Before approving a new source, prepare maps and post a review package in the
source tracking issue. Include stable
public image embeds for a map of newly ingested locations and, when numeric
measurements are interpretable, maps or panels of active-layer or thaw depth
and permafrost depth. Label units and keep the measurement types distinct.

Show observation bounds and non-detections without implying a measured depth or
confirmed permafrost depth. Include observation limits and units when
available. Use a presence-only map when no numeric quantity can be interpreted.
Describe how repeated observations are shown. If points are aggregated, report
the grouping, statistic, and spatial or temporal scale.

Link the exact plotted data and map-generation code or workflow so the review
can be reproduced. Include units, observation counts, date coverage, omitted
records and reasons, and material caveats. Post the package in issue comments
with links reviewers can open without repository credentials.

Keep every dataset issue self-contained: include its assessment, supporting
evidence, processing decisions, validation statistics, exclusions and remaining
questions directly in that issue. Links to its data, code, maps and upstream
evidence are appropriate. Do not link batch indexes or unrelated candidates;
mention other sources only when relevant to this dataset's overlap review.

Use plain language: state the decision, useful observations, exclusions and
reasons, and next action. Explain necessary technical terms. Distinguish data
that cannot support an interpretation from processing that has not been finished.
A known drilling or probing limit can support a useful non-detection even when
an obstruction prevented going deeper. Assess locations under the ingestion
runbook's observation-location rule rather than treating a populated coordinate
field as sufficient evidence.

For a decision that is not straightforward, include a short worked example
from an actual source record in the issue. Give its ID/page/table, the reported
values and units, what they mean, and the proposed CUSP fields (including limits
and blanks). Explain assumptions in plain language. State whether the record is
staged, excluded or still awaiting work, and exactly what remains. Add a contrasting
example when needed to explain why similar records were treated differently.
See the [worked-example instructions](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/agents/dataset-ingestion.md#worked-examples-for-decisions-that-need-explanation).

The [Yukon review maps and rendering script](https://github.com/jonschwenk/cusp/tree/main/data/Yukon_Permafrost_Database#public-spatial-review)
provide an example. Derive the plotted quantities and repeat handling from the
new source's measurement semantics.

The maintainer must explicitly approve the scientific interpretation and
public release in the tracking issue before Zenodo staging or publication
begins. Keep the source at `release_clearance = "needs_review"` until that
review is complete, then record the decision using the
[source release-clearance guidelines](source-release-clearance-guidelines.md).

If your source changes the official dataset contents, that should usually be
treated as a new dataset version under
[Versioning and exports](../release/versioning-and-exports.md).

## Ingestion Checklist

- create `data/<Source_Key>/`
- append the source key to the machine-readable contract
- add `process_<source_key_lower>.py`
- add TOML metadata docstring
- write `processed_<source_key_lower>.csv`
- keep source-specific interpretation inside the process script
- validate metadata
- run the source script
- rebuild the working observation table
- run QA
- post reproducible maps and plot data in the public tracking issue
- obtain explicit scientific and release approval in that issue before Zenodo staging

Maintainers make final release-clearance decisions. See
[Source release clearance](source-release-clearance-guidelines.md) for the
maintainer review model.
