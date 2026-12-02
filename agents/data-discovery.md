# CUSP Data Discovery

Use this workflow to find and screen potential sources, including observations
collected for purposes other than permafrost research. Read the
[repository guide](repo-overview.md) first. Apply the reusable
[Deep Search workflow](../.agents/skills/deep-search/SKILL.md) and its
[catalog retrieval reference](../.agents/skills/deep-search/references/catalog-retrieval.md)
for search mechanics. This document supplies CUSP's scientific criteria and
search branches. Discovery normally ends with a shortlist, not processing.

## A useful first pass

1. Establish the requested scope and checked CUSP baseline. Search current
   issues and local source identities before treating a lead as new.
2. Choose a promising collection context; search it in several ways, including
   a direct specialist-catalog query and targeted follow-ups learned from hits.
3. Follow a promising record to its actual measurement file and methods. Check
   scientific meaning, access, reuse and possible overlap before promising yield.
4. Return the candidate record below, search coverage and a concrete next step.
   Keep recoverable evidence so another contributor can resume without your chat.

For local identity checks, useful starting commands from the repository root are:

```text
rg --files data -g "process_*.py" -g "processed_*.csv"
rg -ni "distinctive identifier" data/cusp_sources.bib data/source_duplication_notes.csv
```

Replace `distinctive identifier` with an actual DOI suffix, title, collector or
site; search alternatives separately. Use file/search equivalents if `rg` is
unavailable. Generated source metadata and crosswalks can be absent in a clean
clone; processors, the master bibliography and schema source vocabulary provide
a baseline without a build. The issue tracker adds prior rejections, unresolved
leads and work in progress. If network or GitHub access is unavailable, report a
local-baseline check and leave tracker novelty unresolved; do not claim a
globally new source.

## Establish the question and novelty baseline

Record the requested geography, source types, target count, time or access
constraints, and what qualifies as a source. Prefer data that can be inspected
and obtained publicly without contacting anyone. A few clearly labelled
archival leads can be useful when requested, but must not displace accessible
sources or be counted as verified downloadable datasets.

Check the current source processors, schema source keys, source metadata,
bibliography, crosswalk, duplication notes and candidate issues. Record the
checkout/commit and date checked. Distinguish already ingested observations,
existing candidate issues, genuinely new campaigns, and extensions of known
sources. A new DOI, version, portal, translated title or synthesis does not
necessarily contain new observations. Do not rely on an old chat's source
count, release version or issue status. See dated research under
`docs/research/` for leads and past failures, not a substitute for this check.

## What makes a candidate useful

Seek geolocated, dated field evidence of near-surface permafrost presence,
bounded non-detection, thaw depth, permafrost depth, or a documented measurement
that could support such interpretation. Identify the exact field, table, log
excerpt, appendix or sensor record, not just a paper mentioning permafrost.
Direct observations are the priority. Maps, models, climate covariates, and
deep well archives without qualifying near-surface measurements are context or
conditional leads. Do not invent a universal depth cutoff from one processor.

Screen measurement meaning before estimating yield:

- Frozen ground or ice in a winter log may be seasonal frost, lake/river/sea
  ice, or drilling artifacts. Preserve the original words and collection season.
- Rock or gravel refusal is not a measured thaw boundary. A blank frozen-ground
  entry, missing sensor value, or zero of undocumented meaning is unknown.
- A logged interval explicitly identified as permafrost can establish bounded
  presence without an exact permafrost-table depth. A merely frozen interval
  still needs evidence distinguishing it from seasonal frost; distinguish
  interval endpoints from actual boundaries.
- A non-detection needs a documented positive investigation limit, except the
  schema's explicitly supported visual interpretation. Profile-bottom or
  protocol-derived limits need evidence and an explicit interpretation.
- Instantaneous thaw depth and annual maximum active-layer thickness are
  different quantities. Negative annual mean or winter temperatures alone do
  not establish persistent permafrost. Flag thermal candidates for review.
- Coordinate and date reconstruction must be defensible. Publication year,
  download date or laboratory-analysis date is not a field date by default.
  Relative transect distances need a documented spatial origin and orientation;
  a study-area centroid alone does not locate every probe. Site-level coordinates
  are not universally disallowed, but their support and uncertainty must be clear.
  Do not override a prior spatial rejection without new evidence or a maintainer
  decision explaining why the representation is now adequate.
- A repository license, article license and software license can apply to
  different objects. Record the terms for the actual data files.

Use [Data Ingestion](dataset-ingestion.md) for the detailed decision rules.
Mark scientific uncertainty as conditional rather than solving it by assumption.

## Search through several rounds

Maintain a compact query and retrieval log as you work. Include URLs, terms,
filters, pages/cursors, returned counts when available, response/access status,
files inspected, follow-up decisions, and the checked baseline. Script repeat
retrieval and tabulation; do not manually inspect each row of a deterministic
catalog loop. Cache small useful responses and checksums, without committing
large archives or credentials by default.

