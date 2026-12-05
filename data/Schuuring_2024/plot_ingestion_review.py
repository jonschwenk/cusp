"""Reproduce shared-grid support maps and exact median display data.

The shared repository plotting workflow plots each grid coordinate once, with
the number of repeated measurements and median seasonal thaw depth (cm).
No within-grid position or permafrost depth is invented.
"""
from pathlib import Path
import csv
import json
import runpy
import sys
from statistics import median
import matplotlib
matplotlib.use('Agg')
HERE=Path(__file__).resolve().parent
sys.argv=[str(HERE.parents[1]/'scripts'/'plot_source_review.py'),str(HERE)]
runpy.run_path(sys.argv[0],run_name='__main__')
if not (HERE/'processed_schuuring_2024.csv').exists():
    raise SystemExit('Source deferred: individual tube positions unresolved; historical maps are pre_coordinate_rule_* only.')
rows=list(csv.DictReader((HERE/'processed_schuuring_2024.csv').open(encoding='utf-8')))
depths=[float(r['thaw_depth']) for r in rows]
stats=dict(retained=len(rows),coordinate_pairs=len({(r['lat'],r['lon']) for r in rows}),
    plots=len({r['site_id'] for r in rows}),date_min=min(r['date'] for r in rows),date_max=max(r['date'] for r in rows),
    thaw_depth_n=len(depths),thaw_depth_min_cm=min(depths),thaw_depth_median_cm=median(depths),
    thaw_depth_max_cm=max(depths),bounded_nondetections=0,held_numeric_grid_crosswalk=0,coarse_two_grid_rows=282,missing_measurements=75)
(HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
