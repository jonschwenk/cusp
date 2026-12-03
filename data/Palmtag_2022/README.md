# Northern soil pedons — issue 54

**301 field observations are staged for review**, rather than holding the entire
651-profile collection because two columns have the same name. This includes
216 measured permafrost boundaries (20–147 cm), 33 observations that confirm
permafrost within a sampled interval, and 52 non-detections with measured depth
limits. Of the boundaries, 71 also report a separate seasonal thaw front
(15–80 cm). All depths and limits are in centimetres. The source stays
`needs_review`; no soil-carbon prediction grids are ingested.

Three examples explain the interpretation:

- **AD T1-3:** the ground is thawed to 28 cm, while the reported top of permafrost
  is 80 cm. Frozen material between those depths belongs to the active layer.
  CUSP preserves `thaw_depth=28`, `pf_depth=80`. Treating both source columns as
  the same measurement would lose that distinction.
- **AB-T3-03:** no permafrost was found before bedrock at 3.5 cm. CUSP keeps
  `pf_observed=0`, `obs_limit=3.5`, and empty detected-depth columns, with LB/PB/RO
  flags. This remains useful without a claim about ground below the rock.
- **SP-T1-01:** an original sample is explicitly labeled PF and extends to
  140 cm. It proves permafrost was encountered by that depth; it does not give
  the exact upper boundary. CUSP stores presence with `obs_limit=140`, UB,
  and empty exact-depth fields. The original raw sample-row number is preserved.

The complete accounting is in `processing_audit.csv` and
`validation_statistics.json`:

| Outcome | Profiles | Reason |
|---|---:|---|
| Retained measured PF boundary | 216 | One numeric PF field, or both agree |
| Retained PF presence bound | 33 | 31 original PF sample intervals plus 2 recovered original Herschel PF bounds |
| Retained bounded non-detection | 52 | 49 explicit no_pf plus 3 reported `>depth` limits |
| Already in CUSP | 50 | Same native event, day, coordinates, original provider and measurement |
| No explicit usable PF state/boundary | 279 | Carbon samples or seasonal frost alone do not establish PF state or a non-detection |
| Boundary still qualified | 14 | Zackenberg question marks without independent original PF evidence |
| Contradictory state | 1 | AB-T1-02 says no_pf but original sample units include PF |
| No positive observation limit | 4 | Explicit no_pf with zero collected depth; bedrock alone does not locate PF below it |
| Missing actual collection-year linkage | 2 | Zackenberg Site 4B and Site 6B; dates not recovered |

The harmonized sample column called `PF (0=no;1=yes)` cannot safely fill every
blank. For AD T1-3 it already marks a 9–18 cm sample as 1 despite the explicit
80 cm permafrost boundary. The original Major Unit distinguishes PF from frozen
AL and seasonal fronts; only its unambiguous PF labels establish the additional
presence bounds. Two Herschel question-mark cases are recovered independently:
the original contributor explicitly defines its eleven within-pit depths as the
permafrost boundary. HE-T3-4 has values 35–38 cm, so CUSP keeps presence by 38 cm;
HE-T3-5 has 39 cm throughout, retained as a conservative presence bound by 39 cm.
No exact boundary is forced from the contradictory compilation fields.
Blank state fields are not converted into absences. The 279
records are audited rather than silently discarded; none were omitted for reuse.

The **50 Lena copies are proven by native identity**, not proximity. For example,
KU-T1-07 is the same named 2013-08-23 event in the original Siewert dataset and
ALLena. ALLena retains the original 37 cm single observation, which matches the
second PF column here; the other column says 64 cm. The shared original provider
is PANGAEA.862959. `native_duplicate_proof.csv` records all comparisons and the
0.00002-degree rounding tolerance. Six other Lena exposure profiles remain;
nearby same-day ALLena points are not the same named events and are retained.
The full baseline screen checks 66 existing source files. CALM, MyThaw, NCSS,
Obu, Talucci and ALLena share some study areas; geographic proximity alone
caused no deletion.

