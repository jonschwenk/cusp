"""Reproduce state/limit review map; distinguish point versus corridor support."""
from pathlib import Path
import csv,math
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
HERE=Path(__file__).resolve().parent
def main():
    rows=list(csv.DictReader((HERE/'processed_dowl_2009_haines.csv').open(encoding='utf-8')))
    fields=['site_id','lat','lon','date','pf_observed','obs_limit','thaw_depth','pf_depth','coordinate_support','estimated_horizontal_support_radius_m']
    with (HERE/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fields,extrasaction='ignore',lineterminator='\n');w.writeheader();w.writerows(rows)
    points=[r for r in rows if r['quality_flag_coord_site_level']=='False'];shared=[r for r in rows if r['quality_flag_coord_site_level']=='True']
    fig,axes=plt.subplots(1,2,figsize=(12,6))
    axes[0].scatter([float(r['lon']) for r in points],[float(r['lat']) for r in points],s=30,c='#b44d2d',label='8 approximate original-map positions')
    axes[0].scatter(float(shared[0]['lon']),float(shared[0]['lat']),s=170,marker='s',facecolors='none',edgecolors='#704090',label='87 records: shared corridor support')
    axes[0].annotate('DOT milepost 14: corridor reference\n20 km support; not 87 hole positions',(float(shared[0]['lon']),float(shared[0]['lat'])),xytext=(-175,15),textcoords='offset points',fontsize=8)
    axes[0].legend(fontsize=7,loc='center left');axes[0].set_title('95 bounded non-detections\n9 support coordinates')
    dots=axes[1].scatter([float(r['lon']) for r in points],[float(r['lat']) for r in points],c=[float(r['obs_limit']) for r in points],cmap='viridis',s=45)
    for r in points:axes[1].annotate(r['site_id'],(float(r['lon']),float(r['lat'])),xytext=(3,3),textcoords='offset points',fontsize=7)
    fig.colorbar(dots,ax=axes[1],label='Investigated bottom (cm)');axes[1].set_title('Eight recovered hole locations\nIndividual investigation limits')
    for ax in axes:
        ax.set_xlabel('Longitude (WGS84)');ax.set_ylabel('Latitude (WGS84)');ax.grid(alpha=.2);ax.ticklabel_format(useOffset=False,style='plain')
        ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(5));ax.set_aspect(1/math.cos(math.radians(59.35)))
        ax.margins(x=.12,y=.12)
    fig.suptitle('DOWL_2009_Haines: no permafrost found down to measured borehole bottoms')
    fig.text(.06,.025,'Exact thaw/PF depths remain unknown. Shared corridor support must not be interpreted as individual borehole locations.',fontsize=8)
    fig.tight_layout(rect=(0,.06,1,.95));fig.savefig(HERE/'validation_map.png',dpi=170);plt.close(fig)
if __name__=='__main__':main()
