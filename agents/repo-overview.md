# CUSP repository guide

Read this guide when starting work. For source scouting use
[Data Discovery](data-discovery.md); for evaluating and processing a selected
source use [Data Ingestion](dataset-ingestion.md). The discovery skill entry point
is [`cusp-dataset-search`](../.agents/skills/cusp-dataset-search/SKILL.md).

## Purpose and scientific contract

CUSP is the CommUnity near-Surface Permafrost dataset: a traceable compilation of
geolocated field observations, their measurement methods, depths, observation
limits, and uncertainties. It supports reproducible builds, quality control,
spatial aggregation, export, and environmental-feature sampling. Read
[What CUSP contains](../docs/getting-started/what-is-cusp.md) and
[caveats](../docs/getting-started/caveats.md) before interpreting its products.

An observation is evidence at a place, time, and investigation depth. A bounded
non-detection is not proof of absence at all depths. A nearby observation, mapped
permafrost zone, or modeled active-layer value does not establish a field
detection. Preserve the distinction between an observed value, a bound, an
inference, and an unknown; flagging an unsupported interpretation does not make
it valid. Source-specific judgment belongs in a documented processor, not an
undocumented global cleanup rule.

The public observation contract is the 12-column schema frozen since v1.1:
`cusp_obs_id`, `source`, `site_id`, `lat`, `lon`, `date`, `pf_observed`,
`thaw_depth`, `pf_depth`, `obs_limit`, `method`, `quality_flags`.
Coordinates are WGS84 decimal degrees, dates are ISO dates, and depths are
centimeters. Null is unknown, not zero. See the [schema guide](../docs/user/data-schema.md)
and [machine-readable contract](../cusp/canonical_observation_schema.json).
Existing columns, meanings, and code definitions must not be repurposed;
vocabulary additions are append-only. Additional provenance belongs in the
all-fields output or a sidecar. The build generates observation IDs; do not
invent a parallel ID scheme.

## Find the authoritative material

| Location | Use |
|---|---|
| `README.md`, `docs/` | Setup, products, usage, scientific caveats, maintainer and release workflows |
| `data/<source>/process_*.py` | Source-specific processing, TOML provenance header, interpretation and overlap rules |
| `data/<source>/processed_*.csv` | Reproducible source outputs; inspect the processor rather than manually patching rows |
| `cusp/canonical_observation_schema.json` | Contract and controlled vocabulary |
| `data/quality_flag_definitions.csv` | Registered quality flag meanings |
| `data/source_metadata.csv`, bibliography, source crosswalk and duplication notes | Source identity, attribution and overlap baseline; some tables are generated |
| `cusp/` | Shared build, validation, aggregation, exports, metadata and feature tools |
| `tests/` | Contract and behavior checks |
| `.github/ISSUE_TEMPLATE/dataset_candidate.yml` | Candidate intake structure |
| `docs/research/` | Dated discovery evidence, search logs and handoffs; historical findings require rechecking |

For processing and permissions, follow [adding data](../docs/maintainers/adding-data.md),
[process headers](../docs/maintainers/process-script-header-guidelines.md), and
[release clearance](../docs/maintainers/source-release-clearance-guidelines.md).
If a guide conflicts with the current schema or maintainer documentation,
identify the conflict, follow those authoritative references, and reconcile the
guide. A historical processor or chat is evidence of a past decision, not a
universal default for a new source.

## Work in the correct checkout

Start with `git rev-parse --show-toplevel`, `git status --short`, and
`git worktree list`. The desktop CUSP project folder can contain the actual
repository as a child directory. Multiple feature and release worktrees may be
at different versions. Record the checked commit and distinguish that baseline
from the current published release; do not assume the active branch is current.
Read current issue status when assessing whether a candidate is new.

Preserve existing user edits and concurrent work. Use an appropriate existing
checkout or isolated worktree; do not switch branches, reset, or overwrite work
merely to obtain a newer source inventory. Generated metadata may be absent in
a checkout: inspect processors, schema source keys, citations and processed
filenames instead of rebuilding the whole dataset just for discovery.

## Tools and normal use

Python 3.11+ is required. Use the project's active environment and dependency
instructions in `README.md` and `pyproject.toml`; source processors can require
optional geospatial, Excel, NetCDF or plotting dependencies. An editable install
is `python -m pip install -e .`; optional dependency groups include `docs`,
`source-processing`, and `earthengine`. Install only what the task needs.

| Task | Entry point |
|---|---|
| Inspect/process one source | Its `data/<source>/process_*.py` and documented inputs |
| Extract process metadata | `python -m cusp.generate_process_script_metadata --help` |
| Build combined observation products | `python -m cusp.build --help` |
| Validate observations or aggregates | `python -m cusp.qc --help` |
| Aggregate spatially, including supported custom grids | `python -m cusp.aggregate --help`; aggregation/grid documentation |
| Export products and citations | `python -m cusp.export --help`, `python -m cusp.citations --help` |
| Feature sampling | `cusp/features/` and its documentation; provider access varies |
| Check release readiness | `python -m cusp.release_gate --help`; release documentation |
| Tests and documentation | `python -m pytest -q`, `python -m mkdocs build --strict` |

Use command help for the installed checkout's options. Do not run builds,
aggregation, feature downloads, or release commands as incidental setup for a
documentation or discovery task. For an ingestion, use the complete relevant
validation sequence in [Data Ingestion](dataset-ingestion.md).

## Work modes and decisions

- **Discovery:** inspect public catalogs, original files and documentation;
  return evidence-backed candidates. This does not authorize ingestion.
- **Ingestion:** when requested, audit, implement, validate and prepare a
  complete scientific review. Keep new sources at `needs_review`.
- **Approval and release:** the maintainer decides scientific suitability,
  unresolved interpretation or overlap, reuse sufficiency, and release
  clearance. Explicit authorization is required for approval and publication;
  a public download or an ingestion request is not release approval.

Carry forward explicit task authorization; do not repeatedly ask about routine,
reversible work it already covers. Issue creation and public review comments
must be within the user's authorized scope. External author contact is a
separate action. Surface consequential unresolved decisions while continuing
independent work that does not depend on them. Every final handoff should state
what changed or was found, its evidence, checks run, and remaining decisions.
