# CUSP Data Ingestion

Use this runbook to evaluate and process a selected source after ingestion is
authorized. Read the [repository guide](repo-overview.md) first. For finding new
candidates, use [Data Discovery](data-discovery.md); it owns the search vocabulary,
catalog strategy, candidate template and access-recovery procedure.

Use this document together with the repository's schema and maintainer
documentation. Source-specific scientific judgment must be explicit in code,
metadata and the final handoff. These defaults apply to new work; historical
processor conventions are not blanket authorization to repeat an assumption.

## Start here: one source, one reviewable contribution

1. Read the candidate issue and linked decisions; establish what is authorized
   and whether another contributor is already processing the source.
2. Audit the actual versioned files and measurement semantics. Decide whether
   there is a defensible usable subset before implementing a processor.
3. Write down field mappings, assumptions, exclusions and overlap rules. Resolve
   consequential ambiguities, or hold affected rows while processing the clear
   subset. Do not fill gaps merely to complete all rows.
4. Implement the source processor, citation and registry/metadata changes; run
   source-level checks, then integration validation when the ingestion is ready.
5. Deliver a PR or local handoff with row accounting, reproducibility evidence
   and review maps. Maintainer approval and a dataset release are later steps.

"Ready for review" means another person can reproduce the represented records
and understand every material assumption, exclusion and unresolved question.
It does not mean every raw row was used or that the source is approved. A
partial audit with a precise blocker is preferable to an invented complete
ingestion. If no rows can be represented honestly, document that outcome instead
of adding an empty processor or a new registered source.

## Roles and decision boundaries

The maintainer owns these decisions:

- whether a candidate is scientifically appropriate for CUSP;
- whether uncertain source semantics have been interpreted correctly;
- which record should be retained when overlap cannot be resolved objectively;
- whether reuse permissions are adequate; and
- whether a processed source is approved for a public release.

Do not force an ingestion merely because a candidate was proposed. A careful
recommendation that a source is out of scope, inaccessible, redundant, or too
ambiguous is a successful outcome.

New sources must initially use `release_clearance = "needs_review"`. An agent
may record `approved` only after explicit maintainer authorization, documenting
the decision separately from the evidence for reuse permission. Authorization
does not create an upstream license or extend a synthesis license to its inputs.

## Ways to start the workflow

### Discovery mode

Follow [Data Discovery](data-discovery.md) and
[`$cusp-dataset-search`](../.agents/skills/cusp-dataset-search/SKILL.md).
Discovery ends with a verified candidate record, overlap assessment and remaining
questions. It does not authorize processing or release. Carry the evidence record
into the source audit rather than restarting from an abstract.

### Candidate handoff mode

The maintainer can start a detailed review with a prompt like this:

```text
Follow agents/dataset-ingestion.md for this candidate.

Candidate URL or DOI:
Tracking issue, if any:
Why it may fit CUSP:
Known permission or access information:
Known overlap with existing sources:

Investigate it in detail. If it is suitable and no maintainer decision is
needed, ingest it end to end, including processing-level deduplication and
validation. Leave release clearance as needs_review.
```

The repository's dataset-candidate issue form at
[`../.github/ISSUE_TEMPLATE/dataset_candidate.yml`](../.github/ISSUE_TEMPLATE/dataset_candidate.yml)
can hold the same intake information.

## Phase 1: suitability review

Read the source landing page, paper, supplement, repository metadata, README,
data dictionary, and license or terms before writing a processor. Inspect the
actual downloadable files rather than relying only on an abstract.

Answer these questions in a candidate assessment:

1. Are these direct, geolocated near-surface permafrost observations rather
   than a modeled product, interpreted map, or context raster?
2. Can individual observations be tied to usable coordinates and a date or a
   defensible date representation?
3. Does the source report a CUSP-compatible observation, such as permafrost
   presence or absence, active-layer or thaw depth, frost-table or permafrost
   depth, or a related probe, pit, core, auger, borehole, or field-geophysical
   measurement?
4. Is the measurement basis clear enough to distinguish observed permafrost
   from an observation that simply did not reach permafrost?
5. For absence records, is a positive observation limit available, or is the
   record explicitly a visual interpretation that can be flagged as such?
