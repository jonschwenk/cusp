# CUSP Agent Instructions

Start with [`agents/repo-overview.md`](agents/repo-overview.md) for the project
purpose, authoritative references, tools, worktree precautions and decision
boundaries. Then use the guide for the requested work:

- **Discovery:** [`agents/data-discovery.md`](agents/data-discovery.md), exposed
  through [`$cusp-dataset-search`](.agents/skills/cusp-dataset-search/SKILL.md).
  Search iteratively, query catalogs directly, inspect original evidence and
  report candidates. Include incidental observations collected for other purposes.
- **Ingestion:** [`agents/dataset-ingestion.md`](agents/dataset-ingestion.md).
  Audit selected sources, preserve measurement meaning, implement reproducible
  processing and deduplication, validate, and prepare scientific review.

The maintainer decides whether a source belongs in CUSP and whether it may be
released. Agents may investigate candidates and implement complete ingestions,
when authorized, but must leave new sources at
`release_clearance = "needs_review"` until explicit maintainer approval is recorded.
Discovery alone does not authorize ingestion, issue posting, or publication.

Repository documentation and the canonical schema remain authoritative. Work
with existing user changes, keep source-specific assumptions explicit, and do
not use broad proximity-based deduplication to remove scientifically meaningful
repeat observations.

For a failed retrieval, follow the discovery guide's access-recovery procedure:
search known filenames literally in quotes, check provider downloads and
alternate public routes, and surface unresolved access for user review. A failed
agent download is not proof that the data are generally unavailable.
