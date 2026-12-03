"""Reproduce factual point-support validation maps and their exact plotting rows."""
from pathlib import Path
import csv,math
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
HERE=Path(__file__).resolve().parent
def main():
    rows=list(csv.DictReader(next(HERE.glob('processed_*.csv')).open(encoding='utf-8')))
    fields=['site_id','lat','lon','date','pf_observed','obs_limit','thaw_depth','pf_depth']
    with (HERE/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fields,extrasaction='ignore',lineterminator='\n');w.writeheader();w.writerows(rows)
    fig,axes=plt.subplots(1,2,figsize=(12,6))
    for state,color,label in [('0','#b44d2d','No permafrost found to observed bottom'),('1','#225e98','Frozen-ground detection; boundary unknown')]:
        a=[r for r in rows if r['pf_observed']==state]
        if a:axes[0].scatter([float(r['lon']) for r in a],[float(r['lat']) for r in a],c=color,s=55,label=label,marker='x' if state=='0' else 'o',linewidths=2 if state=='0' else .5,zorder=4 if state=='0' else 3)
    axes[0].legend(fontsize=7,loc='lower left');axes[0].set_title('Field state at recovered positions')
    dots=axes[1].scatter([float(r['lon']) for r in rows],[float(r['lat']) for r in rows],c=[float(r['obs_limit']) for r in rows],cmap='viridis',s=45)
    fig.colorbar(dots,ax=axes[1],label='Investigated bottom (cm)');axes[1].set_title('Investigation reach; not boundary depth')
    for ax in axes:
        for i,r in enumerate(rows):ax.annotate(r['site_id'],(float(r['lon']),float(r['lat'])),xytext=(3,5 if i%2 else -9),textcoords='offset points',fontsize=7)
        ax.set_xlabel('Longitude (WGS84)');ax.set_ylabel('Latitude (WGS84)');ax.grid(alpha=.2)
        ax.ticklabel_format(useOffset=False,style='plain');ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.set_aspect(1/math.cos(math.radians(sum(float(r['lat']) for r in rows)/len(rows))))
        xs=[float(r['lon']) for r in rows];ys=[float(r['lat']) for r in rows];scale=math.cos(math.radians(sum(ys)/len(ys)))
        span=max((max(xs)-min(xs))*scale,max(ys)-min(ys))*1.3;xc=(min(xs)+max(xs))/2;yc=(min(ys)+max(ys))/2
        ax.set_xlim(xc-span/(2*scale),xc+span/(2*scale));ax.set_ylim(yc-span/2,yc+span/2)
    fig.suptitle(HERE.name+': '+str(len(rows))+' retained boreholes')
    fig.text(.06,.025,'Original borehole bottoms bound the investigation. Empty thaw/permafrost depths are unknown. Approximate locations remain flagged.',fontsize=8)
    fig.tight_layout(rect=(0,.06,1,.95));fig.savefig(HERE/'validation_map.png',dpi=170);plt.close(fig)
if __name__=='__main__':main()
