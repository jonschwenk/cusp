"""Reproduce source-review maps and the exact, unaggregated plotted data.
Staged maps display per-position temporal medians, with observation counts and date ranges.
Bounds are mapped separately as lower limits; they never enter the measured-thaw panel.
Whole-held sources have no observation map: context locations and nonspatial values are
explicitly distinguished from individually located observations.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import MaxNLocator,FormatStrFormatter
from matplotlib.patches import Rectangle
HERE=Path(__file__).resolve().parent

def main():
    stats=json.loads((HERE/'processing_stats.json').read_text());key=HERE.name
    files=list(HERE.glob('processed_*.csv'));eligible=bool(files)
    d=pd.read_csv(files[0] if eligible else HERE/'deferred_observations.csv')
    review=HERE/'review';review.mkdir(exist_ok=True)
    # Exact plotted inputs preserve every observation and source row; summaries below are display only.
    d.to_csv(review/'plot_observations.csv',index=False,lineterminator='\n')
    if eligible:
        present=d[d.pf_observed.eq(1)].groupby(['site_id','lat','lon'],dropna=False).agg(median_thaw_depth_cm=('thaw_depth','median'),n_observations=('thaw_depth','size'),date_min=('date','min'),date_max=('date','max')).reset_index()
        absent=d[d.pf_observed.eq(0)].groupby(['site_id','lat','lon'],dropna=False).agg(min_lower_bound_cm=('obs_limit','min'),max_lower_bound_cm=('obs_limit','max'),n_observations=('obs_limit','size'),date_min=('date','min'),date_max=('date','max')).reset_index()
        present.to_csv(review/'plot_position_medians.csv',index=False,lineterminator='\n');absent.to_csv(review/'plot_lower_bounds.csv',index=False,lineterminator='\n')
        ncols=3 if len(absent) else 2;fig,axes=plt.subplots(1,ncols,figsize=(6*ncols,5.5),layout='constrained')
        axes[0].scatter(present.lon,present.lat,s=28,c='#165e83',edgecolor='white',linewidth=.3);axes[0].set_title(f'{stats["eligible_coordinate_pairs"]} located positions\n{len(d):,} observations')
        q=axes[1].scatter(present.lon,present.lat,c=present.median_thaw_depth_cm,s=35,cmap='viridis',edgecolor='white',linewidth=.3);fig.colorbar(q,ax=axes[1],label='Thaw depth (cm), temporal median');axes[1].set_title('Measured thaw depth\nTemporal median at each position')
        if len(absent):
            q=axes[2].scatter(absent.lon,absent.lat,c=absent.min_lower_bound_cm,s=65,marker='^',cmap='plasma',edgecolor='black',linewidth=.4);fig.colorbar(q,ax=axes[2],label='Minimum reported lower bound (cm)');axes[2].set_title(f'{stats["bounded_nondetection_count"]} bounded summaries\nLower limits, not measured depths')
        title=f'{key}: {stats["date_min"]} to {stats["date_max"]}'
    else:
        fig,axes=plt.subplots(1,2,figsize=(12,5.2),layout='constrained');axes[0].set_title('Source location context only\n0 individually located observations staged')
        if key=='PetitBon_2025_Chevak':
            x0,x1,y0,y1=-165.446697,-165.442966,61.436885,61.438581
            axes[0].add_patch(Rectangle((x0,y0),x1-x0,y1-y0,facecolor='#ead9b4',edgecolor='#9a6728'));axes[0].set_xlim(x0-.001,x1+.001);axes[0].set_ylim(y0-.001,y1+.001);axes[0].text((x0+x1)/2,(y0+y1)/2,'Experiment extent\n42 plots not located',ha='center',va='center')
        elif key=='Liang_2023_Indigirka':
            ctx=d[['source_Latitude','source_Longitude','source_Site']].drop_duplicates();axes[0].scatter(ctx.source_Longitude,ctx.source_Latitude,marker='x',s=65,c='#9a6728')
            for _,v in ctx.iterrows():axes[0].annotate(v.source_Site,(v.source_Longitude,v.source_Latitude),fontsize=8,xytext=(3,3),textcoords='offset points')
        elif key=='Boyd_2026_FuelTreatments':
            ctx=pd.read_csv(HERE/'SERDP_Boyd_Site_Cooridnates.csv');axes[0].scatter(ctx.lon,ctx.lat,marker='x',s=40,c='#9a6728');axes[0].text(.02,.02,'20 treatment-site references\nNo constituent transect point locations',transform=axes[0].transAxes,fontsize=9)
        else:
            # Whole-degree EML boxes are deliberately not used as point coordinates.
            axes[0].text(.5,.5,'Numbered relative plot maps recovered.\nNo geographic anchors or north orientation.\n192 plots remain unlocated.',ha='center',va='center',transform=axes[0].transAxes);axes[0].set_xticks([]);axes[0].set_yticks([])
        q=d[pd.to_numeric(d.thaw_depth,errors='coerce').notna()];axes[1].scatter(pd.to_datetime(q.date),q.thaw_depth,s=7,alpha=.3,c='#9a6728');axes[1].set_title('Held source values (not a spatial dataset)');axes[1].set_ylabel('Reported/proposed thaw depth (cm)');axes[1].set_xlabel('Source date; preserve stated ranges/conflicts');title=f'{key}: {len(d):,} held records; 0 staged'
    for ax in axes[:1] if not eligible else axes:
        ax.set_xlabel('Longitude (WGS84 degrees)');ax.set_ylabel('Latitude (WGS84 degrees)')
        if eligible:
            ax.ticklabel_format(useOffset=False);ax.set_aspect(1/np.cos(np.deg2rad(d.lat.mean())))
        ax.grid(alpha=.2)
        ax.title.set_fontsize(10)
        if not (not eligible and key=='Hollister_2022_ITEX'):
            ax.xaxis.set_major_locator(MaxNLocator(4));ax.yaxis.set_major_locator(MaxNLocator(4));ax.xaxis.set_major_formatter(FormatStrFormatter('%.4f'));ax.yaxis.set_major_formatter(FormatStrFormatter('%.4f'))
    if not eligible:
        locator=mdates.AutoDateLocator(minticks=3,maxticks=5);axes[1].xaxis.set_major_locator(locator);axes[1].xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator));axes[1].title.set_fontsize(10)
    fig.suptitle(title,fontsize=13);fig.savefig(review/'ingestion_review.png',dpi=170);plt.close(fig)
    (review/'README.md').write_text('Plot workflow: `../plot_ingestion_review.py`. Exact unaggregated inputs: `plot_observations.csv`.\n'+('Repeated dates share positions. Measured thaw is displayed as the temporal median per physical position. Bounds are separate triangles representing minimum source-reported lower bounds; see plot_lower_bounds.csv for counts, ranges and maximum limits. No numeric permafrost-depth observations are claimed.\n' if eligible else 'No observation coordinates have been assigned. Context map symbols/extent are source references only, never constituent-point positions. The right panel preserves source values as held evidence; date ranges and conflicts remain in plot_observations.csv.\n'),encoding='utf8')
    print(key,review/'ingestion_review.png')
if __name__=='__main__':main()
