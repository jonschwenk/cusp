# Palmtag 2022 pedons — issue54

271 individually located observations remain eligible for review:202 measured permafrost boundaries,33 presence bounds and 36 bounded non-detections.69 also have separate thaw depths. Depths and bounds are cm. The processor audits all 651 pedons and removes50 proven native Lena copies already retained in CUSP.

The coordinate rule holds30 otherwise usable observations:14 Abisko T11/T12 profiles,one Herschel profile absent from the original pedon inventory,and 15 Tulemalu profiles sharing a study-area point. No area center is substituted. Original47-pedon Abisko data were checked and do not contain missing T11/T12 positions. The source-coordinate strings and specific hold decisions remain in `processing_audit.csv`.

38 Herschel positions remain eligible: exact native pedon IDs link to eleven constructed subpedon coordinates representing each one physical pit. Their centroid locates that pit; it is not a study-area representative or eleven independent observations.86 other retained positions use explicit native UTM zones with datum uncertainty flagged; two Aktru positions are degrees/minutes recodings.

Originals: [Bolin pedon archive](https://doi.org/10.17043/palmtag-2022-pedon-1),[methods paper](https://doi.org/10.5194/essd-14-4095-2022),[original Herschel pits](https://doi.org/10.1594/PANGAEA.927861),[Abisko positions checked](https://doi.org/10.1594/PANGAEA.887418). Pinned original bytes remain unchanged. ODC-By archive and contributor CC BY terms remain evidence for maintainer review; release clearance stays `needs_review`.

The remaining350 non-coordinate exclusions are50 copies,279 without usable PF state/boundary,14 qualified boundaries,one conflicting state,four nonpositive limits,and two without collection-year linkage. Dates preserve source precision; campaign year/date ranges are flagged rather than treated as exact field days. Raw field units distinguish frozen active layer from permafrost. See processor header and audit for each interpretation.

Reproduce: `python data/Palmtag_2022/process_palmtag_2022.py`,then `python scripts/plot_source_review.py data/Palmtag_2022`. `validation_plot_data.csv` and `validation_map.png` describe only the 271 current eligible observations; `validation_statistics.json` records exact counts. `pre_coordinate_rule_*` preserves historical outputs; these are not eligible input.
