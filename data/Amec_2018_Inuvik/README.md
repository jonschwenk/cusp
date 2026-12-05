# Inuvik and Mackenzie Road: ten boreholes

All ten June 2017 boreholes are retained: nine frozen-ground detections and one non-detection to 330 cm. Presence relies on the report interpreting the frozen intervals as permafrost, flagged PA. No exact thaw or permafrost boundary is assigned. The other hole bottoms range from 290 to 800 cm and describe investigation reach, not permafrost depth. The measured bottoms, exact dates, table coordinates and original page numbers are in extracted_boreholes.csv. Coordinates use the explicit NAD83 / UTM zone 8 table on PDF p70; the inconsistent log-template 3TM label is documented in the processor. The original report uses client/project reliance terms, gives no general open license, and is not republished here. Reuse terms remain as documented; the maintainer approved the staged subset.

Original report: [inuvik2017.pdf](https://registry.mvlwb.ca/Documents/G24X003/GNWT-INF%20-%20Dempster%20Culverts%20km%20266.1%20-%20Design%20Memo%20-%20Jul12_24.pdf). The source provenance JSON pins the original SHA-256. Run `python retrieve_original.py /temporary/path/report.pdf` for independent page checks; the original report is not required to rebuild the compact factual extraction.

Rebuild: `python process_amec_2018_inuvik.py`, then `python plot_validation.py`. Run `python scripts/audit_source_overlap.py data/Amec_2018_Inuvik` from the repository root for the baseline overlap screen. No records are removed solely for proximity. Review map points show observation state and investigation reach separately. `validation_plot_data.csv` is the exact plotted data.

Original bibliographic authorship is the named engineering company; dates in the source key describe the report, while canonical dates describe fieldwork. All source facts retain native hole identifiers. Final reuse clearance belongs to the maintainer.

## Maintainer decision — 5 December 2026

[Issue #70 approval](https://github.com/jonschwenk/cusp/issues/70#issuecomment-7442997113): Approve 10 obs for ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
