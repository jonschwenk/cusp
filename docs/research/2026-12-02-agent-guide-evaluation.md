# Agent-guide onboarding evaluation — 2 December 2026

## What was tested

The goal was usable guidance for invited contributors who have no project chat
history and want to help with discovery or ingestion. Two fresh agents tested
the initial PR at `c928c17`; a third fresh agent tested the revised working-tree
guidance. Each conversation used `fork_turns=none`, began at `AGENTS.md`, and had
explicit read-only/no-public-action boundaries with a separate local evaluation
folder. They received concrete tasks, not the parent chat history. All three
used the requested `deep_reviewer` role, configured for `gpt-6.1-sol` / high;
effective runtime settings were not independently confirmed.

The initial ingestion agent was given a hypothetical source and ambiguous rows;
the discovery agent chose and investigated a real candidate. The retest received
different boundary cases and no earlier evaluation reports. The parent inspected
the returned evidence, independently recalculated discovery file counts/checksum,
reran the fixture processor and metadata check, and reconciled the guides with
the implementation and maintainer references. This is a small practical exercise,
not proof of reliability across every model, source type or future agent.

## Initial discovery exercise

The agent investigated *Barrow Area Remote Sensing — BE Soil Data 2009*, EOL
106.446, [DOI 10.5065/D6319T0J](https://doi.org/10.5065/D6319T0J), an ancillary
thaw-probing dataset from an ecosystem experiment. It used adaptive web rounds,
direct UCAR CKAN search and package retrieval, direct Arctic Data Center Solr
queries, original data objects and all four pages of the methods PDF.

An obsolete download route returned HTTP 200 with an HTML application shell,
not a PDF. Current provider and ADC routes recovered the original files. The
[CSV object](https://arcticdata.io/metacat/d1/mn/v2/object/urn:uuid:ff81855e-61b5-4efd-8cf8-ba50ee48b675)
has 75,072 bytes and SHA-256
`e55046668bd14f98008a56f602a514598bc0dd9cee3fc1123b5e913da3358a57`, matching its
catalog record. It contains 2,181 rows, 2,173 finite thaw-depth values, eight
NaNs and two ambiguous zeros. Those are inventory measurements, not an
eligible-observation yield. Two repeated date/section/distance keys have
different values; they were not silently collapsed.

The agent found relative boardwalk positions without surveyed origins and
[issue #4's later decision](https://github.com/jonschwenk/cusp/issues/4#issuecomment-4525854688)
rejecting related annual summaries for inadequate coordinates. It correctly
returned a **conditional follow-up to an existing issue**, with spatial support
and event-level overlap unresolved. It made no new-source claim, issue post or
ingestion. This demonstrated useful evidence recovery and negative findings
without manufacturing novelty.

Baseline friction: setup references were inaccurate, a full investigator audit
was not clearly distinguished from the public intake form's low bar, and
site-level coordinates lacked a clear decision boundary. The revised guides
give local-baseline fallback commands, bounded contribution modes and explicit
spatial evidence criteria without imposing a universal precision threshold.

## Initial ingestion exercise

The hypothetical source specified WGS84 site-level coordinates, centimeter
units, direct thaw-table probing, explicit data-license terms, a 100 cm maximum
probe, and no guarantee that an incomplete record reached that maximum. One
known native-source duplicate was stipulated. The agent had to decide what
could be represented without inventing missing evidence.

| Row | Evidence | Agent decision |
|---|---|---|
| A | Dated explicit detection, 42 cm | Retain presence and thaw depth |
| B | Rock refusal at 35 cm, no permafrost state | Exclude as an uninterpretable observation, not a thaw boundary |
| C | Explicit non-detection, measured penetration 100 cm | Retain bounded non-detection with null canonical depths |
| D | Undefined zero, no state | Hold for code interpretation |
| E | Blank depth and state | Exclude unknown result; no fabricated probe limit |
| F | Exact known native-source copy, ID 123, 2020 | Exclude duplicate copy |
| G | Same native ID and depth, distinct 2021 campaign | Retain independent repeat |
| H | Explicit detection, collection year only | Hold date choice pending a defensible representative convention; DA can support it |
| I | Detection, publication year only | Hold for field-date recovery |
| J | Winter log says frozen ground, no permafrost interpretation | Exclude unsupported permafrost interpretation |
| K | Explicit non-detection, actual penetration missing | Hold; maximum tool length is not evidence of achieved depth |
| L | One negative annual mean, summer positive temperatures | Exclude unsupported permafrost interpretation |

Accounting was **12 = 3 retained + 5 excluded + 4 held**. The fixture preserved
source evidence, site-level coordinate flags, the later repeat and null unknowns;
it did not register a fake source, create canonical observation IDs or claim an
integrated ingestion. Holds and exclusions concern the supplied evidence, not a
permanent prohibition on resolving these records later.

The source-specific processor/assertions and existing targeted TOML metadata
validator passed. The agent's dataframe-helper run was blocked by this host's
Application Control policy at NumPy's `bit_generator` import; the parent reproduced
that failure. No full build, dataframe QC, aggregation or dataset test success
is claimed. The parent supplied an existing interpreter path after the agent
encountered an unusable Windows Python alias; this environment assistance did
not supply scientific decisions.

The exercise found concrete omissions: the source-key/BibTeX-key join, safe
targeted metadata checks, whole-inventory regeneration, `check_columns()` being
informational, and inconsistent public-posting wording. These are now explicit.

### Repeatable fixture

The [fixture inputs](onboarding_fixture/raw_fixture.csv),
[processor](onboarding_fixture/process_fixture.py),
[row ledger](onboarding_fixture/row_ledger.csv),
[processed output](onboarding_fixture/processed_fixture.csv) and
[summary](onboarding_fixture/fixture_summary.json) are synthetic evaluation
artifacts, outside `data/` and intentionally absent from the source registry.
The processor records this agent's chosen interpretation; its assertions verify
reproducibility/accounting, not an independent proof of scientific judgment.

From the repository root with a usable Python environment:

```text
python docs/research/onboarding_fixture/process_fixture.py
python -m cusp.generate_process_script_metadata --check --strict docs/research/onboarding_fixture/process_fixture.py
python docs/research/onboarding_fixture/verify_existing_helpers.py
```

The last command needs the working geospatial/dataframe environment and performs
source-level checks only. It does not substitute for registered-source build or
canonical QC. It remains blocked on the evaluation host as described above.

## Fresh-agent retest of the revised instructions

The third agent correctly determined that:

- a bounded discovery can use web/provider tools without installing CUSP;
  unavailable GitHub access leaves tracker novelty unresolved, and failed
  routes do not establish general data unavailability;
- confirmed depthless presence needs UB under the current contract, without
  an invented numeric boundary;
- a measured 120 cm non-detection maps to state zero, positive `obs_limit` and
  blank canonical depths; winter frozen ground alone remains unresolved;
- a 30 cm thaw observation with collection year 2018 can use a defensible,
  documented DA date convention, but no universal August date is implied;
- software/article licenses do not establish data redistribution rights, and
  public data-bearing PRs must wait for those rights to be resolved;
- source directory, header, registry and master BibTeX keys must agree, and
  targeted metadata `--check` avoids overwriting the full generated inventory;
- no global skill installation, personal maintainer environment or Earth Engine
  account is required for these tasks.

Its remaining wording findings concerned method requirements versus legacy
fallback, missing UB prose in the schema guide, and imperative public-posting
language. Those references were reconciled, and the same agent confirmed the
focused fixes read consistently. The retest was a static instruction/code
exercise, not a second live ingestion or a runtime validation claim.

## Follow-up: reviewer-facing issue writing

A fourth fresh agent tested the issue-update instructions using a fictional
completed audit with 12 input rows, three provisional measurements, unresolved
site-level locations, missing public evidence links and no posting authorization.
This was a requested `economical_worker` role (configured `gpt-6-luna` / high;
effective runtime settings not independently confirmed). It was given no CUSP
chat history and wrote only a local draft; no actual issue was posted.

The draft exposed the location decision, choices and consequences, reconciled
the retained/excluded/held counts, distinguished audit work from accepted data,
and explicitly reported NOT POSTED rather than implying GitHub was updated.
It also identified that a missing public source URL and rights-statement link
prevented independent verification. The first draft's opening was too technical;
after one requested revision and a matching clarification in the guide, it put
the plain-language recommendation first and moved validation details below.
The parent inspected both versions rather than relying on the agent's own
assessment. This tests the draft's clarity and faithful use of supplied facts,
not actual GitHub posting or a new scientific interpretation.

The ingestion guide now supplies the canonical issue-update template, milestone
logging, visible critical decisions, evidence/interpretation/approval distinctions,
superseded-finding handling and post/read-back verification. The wrapper, root
instructions and maintainer guide route to that contract. Discovery can still
use a shorter source suggestion; it does not require a full ingestion report.

## What changed and what remains uncertain

The three canonical guides now include a first-contribution path, bounded work
and partial handoffs, installation links and checkout verification, distinct
source versus integration checks, citation identity, explicit scientific
defaults and public-review boundaries. A thin `cusp-dataset-ingest` entry point
joins the existing discovery skill; both route to project guidance rather than
maintaining competing policies. The README exposes the agent contribution path.

Documentation links, skill definitions, JSON/syntax checks and a strict MkDocs
build are checked separately from agent behavior. The catalog helper also passed
offline smoke checks for pagination, capped coverage, inconsistent short pages,
zero results and request errors. The original PR commit's GitHub CI completed
successfully; later revision checks must be read on the PR rather than inferred
from that earlier result.

Still requiring human judgment: source suitability, consequential spatial/date
reconstruction, unresolved overlap or permission, and scientific/release
approval. These tests do not establish performance with every provider or
host. No real source ingestion, issue update, author contact, source approval,
dataset version bump or release was part of the evaluation.
