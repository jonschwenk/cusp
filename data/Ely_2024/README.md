# Ely 2024 ground observations — issue65

58 ground-measurement groups remain eligible:56 measured thaw depths and two bounded non-detections at 120 cm. Explicit co-located leaf sample IDs identify copies of one physical ground observation; the processor groups them once per date and joins an actual sample dGPS position. Shared positions of explicitly colocated samples are acceptable.

Four groups lack any surveyed colocated member and are held:one measured depth and three 120-cm bounds. The former Teller_M27 sample-coordinate median is removed; it did not locate those groups. Five rocky-stream groups remain excluded for unresolved frozen-ground versus substrate/reference semantics. Thus78 leaf rows form67 ground groups=58 eligible+4 coordinate holds+5 rocky-stream exclusions.

The dictionary defines120 as greater than120 cm, represented with `pf_observed=0,obs_limit=120`,empty exact depths,and LB. Use the actual covariate dates; preserve GPS dates and horizontal precision separately.

[Original ESS-DIVE/NGEE Arctic package](https://doi.org/10.15485/2341585) declares CC BY4.0. Original CSVs,dictionaries and metadata remain pinned and checked. Release clearance stays `needs_review`.

Reproduce: `python data/Ely_2024/process_ely_2024.py`,then `python scripts/plot_source_review.py data/Ely_2024`. The audit accounts for all 67 groups. Current validation outputs show58 eligible groups; `pre_coordinate_rule_*` files preserve historical outputs. Revisit the four held groups if individual source GPS or documented geometry becomes available.
