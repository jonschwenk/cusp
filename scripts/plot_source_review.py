"""Plot retained source positions and geographic depth summaries, with exact plot data.

Run: python scripts/plot_source_review.py data/Source_Key
Each repeated coordinate is drawn once per quantity, colored by median (cm).
These are source-support maps, not interpolated surfaces or surveyed replicate positions.
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from math import cos, radians


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_dir',type=Path); args=parser.parse_args(); d=args.source_dir
    files=list(d.glob('processed_*.csv')); assert len(files)==1
    rows=list(csv.DictReader(files[0].open(encoding='utf-8-sig',newline='')))
    groups=defaultdict(list)
    for r in rows: groups[r['lon'],r['lat']].append(r)
    plot=[]
    for (lon,lat), rr in sorted(groups.items()):
        p=dict(lon=lon,lat=lat,n=len(rr),date_min=min(r['date'] for r in rr),date_max=max(r['date'] for r in rr),site_ids=';'.join(sorted({r['site_id'] for r in rr})))
        for field in ['thaw_depth','pf_depth','obs_limit']:
            vals=[float(r[field]) for r in rr if r.get(field,'') not in ('','None','nan')]
            p['n_'+field]=len(vals);p['median_'+field+'_cm']=median(vals) if vals else ''
        plot.append(p)
    with (d/'validation_plot_data.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,plot[0],lineterminator='\n');w.writeheader();w.writerows(plot)
    quantities=[q for q in ['thaw_depth','pf_depth','obs_limit'] if any(p['n_'+q] for p in plot)]
    labels={'thaw_depth':'Seasonal thaw depth','pf_depth':'Permafrost depth','obs_limit':'Investigation / non-detection limit'}
    regions=[('All source locations',plot)]
    if max(float(p['lon']) for p in plot)-min(float(p['lon']) for p in plot)>80:
        regions=[('Western hemisphere',[p for p in plot if float(p['lon'])<0]),('Eastern hemisphere',[p for p in plot if float(p['lon'])>=0])]
    fig,axes=plt.subplots(len(regions),len(quantities)+1,figsize=(6*(len(quantities)+1),5*len(regions)+1),squeeze=False)
    for row_index,(region,locations) in enumerate(regions):
      for ax,q in zip(axes[row_index],[None]+quantities):
        ax.scatter([float(p['lon']) for p in locations],[float(p['lat']) for p in locations],s=28,c='#d4d8dc',edgecolor='#243443',linewidth=.4)
        pp=locations if q is None else [p for p in locations if p['n_'+q]]
        values=[p['n'] if q is None else p['median_'+q+'_cm'] for p in pp]
        dots=ax.scatter([float(p['lon']) for p in pp],[float(p['lat']) for p in pp],s=40,
                        c=values,cmap='viridis',edgecolor='#243443',linewidth=.5)
        ax.set_title(('Retained support' if q is None else labels[q])+'\n'+region)
        cb=fig.colorbar(dots,ax=ax,fraction=.045,pad=.03,label='Retained records' if q is None else 'Median at shared coordinate (cm)')
        if len(set(values))==1:cb.set_ticks([values[0]])
        elif q is None:cb.locator=MaxNLocator(integer=True);cb.update_ticks()
        ax.set_xlabel('Longitude (WGS84 degrees)');ax.set_ylabel('Latitude (WGS84 degrees)');ax.grid(alpha=.2)
        ax.ticklabel_format(useOffset=False,style='plain');ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(5))
        scale=max(.1,cos(radians(sum(float(p['lat']) for p in locations)/len(locations))))
        xs=[float(p['lon']) for p in locations];ys=[float(p['lat']) for p in locations]
        xc=(min(xs)+max(xs))/2;yc=(min(ys)+max(ys))/2
        # A single representative site must not appear as a precisely located
        # few-metre sampling footprint merely because all visits share a point.
        minimum_span=.1 if len(plot)==1 else .0001
        span=max((max(xs)-min(xs))*scale,max(ys)-min(ys),minimum_span)*1.15
        ax.set_xlim(xc-span/(2*scale),xc+span/(2*scale));ax.set_ylim(yc-span/2,yc+span/2)
        ax.set_aspect(1/scale)
    fig.suptitle(f'{d.name}: {len(rows):,} retained records at {len(plot):,} source coordinate pairs',fontsize=13)
    fig.text(.035,.035,f"{min(r['date'] for r in rows)} to {max(r['date'] for r in rows)}. Repeats summarized only for display; all retained in ingestion.\nGeographic source support; positions do not imply independently surveyed replicates. Bounds are separate from measured depths.",fontsize=9)
    fig.tight_layout(rect=(0,.18,1,.92));fig.savefig(d/'validation_map.png',dpi=170);plt.close(fig)


if __name__=='__main__': main()
