# CUSP Release v1.4

## Summary

- Dataset version: `v1.4`
- Version DOI: `10.5281/zenodo.24663319`
- Concept DOI: `10.5281/zenodo.22802355`
- Publication date: `2026-11-30`
- Code version: `0.1`
- Git commit: `40ceb072d8eef4643472aad35d67d460cd2b89d0`
- Generated at (UTC): `2026-11-29T21:14:24.984597+00:00`
- Canonical rows: `87110`
- Included sources: `66`
- Date range: `1952-06-01` to `2025-02-01`
- Feature export: not included

## Exported Artifacts

| File | Rows | Size (bytes) | SHA-256 | Note |
|---|---:|---:|---|---|
| `cusp_v1.4.csv` | 87110 | 9935705 | `e54a7506c7b02b64e959d2a61a3db03eec60851e3354d3ea1c4c0a3cb87db173` | Canonical CUSP dataset. |
| `cusp_sources_v1.4.bib` | 66 | 26515 | `e5ee04e08f201eb9dc8084248cde7f618a4c21d2ae0a3e8739781b665b1ba0a8` | BibTeX entries for all sources present in the canonical release. |

## Changes In This Release

# CUSP v1.4

Released on 2026-11-30 as a complete observation-level snapshot:
**87,110 observations from 66 sources**, covering 1952-06-01 to 2025-02-01.
This adds **5,873 observations from five sources** to v1.3. All 81,237 v1.3
observation IDs are retained. The permanent 12-column contract, units and
observation-ID algorithm are unchanged.

## Added observations

| Source | Retained observations | Interpretation |
| --- | ---: | --- |
| myThaw, 2021–2024 | 4,399 | 4,378 seasonal thaw depths and 21 non-detections bounded at 150 cm |
| Tavvavuoma peatland | 24 | 11 measured depths, including source means and installation readings, and 13 non-detections bounded at 100 cm |
| Disko Island, August 2015 | 68 | Direct frost-table depths from two visits |
| Two-Boat Lake, May 2017 | 1,225 | Repeated spring thaw measurements from seven survey rounds |
| Mackenzie Valley peatlands | 157 | 94 measured frost depths and 63 measured penetration limits |
| **Total** | **5,873** | **5,776 detections and 97 bounded non-detections** |

Seasonal measurements are not converted to annual maximum active-layer
thickness. Non-detections retain blank exact-depth fields and positive
observation limits; deeper permafrost remains possible. Source means,
representative or interpolated coordinates, assigned dates, contextual state
assignments and shared monitoring support retain their documented flags.
Independent quadrats, visits and survey years are preserved.

The source audits retain unresolved readings without promoting them into the
release: ambiguous Disko 120 cm values, unsuccessful Two-Boat Lake probes,
myThaw zero or conflicting readings, unsampled Tavvavuoma cells, and inherited
or ambiguous Mackenzie Valley penetration limits. Artificial ecological
encodings such as adjusted frost depth of 200 cm are not measured depths or
observation limits.

The maintainer approved the documented subsets, exclusions and limitations on
2026-11-29. Each tracking issue includes publicly accessible maps, statistics,
plot data and reproducible code:
[myThaw #44](https://github.com/jonschwenk/cusp/issues/44),
[Tavvavuoma #45](https://github.com/jonschwenk/cusp/issues/45),
[Disko #46](https://github.com/jonschwenk/cusp/issues/46),
[Two-Boat Lake #47](https://github.com/jonschwenk/cusp/issues/47), and
[Mackenzie Valley #48](https://github.com/jonschwenk/cusp/issues/48).
The four PANGAEA/Bolin additions retain CC BY 4.0 attribution; the Dryad
Mackenzie Valley dataset is CC0-1.0. The release bibliography credits every
represented original source.

## Compatibility and reproducibility

The merged processing code supports aggregation using an arbitrary polygon
grid with stable literal grid identifiers. Aggregation and environmental
feature tables remain derived products, outside the canonical release bundle.
The separate Python package version remains 0.1.

A direct comparison of the official exports retains all 81,237 v1.3
observations, with every observation ID and canonical field value unchanged.
Historical release files remain unmodified.

The official release bundle contains `cusp_v1.4.csv`,
`cusp_sources_v1.4.bib`, and `RELEASE_INFO.md`. The release record identifies
the build commit and the exact artifact checksums. Cite this CUSP version and
every original source represented in the observations used.


## Validation

The release gate passed canonical QA/QC, export validation, aggregation
rebuild and membership checks, and strict documentation validation. The
unittest suite ran 141 tests with two expected skips. The full pytest suite
passed **166 tests and 230 subtests**, with two expected skips. All 66 source
processing headers pass strict metadata validation and record approved
clearance. Default aggregation produces 36,301 groups with 87,110 observation
memberships and zero excluded observations.

Feature exports and the live Earth Engine smoke test were explicitly omitted
because they are optional derived workflows, outside this canonical release.

## Hosting and attribution

The immutable version DOI is [10.5281/zenodo.24663319](https://doi.org/10.5281/zenodo.24663319).
The release continues the existing
[CUSP concept DOI](https://doi.org/10.5281/zenodo.22802355).
Zenodo distributes `v1.4.zip`, containing the three official files inside a
`v1.4/` directory. The [GitHub v1.4 release](https://github.com/jonschwenk/cusp/releases/tag/v1.4)
mirrors the exact individual files. The reviewed creator order, affiliations,
ORCIDs, contributors and CC BY 4.0 release license are preserved.

## Citation Notes

- The canonical dataset file is `cusp_v1.4.csv`.
- The master bibliography file is `cusp_sources_v1.4.bib`.
- To extract only the entries you need from a filtered CUSP table, run:

```bash
python -m cusp.citations --input cusp_v1.4.csv --master-bib cusp_sources_v1.4.bib --output references.bib
```

Run from the downloaded bundle directory. For a study, replace `--input` with your final filtered table.
