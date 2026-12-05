"""Plot 27 measured thaw depths and two separately symbolized presence bounds."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
rows=list(csv.DictReader((HERE/'processed_haralson_2023.csv').open(encoding='utf-8')))
fields=['site_id','lat','lon','date','thaw_depth','pf_depth','obs_limit','method','quality_flag_upper_bound_presence','quality_flag_summary_statistic','horizontal_uncertainty_m']
with (HERE/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows({k:r[k] for k in fields} for r in rows)
fig,ax=plt.subplots(figsize=(8,7))
probes=[r for r in rows if r['thaw_depth']]
bounds=[r for r in rows if r['obs_limit']]
s=ax.scatter([float(r['lon']) for r in probes],[float(r['lat']) for r in probes],c=[float(r['thaw_depth']) for r in probes],cmap='viridis',s=65,edgecolors='black',linewidths=.5,label='27 measured seasonal thaw depths')
ax.scatter([float(r['lon']) for r in bounds],[float(r['lat']) for r in bounds],marker='^',color='crimson',s=100,edgecolors='black',linewidths=.5,label='2 logged-ice presence bounds')
for r in bounds:ax.annotate(r['site_id']+'\n≤'+r['obs_limit']+' cm',(float(r['lon']),float(r['lat'])),xytext=(8,8 if r['site_id']=='22HAH001' else -25),textcoords='offset points',fontsize=8)
ax.legend(loc='lower right',fontsize=8)
ax.set(xlabel='Longitude (WGS84 degrees)',ylabel='Latitude (WGS84 degrees)',title='ASTAR 2022: 29 individually located field observations\n28 July–7 August 2022; source locations approximately ±10 m')
ax.set_aspect(1/__import__('math').cos(__import__('math').radians(70.9)))
ax.grid(alpha=.25);fig.colorbar(s,ax=ax,label='Seasonal thaw depth (cm)')
fig.text(.5,.025,'27 probe depths (17 source means of 3); 2 auger logs show ice within 225/276 cm.\nTriangles show investigation bounds, not measured permafrost boundaries.\nPA retained; no records omitted. Basemap-free validation; DGGS RDF 2023-12.',ha='center',fontsize=9)
fig.tight_layout(rect=(0,.1,1,1));fig.savefig(HERE/'validation_map.png',dpi=180);plt.close(fig)
depths=sorted(float(r['thaw_depth']) for r in probes)
stats=dict(retained=len(rows),coordinate_pairs=len({(r['lat'],r['lon']) for r in rows}),date_min=min(r['date'] for r in rows),date_max=max(r['date'] for r in rows),bounded_nondetections=0,presence_only=0,presence_with_upper_bound=len(bounds),thaw_depth=dict(n=len(depths),min_cm=min(depths),median_cm=depths[len(depths)//2],max_cm=max(depths)),pf_depth=dict(n=0,min_cm=None,median_cm=None,max_cm=None),obs_limit=dict(n=len(bounds),min_cm=225.0,median_cm=250.5,max_cm=276.0))
(HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