1. **Map the search space.** Combine places, activities, measurement vocabulary,
   native-language terms, institutions and archive types. Start distinct
   branches; do not stop with one query or the first ten ranked pages.
2. **Query catalogs directly.** Use APIs, search forms, object stores or
   downloadable indexes as available. Include specialist and regional catalogs.
   A web `site:` query helps locate records but is not direct catalog retrieval.
   Follow pagination for promising queries and record exhausted versus capped
   coverage. Test a simple known term and broader filters after zero results.
3. **Follow evidence upstream and sideways.** Open original files, methods and
   dictionaries. Follow references, grants, projects, survey IDs, contributors,
   provider collections, parent/child records, supplements, and companion code
   archives. Data can be bundled with code or appear under the laboratory
   release's original field survey rather than the first dataset found.
4. **Challenge the shortlist and fill gaps.** Search exact titles, filenames,
   station IDs and collection names in another index or provider collection.
   Inspect actual tables and sample records. Compare versions and known CUSP
   sources. Resolve discrepancies rather than repeating abstract claims.

Adapt queries using what the preceding round revealed. Continue while concrete
follow-ups can materially change the result. Stop when important branches have
been explored and remaining gaps are explicit, or a user constraint is reached.
Report coverage and omissions; neither a query quota nor an empty API response
demonstrates that the world's sources are exhausted. Never pad a requested
source count with mirrors or unverified claims.

With a small contribution budget, narrow the search scope rather than reducing
verification to abstracts. Report partial coverage honestly and save the next
query or missing evidence. After a blocked route, use the recovery steps below;
if materially different routes remain blocked, hand off the exact gap rather
than spending the whole budget retrying the same request. Metadata-only or
already-tracked findings can be useful, but do not count as newly verified data.

## Catalog and archive starting points

Choose relevant catalogs rather than mechanically querying every service.
The linked catalog reference contains retrieval patterns; endpoints and provider
access can change. Inspect current documentation and response schemas before
depending on filters or counts.

| Search layer | Places to investigate and why |
|---|---|
| DOI and broad archives | DataCite, Zenodo, Dryad, Figshare, institutional repositories; datasets, supplements and code-associated raw data |
| Polar/environmental data | Arctic Data Center/DataONE, PANGAEA, Arctic Permafrost Geospatial Centre, NSIDC, EDI; event tables, EML metadata and object-level downloads |
| Nordic/institutional collections | Bolin Centre, NIRD/Sigma2, national repositories and university archives; pedons, field tables, thaw and borehole records |
| Engineering/geoscience catalogs | Alaska DGGS and DOT, Canadian GSC/GEOSCAN and provincial/territorial surveys, Yukon and Northwest Territories collections, PermafrostNet; boring logs, shotholes, field notebooks and geodatabases |
| Environmental/soil inventories | Soil-survey and carbon-inventory catalogs, ecosystem/tower and hydrology archives; ancillary profile, probe, frost and ground-temperature fields |
| Regional government records | Municipal/borough engineering and planning portals, procurement attachments, capital works, water/utility and public environmental-review records; consultant appendices often outside DOI indexes |
| Publications and archive finding aids | Publisher supplements, theses, technical reports, library catalogs, digitized surveys and public web archives; useful for records not described as datasets |

Search both provider catalogs and DOI indexes: metadata completeness differs.
For DataONE/ADC, distinguish package metadata, data objects and old versions;
inspect the package inventory. For spreadsheets and geodatabases, inspect all
relevant sheets/layers, dictionaries and attachments. A catalog record is an
index entry, not proof of usable data.

## Incidental-observation branches

Search the activity and place without the word *permafrost*, then add the
measurement vocabulary. Trace the original collection purpose and identifiers.

| Activity | Records and search pivots |
|---|---|
| Roads, railways, airports, bridges, pipelines, foundations | Geotechnical investigations, boring/drill logs, material sites, test pits, as-built reports, frost susceptibility, frozen refusal, maintenance and settlement investigations |
| Oil/gas and mineral exploration | Seismic shotholes, drill cards, shallow sections of well logs, sump and remediation monitoring, mining overburden logs, exploration camp and access-road investigations |
| Soil/carbon inventories, vegetation and ecosystem surveys | Pedons, profile bottoms, excavation stopping reasons, frost-table fields, thaw probes, tower-footprint transects, plot-level ancillary tables |
| Hydrology, water supply and contamination studies | Monitoring-well construction logs, groundwater drilling, wetland surveys, stream-bank sections, landfill and contaminated-site geotechnical appendices |
| Built infrastructure and local government | Utility trenches, municipal borehole inventories, housing/subdivision permits, public building foundation reports, hazard and subsidence assessments |
| Insurance, litigation, disaster and asset records | Public engineering exhibits and damage investigations concerning thaw settlement; low-priority leads until they contain accessible dated, located observations, not just claims of damage |
| Archaeology, coastal exposure and land management | Excavation profiles, bank/bluff logs, cultural-site surveys and land-use investigations with ground conditions and depths |

