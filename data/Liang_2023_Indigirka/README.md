Liang_2023_Indigirka

Run `./runs/python.ps1 data/Liang_2023_Indigirka/process_liang_2023_indigirka.py` from the repository, then run `./runs/python.ps1 data/Liang_2023_Indigirka/plot_ingestion_review.py`.

Original bytes, retrieval URLs, dates and checksums are in input_manifest.json. Source-specific processing and clearance are in the structured processor header. The row audit and stats are reproducible outputs. LOCATION_RECOVERY.md records the individual-position decision and primary evidence. citation.bib contains the dataset citation.

All observations are deferred. No processed_*.csv is emitted. Recovered factual extraction is retained in deferred_observations.csv, outside canonical build patterns.
