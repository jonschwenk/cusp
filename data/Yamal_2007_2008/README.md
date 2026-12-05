# Yamal Transect thaw-depth summaries, 2007–2008

Prepared for [CUSP issue #58](https://github.com/jonschwenk/cusp/issues/58).
The pinned source is PANGAEA dataset [10.1594/PANGAEA.842691](https://doi.org/10.1594/PANGAEA.842691), licensed CC BY 3.0. It cites Walker et al. (2009), Table 22. The processor checks the archived TSV's MD5 and SHA-256 before reading it.

Run from repository root with the CUSP runtime:

```powershell
python data/Yamal_2007_2008/process_yamal_2007_2008.py
python data/Yamal_2007_2008/plot_ingestion_review.py
```

## Processing and review

The table contains 49 relevé rows. Its two same-named thaw-depth columns contain 37 positive numeric values, five explicit zeros, and 56 blank cells (including 11 rows blank in both fields). PANGAEA's table note states that relevés 40–44 give mean thaw depths as `NSC/Inter`; the processor retains each side as a separate summary at the same reported coordinate and does not average them. The original Walker et al. report, Table 22 and Appendix C, identifies NSC and Inter as distinct microsite classes. The values are active-layer thaw depths in cm, measured with a 2 m steel probe (Walker et al. 2009, Methods).

The five zeros in Table 22 are excluded. Walker et al. (2009), Table 20, lists positive thaw-depth means for the same Vaskiny Dachi 3 relevés 35–39. Since the source does not explain this conflict, the processor does not replace or reinterpret the zeros. Eleven rows with both fields blank are also excluded. Thus 37 positive summary values are retained; `pf_depth` and `obs_limit` remain blank. Raw table dates span 2007-08-06 through 2008-08-23; retained observations span 2007-08-08 through 2008-08-23 because the 2007-08-06 Nadym1 rows have no thaw-depth value.

Coordinates and dates are taken as published per relevé. The source-level overlap screen found nearby CALM Nadym grid points at distinct coordinates and/or dates, but no confirmed same-event duplicate. Rows from Nadym2 and VaskinyDachi1–3 are marked `quality_flag_possible_duplicate_or_overlap` for this shared monitoring-area context; no rows were removed by proximity.

`processing_audit.csv` accounts for every positive, zero, or missing input field. `review_plot_data.csv` is the exact input to `plot_ingestion_review.py`, which recreates `yamal_2007_2008_review.png`. Clearance remains `approved`.

The batch coordinator also provides `validation_map.png` with its exact
`validation_plot_data.csv`, reproduced using
`python scripts/plot_source_review.py data/Yamal_2007_2008`. It draws one point
per source coordinate pair and uses a median only for display where microsite
summaries share a position; all 37 individual summaries remain in the ingestion.
The baseline-wide screen in `overlap_review.csv` also identifies nearby
Streletskiy observations; neither CALM nor Streletskiy has a same-date candidate
within 5 km. These distances are review leads, never a deletion rule.

### References

- Walker, D. A. et al. (2009). *Yamal Transect: vegetation, soil and site characteristics*. PANGAEA Table 22, [dataset DOI](https://doi.org/10.1594/PANGAEA.842691), CC BY 3.0.
- Walker, D. A. et al. (2009). *Yamal Expedition Report*, Table 20, Table 22, Appendix C, [report PDF](https://www.geobotany.uaf.edu/library/reports/WalkerDA2009_yamal_dr090401.pdf).

## Maintainer decision — 5 December 2026

[Issue #58 approval](https://github.com/jonschwenk/cusp/issues/58#issuecomment-7443097345): Ingest, but leave out recommended exclusions from ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