6. Are units, coordinate reference system, missing-value codes, identifiers,
   and temporal fields documented or recoverable without guesswork?
7. Is there a stable citation and provenance trail?
8. Can CUSP legally redistribute the processed observations, or must release
   remain deferred while permission is clarified?
9. Is the dataset original, a synthesis, or a republished subset of data that
   CUSP may already contain?

Classify the result as one of:

- **Proceed:** in scope, sufficiently interpretable, and technically
  ingestible.
- **Proceed with documented limitations:** useful records can be represented
  honestly, but limitations or exclusions must be prominent.
- **Needs maintainer decision:** a scientific, permission, or overlap choice
  cannot be resolved from the source material.
- **Defer:** potentially useful, but files, metadata, permission, or source
  clarification are not yet available.
- **Out of scope:** fundamentally incompatible with CUSP's observational data
  model.

Do not begin a full implementation until the source reaches one of the two
proceed states, either directly or through a maintainer decision.

### Accessible syntheses and contact-only providers

Prefer original provider files when they are readily downloadable and offer
clearer provenance or detail. If the original files are available only by
contacting authors, but compatible observations are already downloadable in a
published synthesis, ingest the accessible synthesis after the usual scientific,
permission, and overlap checks. Author contact is not a prerequisite; CUSP does
not routinely chase every contributing provider for the same observations.

- Identify the synthesis and version actually used as the observation source.
  Preserve original provider/site identifiers and available provider references;
  never present the synthesis author as the original observer.
- Keep native-source observations already represented in CUSP, and filter their
  identifiable copies from the synthesis. This policy does not relax
  deduplication or allow conflicts, ambiguous zeros, or modeled values to pass.
- Cite the accessed synthesis and retain attribution to the underlying providers.
  Check its reuse terms without assuming they license separately downloaded
  original files.
- Treat inaccessible finer-scale records, earlier years, and later updates as
  optional follow-ups, not blockers to the accessible annual observations. Record
  what is already covered and what could genuinely add observations. Revisit
  contact-only records if a public archive appears or a provider offers them;
  do not require an author-contact campaign.

### Scientific interpretation defaults

Apply the current [canonical schema](../docs/user/data-schema.md) and registered
[quality flags](../data/quality_flag_definitions.csv). Validation checks the
representation; it cannot establish that a measurement really detected permafrost.

| Source evidence | Default and required documentation |
|---|---|
| Explicit detected thaw/permafrost depth | Map to the correct depth quantity and `pf_observed = 1`; verify units, surface reference, method and detection meaning first. There is no universal depth threshold that changes detection to absence. |
| Explicit non-detection to a measured limit | `pf_observed = 0`, positive `obs_limit`, blank canonical thaw/permafrost depths. This is a bounded no-detection. Apply registered flags as warranted. |
| No detection, but only a protocol or profile-bottom limit | Use only when the documented protocol or complete observed profile supports that limit. State the source-specific interpretation and apply the corresponding registered flags; never copy a maximum depth from unrelated records. |
| Rock/gravel refusal, uncompleted probe, blank field, unknown zero or sentinel | Not automatically a thaw boundary, absence, or zero depth. Preserve raw codes; exclude from canonical interpretation unless independent evidence supports a mapping. |
| Interval explicitly identified as permafrost | Distinguish an interval bound from an exact upper permafrost boundary. Use a supported bound/flag or presence-only representation; do not turn the interval top into an exact depth by convenience. A merely frozen layer still needs evidence distinguishing seasonal frost. |
| Seasonal frozen ground, winter negative temperatures or ice | Does not by itself demonstrate permafrost. Check season, material, persistence and source interpretation; distinguish water/snow ice and artificial freezing. |
| Ground-temperature series | Require a documented thermal interpretation with suitable duration, sampling coverage, gaps and sensor accuracy. A negative annual mean or isolated winter readings is insufficient to establish continuous permafrost over at least two consecutive years. State algorithm, evidence and TI flag; seek review for a new consequential rule. |
| Thaw-depth measurement versus annual maximum | Keep the measurement date and original quantity. Do not promote an instantaneous depth to annual maximum active-layer thickness. |
| Visual or mapped classification | Only the schema-supported VI interpretation can omit a point-specific limit for no-detection; report the interpretation and coordinate support. This exception does not apply to ambiguous instrument failures. |
| Missing or coarse field date | Recover the actual campaign/year/range first. Use only defensible documented representative dates with registered date flags. Retain original precision and fields; no default publication, laboratory or download date. |
| Site coordinates or reconstructed transect positions | Preserve supplied precision, CRS and native identifiers. Record spatial origin/orientation, reconstruction inputs, uncertainty and flags. Relative offsets alone cannot locate a probe. Site-level representation can be useful when documented, but a coordinate flag does not make an unsupported centroid adequate; seek review when admissibility is unresolved. |
| Missing units, depth reference, contradictory meanings | Resolve against original methods/dictionaries, document a defensible mapping, or hold/exclude the affected records with reasons. Do not guess from numeric magnitude alone. |

