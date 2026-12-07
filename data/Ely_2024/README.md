# Ely 2024 ground observations — issue65

**58 observations approved for ingestion**, under the
[7December2026 maintainer decision](https://github.com/jonschwenk/cusp/issues/65#issuecomment-7487487589):
“Approved for ingestion; do not include the four coordinate-held groups.”
The four missing-coordinate groups remain held, and the five rocky-stream
groups remain separately excluded. Release clearance is `approved`.

## What “group” means — maintainer follow-up, 5 December 2026

The original `Co-locatedSamples` dictionary says that a **single thaw
measurement** was recorded for leaf samples from the same plant or nearby
plants, then copied into each leaf-sample row. We remove those explicit copies;
we do not average independent thaw measurements or assign several independent
probe locations to a shared site center. Across the full inventory, 58 groups
have one leaf row, seven have two and two have three: 78 leaf rows represent
67 original ground measurements.

For example, BNL21838 and BNL21840 both report the same **83 cm** measurement
on **18 July 2023**, and each explicitly lists the other as co-located. CUSP
keeps one 83 cm observation and the surveyed position of its co-located sample,
preserving both leaf IDs and the GPS source ID in the output. The dictionary
does not claim independent thaw probes at each leaf position, so these are
not two separately located depths to be combined.

The four groups without any surveyed member stay held, and five rocky-stream
groups remain excluded. The remaining **58 observations at 58 coordinate pairs**
have individually supported measurement locations. The maintainer's conditional
rejection of lumped independent observations therefore does not apply. The
maintainer reviewed this clarification and subsequently approved the58
supported observations while explicitly excluding the four coordinate holds.

58 ground-measurement groups remain eligible:56 measured thaw depths and two bounded non-detections at 120 cm. Explicit co-located leaf sample IDs identify copies of one physical ground observation; the processor groups them once per date and joins an actual sample dGPS position. Shared positions of explicitly colocated samples are acceptable.

Four groups lack any surveyed colocated member and are held:one measured depth and three 120-cm bounds. The former Teller_M27 sample-coordinate median is removed; it did not locate those groups. Five rocky-stream groups remain excluded for unresolved frozen-ground versus substrate/reference semantics. Thus78 leaf rows form67 ground groups=58 eligible+4 coordinate holds+5 rocky-stream exclusions.

The dictionary defines120 as greater than120 cm, represented with `pf_observed=0,obs_limit=120`,empty exact depths,and LB. Use the actual covariate dates; preserve GPS dates and horizontal precision separately.

[Original ESS-DIVE/NGEE Arctic package](https://doi.org/10.15485/2341585) declares CC BY4.0. Original CSVs,dictionaries and metadata remain pinned and checked. The maintainer approved the documented58-observation subset; this does not create an upstream license or publish a new CUSP version.

Reproduce: `python data/Ely_2024/process_ely_2024.py`,then `python scripts/plot_source_review.py data/Ely_2024`. The audit accounts for all 67 groups. Current validation outputs show58 eligible groups; `pre_coordinate_rule_*` files preserve historical outputs. Revisit the four held groups if individual source GPS or documented geometry becomes available.
