# SMALT source update — issue94

**The maintainer-supplied CSV is verified against NASA's SHA-256 and byte size.**
It contains529,862 raw rows and224,200 numeric thaw depths. This is an update of
`Moore_et_al_2025`, not another ingestion of the same synthesis.

The updated source contains **20,278 observations**:18,940 historical records
preserved unchanged plus **1,338 eligible additions** (914 AlaskaTundraFire,
104 Eight Mile Lake,320 Scotty Creek). Five previous survey-line coordinate
means fail individual-location support;253 matching Rocha point representations
have conflicting event dates and are also held. No double-counted Rocha branch
is appended, no old records outside those five location failures are changed,
and no published exports are rewritten. The maintainer
[approved ingestion on7December2026](https://github.com/jonschwenk/cusp/issues/94#issuecomment-7487418016),
explicitly holding back253+5 records. Updated clearance is `approved`; the
existing approval is also preserved separately in its protected snapshot.

The6December validation report records the pre-approval audit. The separate
[approval validation](approval_validation.json) records the7December finalization
and confirms that approval did not change any observation values or exclusions.

The working CUSP build should contain **84,711 observations from78 sources**.
Exactly2,162 are additions relative to v1.4:824 from the earlier review batch
and1,338 from this archive refresh. The existing4,556 coordinate deferrals and
the five named Rocha means remain outside working canonical data; all82,549
other published observations are protected. No version or release is created.

See the [source-specific review and reproduction instructions](https://github.com/jonschwenk/cusp/blob/review/dataset-sources-2026-12-02/data/Moore_et_al_2025/README.md),
[scientific evidence review](source-semantics.md),
[full-field raw snapshot comparison](raw_snapshot_comparison.json),
[native ALT-event comparison](ALT_event_comparison.json),
[normalization-sensitive event/date comparison](scientific_event_comparison.json),
[provider date-correction audit](date_correction_audit.csv), and
[validation results](validation_results.json).

Raw-row comparisons are deliberately separate from processed-observation yield.
They include ancillary metadata, quoting and floating serialization changes;
an unmatched raw string is not automatically a new event. A970-row increase in
numeric ALT values does not determine the1,338-observation yield, because older
previously undated observations became usable as well.
