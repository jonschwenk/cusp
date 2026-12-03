"""Source review map with actual campaign uncertainty visible in the figure."""
import csv
from math import cos,radians
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

HERE=Path(__file__).resolve().parent

def main():
    with (HERE/'processed_schneider_2021_mongolia.csv').open(encoding='utf-8') as stream:
        rows=list(csv.DictReader(stream))
    fields=['site_id','lat','lon','pf_observed','thaw_depth','pf_depth','obs_limit','date',
            'source_date_earliest','source_date_latest','source_possible_campaign_years','source_field_season']
    with (HERE/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fields,lineterminator='\n');writer.writeheader()
        writer.writerows({k:r[k] for k in fields} for r in rows)
    fig,axes=plt.subplots(1,3,figsize=(16,6))
    scale=cos(radians(sum(float(r['lat']) for r in rows)/len(rows)))
    for ax,quantity,title in zip(axes,[None,'pf_depth','obs_limit'],
                                ['All 54 field profiles','22 reported permafrost boundaries','32 non-detections: observed depth limits']):
        ax.scatter([float(r['lon']) for r in rows],[float(r['lat']) for r in rows],c='#d4d8dc',s=25,edgecolor='#243443',linewidth=.4)
        selected=rows if quantity is None else [r for r in rows if r[quantity]]
        color='#287f8e' if quantity is None else [float(r[quantity]) for r in selected]
        dots=ax.scatter([float(r['lon']) for r in selected],[float(r['lat']) for r in selected],c=color,s=36,
                        **({} if quantity is None else {'cmap':'viridis'}),edgecolor='#243443',linewidth=.5)
        if quantity is not None:fig.colorbar(dots,ax=ax,fraction=.045,pad=.035,label='cm below ground surface')
        ax.set_title(title,fontsize=11);ax.set_xlabel('Longitude (WGS84 degrees)');ax.set_ylabel('Latitude (WGS84 degrees)')
        ax.set_aspect(1/scale);ax.grid(alpha=.2)
        ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.ticklabel_format(useOffset=False,style='plain')
    fig.suptitle('Central Mongolia: 54 original soil profiles, 54 published coordinate pairs',fontsize=14,y=.97)
    fig.subplots_adjust(bottom=.25,top=.84,wspace=.42,left=.065,right=.96)
    fig.text(.065,.12,'Actual field season: July/August 2017 or 2018; individual profile year unknown. Uncertainty bounds: 2017-07-01 to 2018-08-31.',fontsize=10)
    fig.text(.065,.075,'2018-01-30 is an assigned midpoint index (DA/DS), not a winter field visit. Boundary depths are field observations, not established annual maxima.',fontsize=9)
    fig.text(.065,.035,'A non-detection ends at its measured profile bottom, including bedrock; it does not establish absence in deeper ground. Exact plotted values: validation_plot_data.csv.',fontsize=9)
    fig.savefig(HERE/'validation_map.png',dpi=170);plt.close(fig)

if __name__=='__main__':main()
