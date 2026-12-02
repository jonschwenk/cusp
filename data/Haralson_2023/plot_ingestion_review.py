"""Plot all 27 station-level source means once; no spatial or temporal aggregation."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
rows=list(csv.DictReader((HERE/'processed_haralson_2023.csv').open(encoding='utf-8')))
fields=['site_id','lat','lon','date','thaw_depth','pf_depth','quality_flag_summary_statistic','horizontal_uncertainty_m']
with (HERE/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows({k:r[k] for k in fields} for r in rows)
fig,ax=plt.subplots(figsize=(8,7))
s=ax.scatter([float(r['lon']) for r in rows],[float(r['lat']) for r in rows],c=[float(r['thaw_depth']) for r in rows],cmap='viridis',s=65,edgecolors='black',linewidths=.5)
ax.set(xlabel='Longitude (WGS84 degrees)',ylabel='Latitude (WGS84 degrees)',title='ASTAR 2022: 27 frozen-endpoint probe observations\n28 July–7 August 2022; source locations approximately ±10 m')
ax.set_aspect(1/__import__('math').cos(__import__('math').radians(70.9)))
ax.grid(alpha=.25);fig.colorbar(s,ax=ax,label='Seasonal thaw depth (cm)')
fig.text(.5,.025,'All 27 stations shown once; auger values are source means of 3 probes.\nFrozen-ground state interpreted with PA; exact permafrost depth is not assigned.\nNo records omitted. Basemap-free geographic validation; DGGS RDF 2023-12.',ha='center',fontsize=9)
fig.tight_layout(rect=(0,.1,1,1));fig.savefig(HERE/'validation_map.png',dpi=180);plt.close(fig)
