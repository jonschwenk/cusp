"""Reproduce issue94 maps and stats; display summaries never replace visits."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.ticker import MaxNLocator

HERE=Path(__file__).resolve().parent

def main():
    data=pd.read_csv(HERE/'processed_moore_et_al_2025.csv')
    new=data.loc[data.source_update_status.ne('previously_approved_unchanged')].copy()
    old=data.loc[data.source_update_status.eq('previously_approved_unchanged')]
    new['display_group']=new.site_id.map(lambda s:'AlaskaTundraFire' if s.endswith('_AlaskaTundraFire') else 'Eight Mile Lake' if s.endswith('_Eight Mile Lake') else 'Scotty Creek')
    new.to_csv(HERE/'validation_new_observations.csv',index=False)
    locations=new.groupby(['display_group','lat','lon'],as_index=False).agg(median_thaw_cm=('thaw_depth','median'),observations=('date','size'),min_date=('date','min'),max_date=('date','max'))
    locations.to_csv(HERE/'validation_update_plot_data.csv',index=False)
    stats=dict(previous_approved=18945,preserved_historical=18940,legacy_coordinate_holds=5,
               new_observations=len(new),new_coordinate_pairs=len(new[['lat','lon']].drop_duplicates()),
               new_date_min=new.date.min(),new_date_max=new.date.max(),
               new_thaw_depth_cm=dict(min=float(new.thaw_depth.min()),median=float(new.thaw_depth.median()),max=float(new.thaw_depth.max())),
               new_measured_pf_depths=0,new_non_detections=0,held_rocha_point_representations=253,
               total_processed=len(data),map_statistic='Median seasonal thaw depth by coordinate across newly staged dates; visits remain separate in CSV',
               groups={k:dict(observations=len(f),coordinate_pairs=len(f[['lat','lon']].drop_duplicates()),date_min=f.date.min(),date_max=f.date.max(),thaw_min=float(f.thaw_depth.min()),thaw_max=float(f.thaw_depth.max())) for k,f in new.groupby('display_group')})
    (HERE/'validation_update_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
    fig,axes=plt.subplots(1,3,figsize=(17,6.5))
    colors={'AlaskaTundraFire':'#167e66','Eight Mile Lake':'#c66b18','Scotty Creek':'#7451a8'}
    axes[0].scatter(old.lon,old.lat,s=3,c='#cbd2d6',alpha=.35,label='Preserved historical observations')
    for group,frame in locations.groupby('display_group'):
        axes[0].scatter(frame.lon,frame.lat,s=16,c=colors[group],label=f"{group}: {stats['groups'][group]['observations']:,} observations",zorder=3)
    axes[0].set_title('Same source updated; no second ingestion')
    axes[0].legend(fontsize=8,loc='lower left')
    norm=Normalize(vmin=stats['new_thaw_depth_cm']['min'],vmax=stats['new_thaw_depth_cm']['max'])
    for ax,is_scotty,title in [(axes[1],False,'Alaska: newly dated point/plot measurements'),(axes[2],True,'Scotty Creek: September2023 / August2024')]:
        frame=locations.loc[locations.display_group.eq('Scotty Creek')==is_scotty]
        ax.scatter(frame.lon,frame.lat,c=frame.median_thaw_cm,norm=norm,cmap='viridis',s=25,edgecolors='white',linewidths=.15)
        ax.set_title(title,fontsize=10)
    for ax in axes:
        ax.set(xlabel='Longitude (WGS84 degrees)',ylabel='Latitude (WGS84 degrees)')
        ax.grid(alpha=.2)
        ax.ticklabel_format(axis='both',style='plain',useOffset=False)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
        ax.yaxis.set_major_locator(MaxNLocator(nbins=6))
        ax.tick_params(labelsize=8)
    axes[2].tick_params(axis='x',labelrotation=25)
    fig.suptitle(f"SMALT archive update: {len(new):,} additions at {stats['new_coordinate_pairs']:,} locations; 18,940 historical observations preserved",fontsize=13)
    fig.text(.5,.035,'Depth-map colors summarize repeated dates for display only; all visits remain in the linked observation CSV.\nSeasonal thaw is not annual maximum ALT or an independently established permafrost front. Five line means and253 conflicting point representations are not plotted.',ha='center',fontsize=9)
    fig.subplots_adjust(bottom=.22,top=.84,wspace=.32,right=.89)
    colorbar_axis=fig.add_axes([.925,.25,.013,.52])
    fig.colorbar(ScalarMappable(norm=norm,cmap='viridis'),cax=colorbar_axis,label='Location median seasonal thaw depth (cm)')
    fig.savefig(HERE/'validation_update_map.png',dpi=180)
    plt.close(fig)
    print(json.dumps(stats))

if __name__=='__main__':main()
