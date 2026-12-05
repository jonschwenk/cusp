# Iqaluit: seven verified holes

Seven native holes are retained: four non-detections to individual 270–370 cm bottoms, plus three contextual permafrost detections with unknown boundary depths. Investigation bottoms for the detections are 490, 550 and 1160 cm. Only September 2022 is reported; September 15 is a flagged representative date, not an observed day. The nine printed profiles represent eight native IDs: a shallow BH22-05 print repeats the ID and is not counted again, while the deeper BH22-05 profile independently records frost and agrees with the report summary. BH22-06 describes frost as possible/likely; it remains in the audit with coordinates but no supported binary state. Frozen material is contextual permafrost evidence (PA); air-blast drilling may melt it. Appendix A expressly calls for Stantec/client consent for third-party use; this restriction is reported for the maintainer decision and does not prevent staging the usable factual extraction. Reuse terms remain as documented; the maintainer approved the staged subset. No complete report or imagery is redistributed.

Original report: [iqaluit2022.pdf](https://iqaluit.ca/sites/default/files/attachments/720060_-_lower_sewer_-_2024-rft-066_-_part_vi_-_reportspdf_0.pdf). The source provenance JSON pins the original SHA-256. Run `python retrieve_original.py /temporary/path/report.pdf` for independent page checks; the original report is not required to rebuild the compact factual extraction.

Rebuild: `python process_stantec_2023_iqaluit.py`, then `python plot_validation.py`. Run `python scripts/audit_source_overlap.py data/Stantec_2023_Iqaluit` from the repository root for the baseline overlap screen. No records are removed solely for proximity. Review map points show observation state and investigation reach separately. `validation_plot_data.csv` is the exact plotted data.

Original bibliographic authorship is the named engineering company; dates in the source key describe the report, while canonical dates describe fieldwork. All source facts retain native hole identifiers. Final reuse clearance belongs to the maintainer.

Locations: PDF p22 is rendered by Poppler at 130 dpi, 2210×1430 pixels. `coordinate_controls.csv` records four manually identified roof centers plus an independent fifth check in that image and the public Esri World Imagery mosaic. `imagery_georeference.json` supplies all nine original tile URLs and exact EPSG:3857 origin/resolution. Fit residuals are under 2 m and independent check under 10 m; `coordinate_fit.json` records actual values. A conservative 25 m analyst uncertainty is used for all recovered symbols, rather than source survey accuracy. The digitized lift-station center independently agrees with the report site coordinate 63.74542, -68.52299 within a few metres. Recovered positions distinguish each hole; no relative offsets or borehole locations are invented. Copyrighted imagery is a retrieval-only review input.

## Maintainer decision — 5 December 2026

[Issue #71 approval](https://github.com/jonschwenk/cusp/issues/71#issuecomment-7442990674): Approved 7 obs for ingestion.

The staged subset is approved; excluded or deferred records remain outside it.
Approval does not change the recorded reuse terms or create a new CUSP release.
