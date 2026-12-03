---
name: cusp-dataset-ingest
description: Audit and implement a selected CUSP permafrost data source with reproducible processing, provenance, source-specific interpretation and deduplication, validation and a maintainer review package. Use for authorized ingestion or detailed source evaluation, not general source scouting or release publication.
---

# CUSP dataset ingestion

Read [AGENTS.md](../../../AGENTS.md), the [repository guide](../../../agents/repo-overview.md), and [Data Ingestion](../../../agents/dataset-ingestion.md). They are the canonical workflow and scientific defaults; no prior CUSP chat context is required.

Follow the selected source's tracking issue and audit original files before implementation. Preserve source meaning, resolve or hold consequential ambiguities, implement reproducible processing and source-specific overlap rules, and produce the runbook's checks and scientific handoff. A useful partial audit or justified exclusion is preferable to invented completeness.

The tracking issue is the human review record, not just a link to your chat or
PR. Follow the runbook's [reviewer-facing issue updates](../../../agents/dataset-ingestion.md#phase-7-reviewer-facing-issue-record-and-handoff): assume no dataset context, lead with the recommendation and decisions needed, explain consequences in ordinary language, and link reproducible evidence. Log material findings and the final outcome when issue updates are authorized. Verify posted comments and return their URLs; if posting fails, provide the exact unposted draft and say it was not posted.

Keep new sources at `needs_review`. Carry forward existing task authorization; approval and release remain maintainer decisions. For finding candidates instead, use [cusp-dataset-search](../cusp-dataset-search/SKILL.md).
