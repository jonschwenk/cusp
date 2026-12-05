> Snapshot before the subsequent [maintainer decisions](../2026-12-05-maintainer-decisions/README.md); that follow-up supersedes the current counts and issue status below.

# Individual-coordinate enforcement audit —5December2026

The location criterion is defined once in the ingestion runbook; this audit
applies it to the recent staged candidates and all sources first published in
CUSPv1.3/v1.4. No new approximate-location data class or published version is
created.

- **Current candidates:**823 of3,241 previously staged observations remain
  eligible, across14 sources.2,418 are held; four whole sources are deferred.
  [All18-source evidence](staged-sources.md) and [exact counts](staged_counts.csv).
- **Published additions:** all6,846 observations from six new sources audited.
  Yukon973, Sannel24, Disko68 and Two-Boat Lake1,225 meet the rule. MyThaw4,399
  and Errington157 lack individual positions and are deferred from future
  builds. [Complete published-source audit](published-additions.md) and
  [reproducible archive comparison](release_coordinate_audit.py).
- **Working build:**83,377 observations from78 active sources. The normal
  build skips explicitly deferred source metadata, including stale processed
  outputs, while a missing output for an active source still fails normally.
- **Historical protection:** immutable published files remain byte-for-byte
  unchanged. Exactly4,556 documented withdrawals are allowed in the working
  baseline check; all82,554 other published observations must remain unchanged.

Sources with held coordinates receive `coordinates: approximate`. Zero-eligible
issues are closed as not planned and name the evidence needed to reopen them;
mixed-source issues retain their eligible subset for review. Historical
`dataset-ingested` labels on published sources describe their actual v1.4
history, while the coordinate label and new audit explain current deferral.
Reuse/release decisions remain distinct from coordinate eligibility.

Validation results are written to [validation_results.json](validation_results.json)
and [the baseline report](../2026-12-02-ingestion-review/baseline_validation.json).
Source evidence is preserved in each source folder; no unsupported rows are
silently deleted or made eligible merely by populating a coordinate column.