Coordinate recovery added substantial usable data. Eighty-six retained profiles
use their explicitly reported native UTM zone, with a flag for the compilation's
unspecified datum. Aktru coordinates are degrees/decimal minutes. Thirty-eight
Herschel positions were recovered from the original contributor's exact pedon
IDs; its eleven constructed subpedons provide one representative pit centroid,
not eleven independent observations. This also avoids copying obvious malformed
compilation coordinates. The original documents NAD83/UTM 7N, EPSG26907.

**15 observations have especially coarse support:** 14 Abisko profiles use the
archive's explicitly supplied `Abisko, Sweden` area coordinate, 68.2 N, 18.5 E;
one Herschel profile uses its supplied study-area coordinate. The Abisko point
is roughly 20–30 km from many surveyed profiles and is not a recovered pedon
position. These rows are marked CS/CI/CF, preserve the source coordinate string
and named support, and have unquantified location uncertainty. The original
47-pedon Abisko table was checked but does not contain the missing T11/T12 IDs.
All 15 Tulemalu records also share their original supplied coordinate, marked CS.
The map shows these shared positions once and reports their record counts.

Dates keep their actual precision. Full day dates remain unchanged; explicit
ranges and month/year dates use their range midpoint with DA/DS and stored
earliest/latest dates. The original Herschel contributor establishes **2015**,
recovering the missing year for rows such as `24-Jul`. Wholly blank Herschel
dates use a year-only index, **2015-07-02**, preserving January–December bounds;
that index is not an observed July visit. The source's actual field sampling was
summer. Zackenberg Site 4B/6B remain for review because the related primary
studies combine 2009/2012/2013 campaigns and no dated crosswalk for those two
specific records was recovered. Publication years were never used as field dates.

Primary sources and reuse facts:

- [Original pedon archive](https://doi.org/10.17043/palmtag-2022-pedon-1):
  Palmtag, Obu, Kuhry, Siewert, Weiss and Hugelius (2022), Bolin Centre Database,
  version 1. The archive states Open Data Commons Attribution (ODC-By).
- [Methods paper](https://doi.org/10.5194/essd-14-4095-2022), especially section
  2.2 and Table 1: field pits/probes/cores and original contributor references;
  CC BY 4.0. Its original sample intervals establish centimetre units.
- [Original Herschel contributor](https://doi.org/10.1594/PANGAEA.927861):
  Siewert, Lantuit, Richter and Hugelius (2021); native coordinates, year and
  dictionary; CC BY 4.0. Its virtual carbon subpedons are not additional records.
- [Abisko original table checked](https://doi.org/10.1594/PANGAEA.887418):
  CC BY 3.0. It does not recover the 14 missing exact pedon locations.
- [Zackenberg contributor study](https://doi.org/10.5194/tc-12-1735-2018):
  field dates and site map checked for the remaining two undated records.

Reuse facts are provided for the maintainer's executive decision; they did not
prevent extraction. `source_evidence.json` records the evidence trail.
`input_sha256.json` pins unchanged archive and original contributor bytes.
The existing ALLena repository table used for copy proof is pinned in its LF
representation, because Git may check that baseline text file out with CRLF on
Windows. Only its line endings are normalized for the digest; its contents and
the baseline file itself remain unchanged. All newly retrieved inputs keep
byte-for-byte checksums.

Reproduce from the repository root:

```powershell
./runs/python.ps1 data/Palmtag_2022/process_palmtag_2022.py
./runs/python.ps1 scripts/audit_source_overlap.py data/Palmtag_2022
./runs/python.ps1 scripts/plot_source_review.py data/Palmtag_2022
./runs/python.ps1 -m unittest tests.test_palmtag_2022
```

`validation_map.png` shows retained support, distinct depths and bounds.
`validation_plot_data.csv` contains the exact plotted values and record counts.
Map code is `scripts/plot_source_review.py`. `processing_audit.csv` accounts for
all 651 raw pedons, including every remaining scientific question individually.
