# McLaren herbivory experiment — deferred for individual probe positions

Zero observations are eligible. The processor preserves 1238 otherwise usable probe readings in `deferred_observations.csv`,with canonical latitude/longitude blank. All 1320 raw rows remain audited:1238 coordinate holds,60 missing depths and 22 underwater-reference cases. Repeated dates and treatment identities remain intact.

The three original EML records supply nine experiment-site points. Ten replicate probes span a10-m transect within each treatment,but treatment/replicate anchors,bearings and point maps are absent. No original per-probe position can be recovered from site points alone. Source-site coordinates remain provenance fields; they are not canonical observation positions.

Originals: [Nome](https://doi.org/10.18739/A2S17SV3G),[Toolik](https://doi.org/10.18739/A2WS8HN8S),[Utqiagvik](https://doi.org/10.18739/A21J97948). All original CSV/EML pairs and DOI records remain pinned; CC0 terms do not resolve coordinates. Positive values are surface-to-frozen-soil probe depths in cm; actual field dates2018–2022 remain unchanged.

Run `python data/McLaren_2024_Herbivory/process_mclaren_2024_herbivory.py`. It writes deferred extraction and audit,never `processed_*.csv`; clearance is `deferred`. `pre_coordinate_rule_*` preserves historical output/maps and must not be used as eligible observations. Revisit when actual probe positions or defensible original mapped/documented geometry becomes available.
