---
name: deep-search
description: Run multi-round web research and query public catalogs directly to discover and verify datasets, archives, or other records. Use for substantive discovery where a first page of results is unlikely to cover the relevant sources.
---

# Deep search

Start from the user's objective, the evidence that qualifies a result, and any known sources. Use project instructions for domain vocabulary and acceptance criteria when available. Track the decisive evidence and the search coverage needed for the requested outcome.

## Search and verification

1. **Map the sources.** Search with materially different terms, source types, or collection contexts. Identify relevant catalogs, agency collections, bibliographies, or archives. Separate results that merely describe a source from links to the source itself.
2. **Query catalogs directly.** For dataset or structured-record discovery, use the relevant catalog's API, search form, or downloadable index. Include a specialist catalog when one covers the topic. Read [catalog retrieval](references/catalog-retrieval.md) for public API patterns and the pagination helper. A web `site:` query is useful for discovery but does not count as a direct catalog query. For a promising query, follow its next page within the task budget and record whether results were exhausted, capped, or unavailable.
3. **Run targeted follow-up searches.** Use terms learned from results, identifiers, creators, locations, parent and child records, file names, or citations to resolve missing evidence. Use a different index, repository, or agency collection for a consequential gap when available. After zero or irrelevant catalog hits, test a simpler phrase or a catalog-specific filter and check endpoint behavior before inferring absence.
4. **Verify and challenge the shortlist.** Open the canonical source and inspect the relevant schema, appendix, or small sample when accessible. Check exact identity and version, scope, format, coverage, access, and applicable reuse terms. Group mirrors and duplicate concept/version records. Where novelty matters, check the supplied baseline and trace overlapping records to the underlying collection or campaign. Record conflicts or inaccessible files and the evidence needed to resolve them.

Use multiple rounds for substantive discovery. Continue while concrete follow-ups could change the shortlist and remain within scope. Stop when the important branches are covered or remaining gaps are explicit and further work is unlikely to change the result, or when a user constraint is reached.

## Handoff

Report the strongest results with direct links, the exact evidence that makes each useful, and remaining uncertainties. Include a compact search record with query terms, catalogs searched directly, result or page counts where available, follow-up paths, and any access or coverage limits. For comparisons, keep the scope and verification bar consistent and distinguish search hits from unique records and inspected evidence.