A registered assumption flag describes a defensible interpretation; it does not
license inventing missing evidence. Source-specific, consequential assumptions
that cannot be resolved from documentation need maintainer review. Keep valid
unambiguous records moving when they can be processed independently.

Preserve the reported quantity: fill `thaw_depth` or `pf_depth` according to its
definition, not both automatically. If source methods establish their
equivalence, document why both are populated. Keep censored expressions such as
`>100`, `<20` or an interval in raw/provenance fields; their endpoint is not an
exact measured boundary. Under the current contract, a confirmed presence row
with neither numeric depth requires `upper_bound_presence` (UB), including a
visual presence without depth. Preserve the actual supporting bounds and
interpretation; never invent a depth to satisfy that relationship. Check the
current schema validator as well as the flag descriptions for these dependencies.

### Retrieval and recovery

Use [access recovery](data-discovery.md#recover-access-before-calling-data-unavailable)
before classifying a known file as unavailable. Search literal filenames in
quotes and provider download routes; verify version, actual contents and supplied
checksums. Record failed routes separately from public accessibility. If access
still fails, explicitly flag the file in the issue and handoff for user review;
a user browser or existing download may succeed. Do not silently defer an entire
source or declare it contact-only from an agent's HTTP error. Apply the accessible
synthesis policy above when the original truly remains contact-only.

## Phase 2: source audit

Create a concrete inventory before transforming the data:

- downloaded files, archive version, checksums when useful, and retrieval date;
- sheets, tables, layers, and raw row counts;
- coordinate fields, CRS, precision, and known spatial uncertainty;
- date fields, precision, seasons, date ranges, and placeholder dates;
- source identifiers for sites, plots, transects, profiles, and observations;
- methods and what each measured depth physically represents;
- units and conversion rules;
- missing-value and sentinel codes;
- presence, absence, refusal, bedrock, water, and maximum-probe-depth semantics;
- duplicate-looking records and possible provenance from older datasets;
- fields that should be retained for traceability even if they are not part of
  the canonical release; and
- records that cannot be interpreted without an explicit assumption.

Preserve the raw source faithfully. Do not silently repair or overwrite source
files. If redistribution, file size, credentials, or download mechanics prevent
raw files from being committed, document the exact retrieval and manual steps
in the processor metadata.

Keep the original filename/version, retrieval URL and checksum for each input
used. If a raw archive is too large to include, retain permitted compact inputs
or a deterministic extraction/download procedure, with checksums that connect
the working inputs to the archive. Do not replace a source file with an edited
copy under its original name. Preserve a raw row/log identifier so the review
can trace retained and excluded records back to evidence. Decide what the unit
of observation is: interval rows, repeated station attributes and sensor
readings need not each represent an independent CUSP observation.

Before assigning a new source key, search the current source registry,
processed files, source metadata, citations, and duplication notes:

- [`../cusp/canonical_observation_schema.json`](../cusp/canonical_observation_schema.json)
- `data/source_metadata.csv` (generated when available; inspect source processors
  and schema source keys if it is absent in a clean checkout)
- [`../data/source_duplication_notes.csv`](../data/source_duplication_notes.csv)

## Phase 3: overlap and deduplication plan

Deduplication is part of scientific source processing, not a generic cleanup
step. Write down the overlap hypothesis and matching rules before dropping
rows.

### Distinguish different kinds of apparent duplication

- **Exact duplicate:** the same observation is repeated within a file or source.
- **Republished observation:** a synthesis or later product contains a copy of
  an observation from an original dataset.
- **Alternate representation:** the same site and campaign appears in two files
  with rounded coordinates, different column names, or different levels of
  detail.
- **Repeated measurement:** the same site was measured on another date, in
  another year, at another depth, or with another method. This is generally a
  distinct scientific observation.
- **Dense spatial sampling:** nearby points from a transect or geophysical
  survey may be intentionally correlated but are not duplicates.
- **Uncertain overlap:** records resemble one another but provenance or
  precision is insufficient to establish identity.

Never remove records solely because they are geographically close. Spatial
proximity can be evidence in a source-specific comparison, but it must be
combined with appropriate identifiers, dates, methods, values, contributor
information, or documented provenance.

The exact-duplicate handling in `cusp.build` is only a final safety net. It does
not replace source-level overlap analysis and must not be expanded into a broad
cross-source proximity filter.

If independently measured records become identical after date or coordinate
approximation, quantify that loss of distinguishability and inspect build
deletions. Use source-supported identifiers or a documented representation
review; do not alter measured values, invent coordinates/dates, or change the
canonical ID algorithm just to keep rows unique.

Use mutually exclusive disposition categories for accounting (for example,
retained, known duplicate, uninterpretable, missing essential metadata, held for
review). If one row has several problems, assign one primary disposition and
preserve secondary reasons. Report counts before and after any one-to-many
extraction or many-to-one aggregation separately; raw rows need not equal final
observations. Do not count interval rows as independent observations just to
balance a ledger.

### Build an auditable comparison

1. Identify likely parent or overlapping CUSP sources from the candidate's
   citations, contributor names, site identifiers, coordinates, dates, and
   descriptions.
2. Compare raw or processed records using the strongest available combination
   of source IDs, site or transect IDs, contributor, date or year, coordinates
   with a justified tolerance, method, and measured value.
3. Inspect matched and unmatched samples manually. Quantify how sensitive the
   result is to rounding or date precision when those matter.
4. Establish a retention rule. Normally prefer the original direct source over
   a synthesis, or the representation with clearer provenance, native
   coordinates, dates, methods, and observation limits. Ask the maintainer when
   neither representation is clearly preferable. An unavailable original file
   does not prevent using an accessible synthesis under the policy above.
5. Remove only rows supported by the documented rule. Retain uncertain records
   with an appropriate limitation or quality flag unless the maintainer decides
   otherwise.
6. Add expected-count assertions or equivalent tests so a changed upstream
   file fails loudly instead of silently changing the deduplication result.
7. Record the compared source, matching fields and tolerances, number removed,
   retained representation, assumptions, and unresolved overlap in the process
   script metadata and source duplication notes as appropriate.

For useful local patterns, inspect the current implementations in:

- [`../data/Talucci_2024/process_talucci_2024.py`](../data/Talucci_2024/process_talucci_2024.py)
- [`../data/Ruess_2025/process_ruess_2025.py`](../data/Ruess_2025/process_ruess_2025.py)
- [`../data/Pastick/process_pastick.py`](../data/Pastick/process_pastick.py)
- [`../data/Moore_et_al_2025/process_moore_et_al_2025.py`](../data/Moore_et_al_2025/process_moore_et_al_2025.py)

These are examples, not universal matching rules. Re-derive tolerances and
retention logic from each candidate's provenance and measurement design.

For dense GPR or similar surveys, consider
`data_utils.aggregate_gpr_points()` using a scientifically justified grouping
and distance. Keep independent survey dates, years, transects, and methods in
separate groups. Resolve known republished observations before spatial
aggregation whenever the raw provenance permits it.

## Phase 4: implementation

Follow the current conventions in
[`../docs/maintainers/adding-data.md`](../docs/maintainers/adding-data.md) and
read nearby processors before creating files. A typical source directory is:

```text
data/Example_2026/
  raw files or documented retrieval inputs
  process_example_2026.py
  processed_example_2026.csv
```

### Processor requirements

- Make processing deterministic and rerunnable from the documented inputs.
- Prefer structured readers and explicit transformations over ad hoc text
  manipulation.
- Keep source-specific logic in the source processor rather than adding special
  cases to the global build.
- Preserve useful raw identifiers and provenance fields in the processed
  all-fields output.
- Convert coordinates to WGS84 longitude and latitude (`EPSG:4326`).
- Verify axis order, hemisphere, CRS transformation and plausible placement
  within the documented campaign footprint, not just global numeric ranges.
- Normalize dates to `YYYY-MM-DD` while documenting reduced precision or
  imputation.
- Normalize depths and observation limits to centimeters.
- Represent unknown values as nulls, not undocumented numeric sentinels.
- Populate at least `lon`, `lat`, `date`, `source`, `site_id`, `pf_observed`,
  `pf_depth`, `thaw_depth`, and `obs_limit`; include a registered `method` (`unknown` if genuinely undocumented).
- Set `pf_observed = 1` when a numeric thaw or permafrost depth demonstrates a
  detection. Verify detection semantics first; a numeric profile bottom or refusal
  depth is not automatically a detected thaw or permafrost depth.
- Use `pf_observed = 0` only for an explicit non-detection with a positive
  `obs_limit`, except for supported visual interpretations marked with
  `quality_flag_visual_interpretation = True`.
- Leave canonical depth fields blank for absence records.
- Name quality flags `quality_flag_<flag>` and use definitions registered in
  [`../data/quality_flag_definitions.csv`](../data/quality_flag_definitions.csv).
- Add the source key and controlled vocabulary additions to
  [`../cusp/canonical_observation_schema.json`](../cusp/canonical_observation_schema.json)
  only when needed. Registry changes should be additive and narrowly scoped.

Choose the source directory name as the exact registered source key. Add the
data citation to `data/cusp_sources.bib` using that key as its BibTeX entry key;
the generated source-reference crosswalk joins on this identity. Cite the data
version actually used and preserve underlying-provider attribution for
syntheses. Regenerate `data/cusp_sources_bibtex.csv` through the build rather
than editing it. Inspect the resulting citation/crosswalk, not just the header's
DOI string. Record investigated overlap in both affected process headers and in
duplication notes where appropriate.

The [adding-data guide](../docs/maintainers/adding-data.md) recommends
`data_utils.check_columns(df)`, but that helper prints diagnostics and does not
raise on all problems. It is not a validator. Use explicit assertions for your
mapping/accounting rules and run the build and QC checks below. In particular,
verify the expected row-level flags and trace several retained and excluded
rows back to the raw evidence. A successful CSV write proves neither semantics
nor schema validity.

Do not discard a record just to make validation pass. Either represent it
honestly with a documented flag or limitation, or exclude it for a clear,
reported reason.

### Process metadata

Use the repository's TOML process-script header format described in
[`../docs/maintainers/process-script-header-guidelines.md`](../docs/maintainers/process-script-header-guidelines.md).
At minimum, make these topics explicit:

- metadata schema version and source key;
- `release_clearance = "needs_review"`;
- permission basis and evidence known so far;
- original author and last substantive update;
- source dataset citation and stable URL;
- processing assumptions;
- temporal and spatial handling;
- manual steps and external dependencies;
- known limitations; and
- all overlap and deduplication decisions.

Follow
[`../docs/maintainers/source-release-clearance-guidelines.md`](../docs/maintainers/source-release-clearance-guidelines.md)
for permission terminology. Do not manually edit generated
`PROCESS_SCRIPT_METADATA.csv` content.

### Tests and safeguards

For a nontrivial interpretation or overlap rule, add a focused test or a small
fixture when practical. At minimum, the processor should assert important row
counts and deduplication counts, along with invariants whose failure would
indicate that the upstream data changed.

Useful invariants include:

- within each processing stage, input records equal retained plus held/excluded
  records by primary reason; separately account for extraction and aggregation;
- expected overlap matches are stable;
- no invalid coordinates or impossible depths remain;
- presence and absence semantics satisfy the canonical rules; and
- independent repeat observations were not collapsed.

## Phase 5: validation

Run the source processor and inspect both summary counts and representative
rows. Do not rely only on a successful exit code. Check coordinate ranges,
dates, depth units, null patterns, methods, state or region labels, source IDs,
quality flags, and raw-to-processed accounting.

Use the checkout's Python environment; setup is in the repository guide. Check
metadata and the processor first, before a full build:

```text
python -m cusp.generate_process_script_metadata --check --strict data/Example_2026/process_example_2026.py
python data/Example_2026/process_example_2026.py
```

Replace `Example_2026` with the actual source and filename. The targeted
metadata check validates that script without writing a partial metadata summary.
Do not run a targeted metadata generation into the default
`PROCESS_SCRIPT_METADATA.csv`: it would replace the complete inventory with
only your targeted scripts.

For a ready implementation, regenerate the complete metadata inventory and run
integration checks from the repository root in an isolated checkout:

```text
python -m cusp.generate_process_script_metadata --strict
python -m cusp.generate_process_script_metadata --check --strict
python -m cusp.build
python -m cusp.qc validate-observations --input data/cusp_observations.csv
python -m cusp.aggregate
python -m cusp.qc validate-aggregated --input data/aggregated_30m.csv --membership data/aggregated_30m_membership.csv
python -m pytest -q
python -m cusp.readme_tracker --check
python -m mkdocs build --strict
git diff --check
```

The build reads processed files; it does not rerun every source processor or
redownload every source. It creates ignored local observation products and can
update the tracked derived bibliography. Aggregation creates its own bundle.
Generate these before tests that depend on them. Inspect changed tracked
metadata and bibliography, and verify no unrelated source rows were changed.
Keep new data at `needs_review`: a successful local build is not approval to
export, upload or release it. Do not bump the version or change published-release
README counts to make an unreleased contribution appear published.

For an audit or partial implementation, run only the checks meaningful at that
stage and state which integration checks remain. Native geospatial dependencies
or a missing interpreter can block execution; preserve code/evidence and report
the precise environment failure rather than relaxing scientific assertions or
claiming unrun tests passed. The repository CI workflow is a reproducible
integration reference, not a requirement to rebuild the full dataset at every
research step.

## Phase 6: public spatial review

Before maintainer approval, prepare a reproducible mapping package for the
source tracking issue. When public issue updates are authorized, post the maps
and review details in
issue comments so maintainers and the public can inspect the newly ingested
observations. Otherwise prepare the complete review package for posting approval;
do not treat this runbook alone as authorization to publish comments.

- Include a map of the newly ingested geographic positions. Where the source
  has interpretable numeric values, include maps or panels for active-layer or
  thaw depth and permafrost depth. Keep those measurement types distinct and
  label their units.
- Show bounded observations and non-detections in a way that does not imply a
  measured depth or confirmed permafrost depth. State the observation limit
  and its units when available. Use a presence-only map when no numeric
  quantity can be interpreted.
- Describe how repeated observations are displayed. If points are aggregated,
  state the grouping, statistic, and spatial or temporal scale, and link the
  unaggregated observation data when available.
- Make the plotted data reproducible and reviewable. Include or link the exact
  plot data and the map-generation code or workflow, with units, observation
  counts, date coverage, and material caveats. Report records omitted from a
  map and why.
- Embed the rendered maps using stable public image links in the issue
  comments. Ensure the images remain accessible to reviewers without repository
  credentials.

The Yukon review script and checked maps provide a source-specific example at
[`data/Yukon_Permafrost_Database/plot_ingestion_review.py`](../data/Yukon_Permafrost_Database/plot_ingestion_review.py).
Derive the plotted quantities and repeat handling from each source's semantics.

Keep clearance at `needs_review` while the issue review is open. A maintainer
must explicitly approve both the scientific interpretation and public release
in the tracking issue before any Zenodo staging or publication begins. Record
the resulting clearance decision according to the
[`source-release clearance guidelines`](../docs/maintainers/source-release-clearance-guidelines.md).

Review the final diff and generated artifacts. Expected source, schema,
metadata, documentation, and aggregate changes are acceptable. Investigate
unrelated changes rather than reverting user work. Do not publish a release or
change source clearance unless explicitly asked.

## Phase 7: reviewer-facing issue record and handoff

The source tracking issue is the durable scientific review record. The human
reviewer may know CUSP but know nothing about this dataset, its terminology,
your chat, or the work another agent has done. Write for that reader regardless
of which model, vendor or tools performed the investigation. The PR contains
the implementation; the issue should explain whether it is worth accepting,
what still needs work, and what the reviewer must decide.

### Write for a reviewer arriving without context

- Start with a brief recommendation and current state: investigate further,
  ready to review a specified subset, defer pending named evidence, or recommend
  leaving this source out. Distinguish an agent recommendation from a recorded
  maintainer decision. Say whether work is only audited, processed locally,
  submitted in a PR, merged, or actually released; these are different states.
  Keep the opening to a few plain sentences. "Audit only; not yet added to CUSP"
  is enough stage context there; list build/QC/test details later. Prefer
  "Are these approximate locations adequate?" to "Determine spatial admissibility."
- Introduce what was collected, where/when, why it may help CUSP, and what the
  measurements mean. Use calm, direct language and short paragraphs. Explain
  unfamiliar terms and acronyms on first use; do not assume technical shorthand
  such as NR, OA, UB, censoring, or a source key explains the scientific result.
  Do not make the reader open a paper merely to understand the recommendation.
- Put **critical decisions and blockers near the top**, outside collapsed
  details. For each consequential choice, state the unresolved fact, reasonable
  options, your recommendation and evidence, and what each choice changes in
  usable records or scientific meaning. State what additional work could resolve
  it and what will remain held in the meantime. If no decision is needed yet,
  say so; do not manufacture a choice for the reviewer.
- Separate **source evidence**, **agent interpretation**, **unknowns**, and
  **maintainer-approved decisions**. A quality flag, passing test or confident
  narrative is not evidence of field truth. Express uncertainty as a concrete
  missing fact or conflict, not an unsupported confidence percentage.
- Explain retained, held, excluded and copied records in ordinary language.
  Label counts by their unit and do not call all raw rows observations. A
  blocked agent download is not an unavailable dataset; a scientifically
  unusable subset is not necessarily a reason to reject the whole source.
- Keep the decision summary short. Put commands, matching tolerances, full
  ledgers and technical audit material below it or behind linked details.
  Include enough evidence to check the recommendation without reconstructing
  terminal history. Concision must not bury adverse findings or assumptions.

For example, prefer "The probe stopped on rock at 35 cm, so we do not know the
thaw depth at that point; I left that record out" to "R rows filtered." Prefer
"These locations describe the whole study site, not individual probes; accepting
them would place every measurement at one approximate point" to "CS applied."
Examples explain the decision; they are not new rules for every source.

### Keep findings in the issue as the work develops

Read the existing issue and latest decisions before updating it. When issue
updates are authorized, record material milestones: the audit recommendation,
a newly discovered blocker or changed interpretation, and the final review
package or reason for deferral/exclusion. An uneventful small task can use one
complete update. Do not post every command or routine progress message.

Use a dated, clearly labelled update. When new evidence changes earlier counts,
assumptions or recommendations, identify the superseded finding and explain why;
do not silently rewrite the history. Link the latest complete summary from the
handoff and PR. Quote/link the actual maintainer decision when recording an
approval; never portray an earlier agent's conclusion as human approval.
Identify the version/subset and interpretation the approval covered; flag
material changes rather than silently extending that approval to new records.
Do not close, relabel as ingested, or approve an issue merely because processing
finished or a PR was opened.

### Review update template

Adapt the length to the source and stage; keep the top-level recommendation
and consequential decisions visible. Use "not checked yet" or "not applicable"
where appropriate instead of filling the template with invented certainty.

```text
Recommendation and current state — [date]
[One or two sentences: useful subset / more work / defer / leave out, and why.
State what has actually been done and what has not been approved or released.]

What this dataset contains
[Plain-language purpose, place, collection dates, measurement method/quantity,
version and canonical source link. Explain what it could add beyond known data.]

DECISIONS NEEDED / BLOCKERS
- [Unresolved fact and affected records or coverage.]
  Options and consequences: [...]
  Recommended choice and supporting evidence: [...]
  Next useful work: [...]. Until resolved: [held subset or other safe state].
[Or: No unresolved decision at this stage; specified subset ready for review.]

What I found and how I treated it
[Evidence versus interpretation; retained / held / excluded counts and reasons;
units, date/location approximations, missing codes, bounds and duplicate handling.
Explain whether counts are input rows, extracted measurements or final records.]

Evidence, checks and review maps
[Exact source files/version, sheet/field/page/row identifiers and data-specific
reuse terms. Link processor/PR/commit, row ledger, maps, plotted data and workflow.
State what each map shows, units, repeats, bounds and omissions.
List checks actually run and results, separately from unrun/blocked checks.]

Next action and approval status
[Who should do what next; what would make the source reviewable, or whether no
further work is recommended and why. Keep release clearance needs_review unless
explicit maintainer approval is linked. Identify scientific/reuse decisions still
outstanding. Link a superseded update if this changes an earlier conclusion.]
```

For a completed ingestion review, ensure the evidence also records retrieval
information, raw-to-output accounting, coordinate/date/unit/identifier handling,
compared sources and duplicate matching rules/counts, assumptions and registered
flags, actual permission basis and remaining uncertainty, and reproducible
spatial review. These details may be linked rather than repeated in full.
For a deferred or rejected candidate, explain the decisive evidence, what was
tried, whether a narrower subset could work, and what new evidence would justify
reopening the investigation. Do not require a map or a full implementation just
to document that no interpretable observations have been found.

### Post and verify, or hand off an explicitly unposted draft

Use any authorized GitHub connector, CLI or API; the format does not depend on
ChatGPT or a particular agent host. Update the correct source issue, not only
the PR discussion or an agent's final chat. Check for an equivalent recent update
to avoid duplicate comments. If no tracking issue exists, create one only within
the task's authorization; otherwise prepare the intake/update as an unposted
draft. After posting, read the comment back and verify its
full text, links and rendered maps; verify public review links are accessible
without the contributor's local files or credentials. Return the issue/comment
URL in the final handoff. "Posted" requires a confirmed result, not an attempted
request. If a response is ambiguous, check the issue before retrying.

If authorization, connectivity or permissions prevent posting, save the exact
ready-to-post Markdown draft in the contribution or another agreed accessible
location and explicitly report **not posted**, the reason and the next action.
Do not claim that the issue is up to date. Continue independent work within the
existing task authorization; do not repeatedly request permission already given.
A local draft is a useful fallback, not a completed public review record.

The reviewer should be able to decide what to review, what requires more work,
and what might be left out without access to a private chat or dependence on
which agent produced the contribution.

## Stop and ask the maintainer when

Ask for the unresolved consequential decision, not renewed permission for work
already authorized. Continue independent audit and implementation where possible;
report conservative exclusions rather than manufacturing values. Pause dependent
work when:

- access requires credentials or acceptance of terms not already authorized;
- redistribution rights or attribution requirements are unclear;
- an observation cannot be mapped to presence, absence, depth, or observation
  limit without inventing semantics;
- coordinate or date reconstruction would materially change scientific meaning;
- plausible cross-source duplicates cannot be distinguished from repeated
  measurements;
- two overlapping representations have no defensible retention preference;
- an upstream revision changes expected counts or deduplication behavior;
- ingestion requires a breaking canonical-schema change; or
- completing the task would overwrite unrelated work or require destructive
  repository operations.

## Authoritative references

- [What CUSP contains](../docs/getting-started/what-is-cusp.md)
- [Data caveats](../docs/getting-started/caveats.md)
- [Adding a dataset](../docs/maintainers/adding-data.md)
- [Process-script header guidelines](../docs/maintainers/process-script-header-guidelines.md)
- [Source release-clearance guidelines](../docs/maintainers/source-release-clearance-guidelines.md)
- [Canonical observation schema](../cusp/canonical_observation_schema.json)
- [Quality-flag definitions](../data/quality_flag_definitions.csv)
- [Dataset candidate issue form](../.github/ISSUE_TEMPLATE/dataset_candidate.yml)

If these references and this runbook diverge, follow the current schema and
maintainer documentation, then update this runbook in the same change so the
workflow remains trustworthy.
