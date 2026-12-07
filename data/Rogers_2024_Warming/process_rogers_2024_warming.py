"""
metadata_schema_version = 1
source_key = "Rogers_2024_Warming"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-07"
source_dataset = "Rogers, Ely, Serbin (2024), Vegetation Warming Experiment 2017/2018, doi:10.5440/1523635 and 10.5440/1523844; Ely, Anderson, Serbin, Rogers (2024), 2019/2021, doi:10.5440/1887568 and 10.5440/1886061; Salmon et al. (2021), 15N environmental observations 2018, doi:10.5440/1784757. ESS-DIVE NGEE Arctic."
processing_assumptions = ["Within each date, chamber and position class, average the actual 8/9 probe replicates at the located small chamber or ambient plot. Never represent them as individually surveyed points. Preserve each source value and source row in audit.", "For nitrogen companion, read duplicate Rep1 headers positionally as Rep1/2/3 per dictionary. Retain source-reported triplicate mean for each replicate/harvest type; this is a local replicate mean within the surveyed plot.", "Chamber interior is warmed; chamber margin is about 0.5 m outside chamber; ambient is control. These contexts are preserved, not treated as natural undisturbed controls."]
temporal_handling = ["Use observed YYYYMMDD depth dates; GPS dates are survey dates only. Raw 2021 depths start June19 although package coverage starts June21."]
spatial_handling = ["Use 2017/2018 surveyed ambient points and four chamber corners; use 2019 separately published elevations CSV with ambient positions; use 2021 four chamber anchors. Mean corner coordinates locate the actual small chamber plot, not constituent probes.", "Hold 2021 ambient probe groups because package contains only20 chamber corners, no ambient coordinates. Annual deployment moves; do not substitute prior-year ambient points."]
manual_steps = []
known_limitations = ["Local spatial summaries, manipulated warming and nitrogen-tracer experiment. Probe refusal is source thaw depth; not annual maximum ALT.", "2021 ambient probes lack individual plot coordinates after checking all package distributions, dictionaries and quoted filename/provider search."]
external_dependencies = ["Pinned ESS-DIVE source CSV/XLSX/KML, pandas, pyproj."]
notes = "Issue #74. All five package metadata declare CC BY4.0. Compare baseline84,711 and native provenance in overlap_review.json; no proximity-only deletion."
"""

from pathlib import Path
import json, hashlib
import pandas as pd
from pyproj import Transformer, Geod
HERE = Path(__file__).resolve().parent
SOURCE = HERE.name

def read(name, skip=(), encoding="utf-8-sig"):
    d=pd.read_csv(HERE/name,skiprows=list(skip),encoding=encoding)
    d.columns=d.columns.str.strip()
    d['source_file']=name
    d['source_csv_row']=d.index+2+len(skip)
    return d

def number(s): return pd.to_numeric(s,errors='coerce')
def base(d, depth, date, site, lat, lon):
    out=d.add_prefix('raw_').copy()
    out['source']=SOURCE;out['site_id']=site.astype(str);out['date']=pd.to_datetime(date).dt.strftime('%Y-%m-%d')
    out['lat']=lat;out['lon']=lon;out['pf_observed']=1;out['thaw_depth']=depth;out['pf_depth']=None;out['obs_limit']=None;out['method']='tp'
    return out

def utm(e,n,crs=26904): return Transformer.from_crs(crs,4326,always_xy=True).transform(e,n)