Useful terms include `boring log`, `borehole`, `drill card`, `shothole`, `pedon`,
`frozen interval`, `frozen ground`, `ground ice`, `frost table`, `thaw depth`,
`auger refusal`, `test pit`, `overburden`, `appendix`, `geodatabase`, and local
agency or consultant names. Treat insurance and administrative records as
potential containers of observations, not substitute measurement methods.

For Alaska, search borough and municipal jurisdictions as well as state
agencies; Fairbanks North Star Borough and the City of Fairbanks are separate
record custodians. Public reports may contain consultant data even when the
government does not run a monitoring network. Do not assume records exist or
that public-records requests are required; first exhaust accessible portals.

### Russian-language records

Search Russian as well as transliterated and English names. Useful pivots:
`многолетнемерзлые грунты`, `вечная мерзлота`, `сезонноталый слой`,
`глубина протаивания`, `скважина`, `буровой журнал`,
`инженерно-геологические изыскания`, `геоботаническое описание`.
Combine regional names such as Ямал, Якутия, Таймыр or Чукотка with activities,
institutions and table terms. Check Russian institutional/publication catalogs,
theses and technical supplements as well as international repositories with
Russian campaigns. Paywalls, repository restrictions and sparse indexing are
access limitations, not evidence of no data.

Keep the original title, citation, Cyrillic identifiers, units, legend and
decisive excerpt alongside a translation. Check OCR, decimal commas, coordinate
notation, transliteration variants and whether depths refer to thaw, frozen
strata or another surface. Mark uncertain translations; do not turn translation
uncertainty into an exact observation. General reading assistance can help,
but scientific interpretation still requires the original evidence.

## Recover access before calling data unavailable

A failed agent request is a failed route, not proof that the data are unavailable.

1. Reopen the provider landing page, file list and individual download links.
   Check documented object/API access and archive versions.
2. Search a known filename literally in quotes, using Google when available,
   plus exact titles/DOIs and provider collections. Look for canonical companion
   archives, supplements, corrected versions and archived public copies.
3. Verify retrieved bytes: file type, size, checksum where supplied, version,
   expected sheets/layers/variables, actual rows and fill values. HTTP success,
   an HTML login page, a file listing, or a correctly named empty NetCDF does
   not prove measurements were recovered. A filename alone does not prove identity.
4. Distinguish authentication/automation errors, missing objects, transient
   service failures, empty files, and files whose scientific contents are unsuitable.
   Preserve the evidence and report conflicting metadata versus actual contents.
5. If still unresolved, flag the exact file and attempted routes prominently in
   the issue/handoff and ask for user-assisted access when needed. A normal
   browser or an existing user download may work. Do not silently drop the source
   or label it contact-only because one client received 401/403/502.

Do not bypass access controls, accept new terms, or contact authors without
authorization. Accessible syntheses can be legitimate inputs when original
providers are contact-only; apply the ingestion runbook's provenance, reuse and
overlap policy rather than demanding an author-contact campaign.

## Evidence-backed candidate handoff

For each distinct source record:

```text
Identity: title, original collectors/authors, DOI, version, canonical URLs
Collection purpose and campaign identity:
Geographic/temporal coverage and precision:
Actual evidence: filename + sheet/layer/table/field or quoted log excerpt
Measurement meaning, units, censoring/refusal and missing-code interpretation:
Coordinates/dates/limits present; unresolved reconstruction:
Counts: catalog records / files / holes / intervals / attempted samples /
        potentially eligible observations, each labelled and evidence-backed
Access: landing page only / file listed / bytes retrieved and inspected /
        partially recovered / blocked route / archival reference only
Reuse: data-specific license/terms, attribution, uncertainties
Novelty: checked CUSP baseline, likely parents/copies, matching needed
Recommendation: detailed review / conditional / defer / out of scope
Decisive evidence links, next action, unresolved questions:
```

Independent column-completeness counts are not a joint usable-row count.
Inventory rows and repeated interval attributes are not observation yields.
State whether counts were measured, supplied by metadata, or estimated.
Do not promise ingestion or clearance during discovery.

Include a search-coverage summary and useful negative findings so the next
search can pivot rather than repeat. Store dated reports and compact evidence
under `docs/research/` when a durable handoff is requested. Preserve meaningful
scientific findings in the project rather than only in a chat.

When issue creation is authorized, first check for existing issues, use the
[candidate form](../.github/ISSUE_TEMPLATE/dataset_candidate.yml), link the exact
evidence, distinguish accessible candidates from archive-only leads, and list
access/semantic/overlap blockers. Update an existing candidate instead of opening
a duplicate. Otherwise return reviewable candidate records without posting.
Introduce the dataset in ordinary language and put the reason to investigate
or defer it before technical details. State what evidence is actually available
and what is missing; do not assume the reviewer has read this search's chat.
Discovery suggestions can remain short. Detailed ingestion investigations use
the [reviewer-facing issue format](dataset-ingestion.md#phase-7-reviewer-facing-issue-record-and-handoff).
Proceed to [Data Ingestion](dataset-ingestion.md) only within an ingestion request.
