"""Reproduce geographic-position and seasonal-thaw maps from staged observations.
Mean thaw at each coordinate is only a display summary across retained dates and
position classes. Exact observations and all source provenance are exported unchanged.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import numpy as np
HERE=Path(__file__).resolve().parent

def main():
 d=pd.read_csv(HERE/('processed_'+HERE.name.lower()+'.csv'));r=HERE/'review';r.mkdir(exist_ok=True)
 d.to_csv(r/'review_observations.csv',index=False,lineterminator='\n')
 p=d.groupby(['lon','lat'],as_index=False).agg(observations=('date','size'),date_min=('date','min'),date_max=('date','max'),mean_seasonal_thaw_cm=('thaw_depth','mean'),min_seasonal_thaw_cm=('thaw_depth','min'),max_seasonal_thaw_cm=('thaw_depth','max'))
 p.to_csv(r/'plot_data.csv',index=False,lineterminator='\n')
 fig,axs=plt.subplots(1,2,figsize=(12,5),layout='constrained')
 for ax,field,title,label in [(axs[0],'observations','Locations and repeat counts','Staged observations at coordinate'),(axs[1],'mean_seasonal_thaw_cm','Mean of staged seasonal thaw depths','Thaw depth (cm)')]:
  sc=ax.scatter(p.lon,p.lat,c=p[field],s=32,cmap='viridis',edgecolor='black',linewidths=.35)
  ax.set(xlabel='Longitude (WGS84 degrees)',ylabel='Latitude (WGS84 degrees)',title=title);ax.grid(alpha=.2)
  ax.set_aspect(1/np.cos(np.deg2rad(p.lat.mean())))
  ax.xaxis.set_major_formatter(ScalarFormatter(useOffset=False));ax.yaxis.set_major_formatter(ScalarFormatter(useOffset=False));ax.ticklabel_format(style='plain',axis='both',useOffset=False)
  ax.tick_params(axis='x',rotation=25);cb=fig.colorbar(sc,ax=ax,label=label,shrink=.8)
  if field=='observations': cb.set_ticks(sorted(p.observations.unique()))
 fig.suptitle(HERE.name+f': {len(d):,} observations / {len(p):,} coordinate pairs\n'+f'{d.date.min()} to {d.date.max()}; repeats overlap; no annual maximum implied',fontsize=12)
 fig.savefig(r/'ingestion_review.png',dpi=170);plt.close(fig)
 print(HERE.name,len(d),len(p))
if __name__=='__main__':main()