def finish(out,audit,expected):
    assert len(out)==expected,(SOURCE,len(out),expected)
    assert out[['lat','lon','date','thaw_depth']].notna().all().all()
    assert out.lat.between(-90,90).all() and out.lon.between(-180,180).all() and (out.thaw_depth>0).all()
    out.to_csv(HERE/('processed_'+SOURCE.lower()+'.csv'),index=False,lineterminator='\n')
    audit.to_csv(HERE/'processing_audit.csv',index=False,lineterminator='\n')
    stats=dict(observations=len(out),coordinate_pairs=len(out[['lat','lon']].drop_duplicates()),date_min=out.date.min(),date_max=out.date.max(),dates=sorted(out.date.unique()),thaw_min_cm=float(out.thaw_depth.min()),thaw_median_cm=float(out.thaw_depth.median()),thaw_max_cm=float(out.thaw_depth.max()),audit_rows=len(audit),decisions=audit.decision.value_counts().to_dict())
    (HERE/'validation_statistics.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
    print(SOURCE,stats)

def verify():
    for x in json.loads((HERE/'input_manifest.json').read_text(encoding='utf-8')):
        assert hashlib.sha256((HERE/x['file']).read_bytes()).hexdigest()==x['sha256'],x['file']

def main():
    verify(); rows=[]; audits=[]; total=0
    configs=[(2017,'1523635__ZPW thaw depth.csv','1523635__Barrow_2017_ZPW_Deployment_dGPS_Locations.csv'),(2018,'1523844__ZPW_thaw_depth_2018.csv','1523844__NGA159.Barrow_2018_ZPW_dGPS.csv'),(2019,'1887568__ZPW_thaw_depth_2019.csv','1887568__ZPW_dGPS_2019.csv'),(2021,'1886061__ZPW_thaw_depth_2021.csv','1886061__ZPW_dGPS_2021.csv')]
    gps2018=None
    for year,fn,gfn in configs:
        d=read(fn,[1] if year==2017 else []); d=d.loc[number(d.Date).notna()].copy();d['Depth_cm']=number(d.Depth_cm);d['Chamber_ID']=number(d.Chamber_ID).astype(int);d['decision']='missing_depth'
        g=read(gfn);g.columns=g.columns.str.replace('\ufeff','',regex=False)
        name='Position_Name' if year<2019 else 'Point_Name'; la='Latitude_DD' if year<2019 else 'Latitude';lo='Longitude_DD' if year<2019 else 'Longitude'
        if year==2018:gps2018=g
        if year==2019:ambient=read('1887568__ZPW_dGPS_elevations_2019.csv')
        for (date,chamber,pos),v in d.loc[d.Depth_cm>0].groupby(['Date','Chamber_ID','Position'],sort=True):
            if pos=='ambient':
                if year==2017:q=g.loc[g[name].eq(f'Chamber{chamber}_AmbientPlot')]
                elif year==2018:q=g.loc[g[name].eq(f'Ambient_Plot_{chamber}')]
                elif year==2019:q=ambient.loc[ambient.Point_Name.eq(f'AMBIENT{chamber}')]
                else:q=g.iloc[:0]
            else:
                import re
                prefix=f'Chamber{chamber}_' if year==2017 else f'Chamber_{chamber}_' if year==2018 else f'ZPW{chamber} '
                q=g.loc[g[name].str.startswith(prefix) & g[name].str.contains('NE|NW|SE|SW',case=False)]
                assert len(q)==4,(year,chamber,pos,len(q))
            if len(q)==0:
                d.loc[v.index,'decision']='held_missing_ambient_plot_coordinate';continue
            assert len(q)==(1 if pos=='ambient' else 4)
            d.loc[v.index,'decision']='contributes_to_local_plot_mean'
            rows.append(dict(source=SOURCE,site_id=f'{year}_ZPW{chamber}_{pos}',date=pd.to_datetime(str(int(date)),format='%Y%m%d').strftime('%Y-%m-%d'),lat=float(q[la].mean()),lon=float(q[lo].mean()),pf_observed=1,thaw_depth=float(v.Depth_cm.mean()),pf_depth=None,obs_limit=None,method='tp',quality_flag_summary_statistic=True,quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=pos!='ambient',source_file=fn,source_doi=fn.split('__')[0],source_rows=';'.join(v.source_csv_row.astype(str)),source_depths_cm=';'.join(v.Depth_cm.astype(str)),replicate_count=len(v),position=pos,manipulation='ambient control' if pos=='ambient' else 'warmed chamber interior' if pos=='chamber interior' else 'outside chamber margin approximately0.5m',coordinate_support='surveyed ambient plot' if pos=='ambient' else 'mean of four surveyed corners of actual small chamber plot',gps_file='1887568__ZPW_dGPS_elevations_2019.csv' if year==2019 and pos=='ambient' else gfn))
        total+=int((d.Depth_cm>0).sum());audits.append(d)
    assert total==2042,total
    d=read('1784757__2018_ZPW_ORNL_ThawDepth.csv');assert len(d)==30
    assert list(d.columns[7:10])==['ThawDepth_Rep1_cm','ThawDepth_Rep1_cm.1','ThawDepth_Rep1_cm.2']
    d['decision']='retained_local_triplicate_mean'
    for _,r in d.iterrows():
        q=gps2018.loc[gps2018.Position_Name.eq(f'Ambient_Plot_{r["plot"]}')] if r.treatment=='AMB' else gps2018.loc[gps2018.Position_Name.str.startswith(f'Chamber_{r["plot"]}_')]
        assert len(q)==(1 if r.treatment=='AMB' else 4)
        vals=[float(r.iloc[i]) for i in range(7,10)]; avg=float(r.ThawDepthAvg_cm);assert abs(sum(vals)/3-avg)<0.051
        rows.append(dict(source=SOURCE,site_id=f'2018_ZPW{r["plot"]}_{r.treatment}_N_{r.REP}_{r["harvest _type"]}',date=pd.to_datetime(str(r.date),format='%Y%m%d').strftime('%Y-%m-%d'),lat=float(q.Latitude_DD.mean()),lon=float(q.Longitude_DD.mean()),pf_observed=1,thaw_depth=avg,pf_depth=None,obs_limit=None,method='tp',quality_flag_summary_statistic=True,quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=r.treatment!='AMB',source_file=r.source_file,source_doi='1784757',source_rows=str(r.source_csv_row),source_depths_cm=';'.join(map(str,vals)),replicate_count=3,position=r.treatment,manipulation='ambient control' if r.treatment=='AMB' else 'warmed chamber interior',nitrogen_harvest_type=r['harvest _type'],nitrogen_replicate=r.REP,coordinate_support='local triplicate mean in surveyed chamber/ambient plot; subreplicate position unavailable',gps_file='1523844__NGA159.Barrow_2018_ZPW_dGPS.csv'))
    audits.append(d);out=pd.DataFrame(rows);audit=pd.concat(audits,ignore_index=True)
    finish(out,audit,245)

if __name__ == '__main__': main()
