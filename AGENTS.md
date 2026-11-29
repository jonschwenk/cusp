# CUSP Agent Instructions

Before discovering, evaluating, or ingesting a dataset, read and follow
[`agents/dataset-ingestion.md`](agents/dataset-ingestion.md).

When a known data file cannot be found or retrieved, try a Google search for
its literal filename in quotation marks and check the provider's landing-page
downloads. Flag unresolved access problems explicitly for user review in the
tracking issue and handoff; an agent's failed download is not evidence that
the data are generally unavailable. Follow the runbook's access-recovery steps.

The maintainer decides whether a source belongs in CUSP and whether it may be
released. Agents may investigate candidates and implement complete ingestions,
but must leave new sources at `release_clearance = "needs_review"` until a
maintainer explicitly changes that status.

Repository documentation and the canonical schema remain authoritative. Work
with existing user changes, keep source-specific assumptions explicit, and do
not use broad proximity-based deduplication to remove scientifically meaningful
repeat observations.
