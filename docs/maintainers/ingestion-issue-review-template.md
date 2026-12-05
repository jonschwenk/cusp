# Ingestion issue review template

Use this format for every issue with a staged ingestion. Edit the existing
review comment in place so there is one current assessment. Keep the same
section headings and order, including the final blockers section. Usually one
to three sentences per section is enough. Keep maps and long evidence links in
the expandable validation section.

The headline counts **eligible, individually located observations**, not raw
input rows or independent survey points. Apply the
[observation-location rule](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/agents/dataset-ingestion.md#observation-locations).
State withheld counts and observation types immediately below it. Shared station
locations and repeated visits must not inflate the number of sites. For a wholly
coordinate-deferred issue, use a zero-eligible headline and state its closed,
revisitable status.

```markdown
**{N} observations supported for review — staged; awaiting maintainer approval.**
{One sentence describing measured depths, bounded detections/non-detections,
or other retained observation types.}

### Coordinates
{Were individual coordinates supplied for every retained observation? State
whether positions are surveyed/reported, converted from a named projected CRS,
reconstructed from offsets/maps, or only representative locations for withheld
records. Give eligible/withheld counts and known accuracy or uncertainty. A
coordinate pair in every output row does not establish an individual location;
do not infer accuracy from decimal places.}

### Time coverage
{Actual sampling dates or campaign range. State date precision, unresolved
years, representative dates and preserved uncertainty. Do not present an
assigned index or publication year as an observed field date.}

### Duplication check
{What was checked and the result; actual copied records removed or combined,
or no proven duplicates found. If nothing was nearby, say so briefly with the
screening distance. Separate repeated visits, source means and copied rows.
Use N/A only when the check is genuinely inapplicable, with a short reason;
never use it for an unperformed check. Proximity or reused short IDs alone
cannot prove a duplicate.}

### Interpretation
{A short explanation of what the observations mean. Include an actual worked
example when a date, location, state, depth or exclusion is not straightforward:
source record ID, original value/unit, proposed CUSP meaning, and what remains
unknown. Do not invent an example or add one merely to fill this section.}

### Reuse terms
{Actual declared license, restrictions or missing evidence, with attribution
requirements where relevant. Report these for the maintainer's executive
decision; do not make reuse terms a veto on scientific processing/staging.}

### Validation and files
{Brief results: retained count, relevant depth range/units, reproducibility
and consistency checks. Avoid calling bounds measured depths.}

<details>
<summary>Map and supporting files</summary>

![Validation map]({stable_public_image_url})

{Only this dataset's source, review, processor, audit, statistics, plotted
values and overlap evidence. Explain any display-only averaging.}

</details>

### Potential blockers for ingestion
{The agent's current assessment: none identified for the staged subset, or
specific remaining scientific/access/precision concerns. Identify affected
counts and distinguish staged limitations from records already held/excluded.
Do not call unfinished recoverable processing a rejection. Reuse/release
approval remains separate, as reported above.}
```

Keep each issue self-contained. Do not add a list or index of other candidate
issues. Mention another dataset only to explain an actual duplication question.
Retain source-specific examples and meaningful caveats when reformatting; this
template itself changes presentation; a new eligibility decision must separately
update counts, processing, clearance and issue status consistently.
