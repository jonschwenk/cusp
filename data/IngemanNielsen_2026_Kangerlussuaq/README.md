# Kangerlussuaq Historical Borehole Database

Primary dataset: https://doi.org/10.11583/dtu.33328359.v1 . Original workbook verified against FigshareMD5 and protected by SHA256. Needs maintainer review; CC BY4.0.

112observations staged from160investigations:56 seasonal thaw depths,55 contextual presence bounds,1 bounded non-detection.48held:38without positive frozen detection,6without coordinates,2uncertain detections,2without dates. Six coordinate failures also lack usable thermal information.

Individual locations are supplied inGR96/UTM22N, including reconstructed station/offset and map positions. Report PDF17 documents methods;±2m applies georeferenced maps, not every location.

Dates use drilling-range midpoints where exact observation day is unknown (DA/DS). KAN2005-01 uses the report’s explicit29July2005 observation date. Original drilling bounds are preserved.

The maintainer downloaded the technical report after automated403responses. Its SHA256, URL and factual row-specific interpretation are in report_interpretation.json; full report is not redistributed. PDF63/68 confirm the2016-02/03 thaw depths580/340cm previously ambiguous in workbook. PDF51/55/103 show2005-04 is saline cryotic ground with no physical frozen boundary;170cm stays provenance only, with contextual thermal presence bounded by the assessed500cm profile. Winter uppermost frozen observations remain presence bounds, never summer ALT.

Reproduce processor and maps using scripts/plot_source_review.py; baseline audit scripts/audit_round3_engineering.py accepts the pre-batch84711-row CSV.
