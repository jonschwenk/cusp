"""Source-specific safeguards for issues81–87; no registry or release mutation."""
from pathlib import Path
import ast
import hashlib
import importlib.util
import json
import subprocess
import sys
import tomllib

import numpy as np
import pandas as pd
import pytest
from pyproj import Transformer

ROOT=Path(__file__).resolve().parents[1]
KEYS=['Dillard_2024_Teller27','Sloan_2014_BEO','Hollister_2022_ITEX','Liang_2023_Indigirka','PetitBon_2025_Chevak','Boyd_2026_FuelTreatments','Welch_2025_CiPEHR']
COUNTS=[(24,20,0),(1152,1090,0),(9312,0,9284),(212,0,212),(798,0,798),(966,0,966),(15903,15816,87)]

def folder(key):return ROOT/'data'/key

def module(key):
 p=folder(key)/f'process_{key.lower()}.py';spec=importlib.util.spec_from_file_location(key,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

@pytest.mark.parametrize('key,counts',list(zip(KEYS,COUNTS)))
def test_source_accounting_and_clearance(key,counts):
 p=folder(key);s=json.loads((p/'processing_stats.json').read_text());raw,eligible,held=counts
 assert (s['raw_rows'],s['eligible_observations'],s['held_observations'])==counts
 a=pd.read_csv(p/'processing_audit.csv');assert len(a)==raw
 assert sum(s['decisions'].values())==raw
 assert sum(a.decision.str.startswith('eligible'))==eligible
 assert sum(a.decision.str.startswith('held'))==held
 d=pd.read_csv(p/'deferred_observations.csv');assert len(d)==held
 meta=tomllib.loads(ast.get_docstring(ast.parse((p/f'process_{key.lower()}.py').read_text(encoding='utf8'))))
 assert meta['source_key']==key
 assert meta['release_clearance']==('needs_review' if eligible else 'deferred')
 assert s['duplicate_rows_removed']==0
 if not eligible:
  assert not list(p.glob('processed_*.csv'))
  assert d.lat.isna().all() and d.lon.isna().all()
 else:
  d=pd.read_csv(next(p.glob('processed_*.csv')))
  assert len(d)==eligible and d[['lat','lon']].notna().all().all()
  assert d.date.str.fullmatch(r'\d{4}-\d{2}-\d{2}').all()
  no=d.pf_observed.eq(0);assert d.loc[no,'obs_limit'].gt(0).all()
  assert d.loc[no,['thaw_depth','pf_depth']].isna().all().all()

@pytest.mark.parametrize('key',KEYS)
def test_processor_is_deterministic_and_preserves_raw_checksums(key):
 p=folder(key);outputs=[*p.glob('processed_*.csv'),p/'deferred_observations.csv',p/'processing_audit.csv',p/'processing_stats.json']
 before={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in outputs}
 subprocess.run([sys.executable,str(p/f'process_{key.lower()}.py')],cwd=ROOT,check=True,capture_output=True,text=True)
 assert before=={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in outputs}
 for entry in json.loads((p/'input_manifest.json').read_text(encoding='utf8')):
  assert hashlib.sha256((p/entry['file']).read_bytes()).hexdigest()==entry['sha256']
  if 'provider_checksum' in entry:assert hashlib.new(entry['provider_checksum_algorithm'],(p/entry['file']).read_bytes()).hexdigest()==entry['provider_checksum']


def test_sensor_replicates_use_actual_lists_and_keep_corer_notes_separate():
 d=pd.read_csv(next(folder(KEYS[0]).glob('processed_*.csv')))
 assert d.replicate_count.value_counts().to_dict()=={5:19,6:1}
 assert d.replicate_count.sum()==101
 r=d[d.site_id=='SM4D'].iloc[0];assert r.thaw_depth==13.75 and r.replicate_count==6
 r=d[d.site_id=='SM1B'].iloc[0];assert r.thaw_depth==22.6 and r.pf_observed==1
 assert r.quality_flag_refusal_or_obstruction_note
 assert d[d.source_Notes.fillna('').str.contains('bedrock')].pf_observed.eq(1).all()


def test_beo_coordinates_are_local_1m_plot_means_in_nad83_utm4():
 p=folder(KEYS[1]);d=pd.read_csv(next(p.glob('processed_*.csv')));c=pd.read_csv(p/'BEO_soil_properties_vegetation_plot_locations.csv',skiprows=[1]);g=c.groupby('plot_ID')[['easting','northing']].mean()
 assert c.groupby('plot_ID').size().eq(4).all() and len(g)==48
 lon,lat=Transformer.from_crs(26904,4326,always_xy=True).transform(g.easting,g.northing)
 expected=pd.DataFrame({'site_id':g.index,'lon':lon,'lat':lat}).set_index('site_id')
 for _,r in d[['site_id','lat','lon']].drop_duplicates().iterrows():assert np.allclose([r.lon,r.lat],expected.loc[r.site_id,['lon','lat']],atol=1e-10,rtol=0)
 a=pd.read_csv(p/'processing_audit.csv');assert a[a.decision.str.startswith('excluded')].raw_thaw_depth.value_counts().to_dict()=={-9999.0:60,-99999.0:2}


def test_itex_dates_and_unresolved_zeros_do_not_become_presence():
 p=folder(KEYS[2]);d=pd.read_csv(p/'deferred_observations.csv');a=pd.read_csv(p/'processing_audit.csv')
 assert a.date_metadata_discrepancy.eq(False).all()
 assert a.decision.eq('held_zero_endpoint_ambiguity_and_unlocated_plot').sum()==88
 z=d[d.source_numThaw.eq(0)];assert len(z)==88 and z.pf_observed.isna().all() and z.thaw_depth.isna().all()
 assert a.date.min()=='1995-06-14' and a.date.max()=='2024-08-23'


def test_fuel_per_record_notes_distinguish_exact_values_and_limits():
 m=module(KEYS[5]);assert m.proposed_depth_fields(200,'actual thaw depth 200')==(1,200.0,np.nan,'reported_numeric_thaw')
 v=m.proposed_depth_fields(150,'actual depth >200');assert v[0]==0 and np.isnan(v[1]) and v[2]==200
 v=m.proposed_depth_fields(200,'actual thaw depth greater than 150cm');assert v[0]==0 and v[2]==150
 assert m.proposed_depth_fields(100,'mineral soil really dense - could be deeper')[3]=='ambiguous_obstruction_or_water_endpoint'
 s=json.loads((folder(KEYS[5])/'processing_stats.json').read_text());assert s['date_conflicts']==194 and s['clear2018_rows']==522 and s['numeric200_rows']==66


def test_cipehr_plot_identity_censoring_and_ambiguous_endpoints():
 p=folder(KEYS[6]);m=module(KEYS[6]);d=pd.read_csv(next(p.glob('processed_*.csv')));held=pd.read_csv(p/'deferred_observations.csv')
 assert d.site_id.nunique()==48 and len(d[['lat','lon']].drop_duplicates())==48
 assert not d.duplicated(['site_id','date']).any()
 assert len(held[(held.site_id=='A_F1_P1')&(held.date=='2020-06-01')])==2
 assert held.source_notes.fillna('').str.contains('talik',case=False).sum()==8
 r=held[(held.site_id=='B_F4_P7')&(held.date=='2024-06-01')].iloc[0]
 assert pd.isna(r.pf_observed) and pd.isna(r.obs_limit) and r.source_mean_lower_bound_cm==113.75 and pd.isna(r.thaw_depth) and pd.isna(r.pf_depth)
 assert m.classify_note(173,'Deepest we could get. Definitely hitting rock').startswith('held')
 assert m.classify_note(48,'Broke thru talik on E side').startswith('held')
 assert m.classify_note(0,'').startswith('held')
 assert m.classify_note(319,'5cm deeper then last week').startswith('held')
 s=json.loads((p/'processing_stats.json').read_text());assert s['recent2019_2025_eligible_rows']==6218 and s['earlier2009_2018_eligible_rows']==9598
 assert d[d.pf_observed.eq(0)].shape[0]==0
 assert held.source_mean_lower_bound_cm.notna().sum()==17
 assert held[['pf_observed','thaw_depth','pf_depth','obs_limit']].isna().all().all()

@pytest.mark.parametrize('key',[KEYS[0],KEYS[1],KEYS[6]])
def test_overlap_audit_uses_current_baseline_and_never_proximity_deletes(key):
 a=json.loads((folder(key)/'overlap_review.json').read_text())
 assert a['baseline_rows']==84711 and a['baseline_includes']=={'Ely_2024':58,'Moore_et_al_2025':20278}
 assert not a['same_date_within10m'] and a['removed_proven_republished_copies']==0
 if key==KEYS[6]:
  assert a['native_source_proximity_diagnostics']['Natali_2023']['nearest_distance_m']>1300
  assert a['native_source_proximity_diagnostics']['ViPER_2018']['nearest_distance_m']>1300

def test_tracked_review_sections_are_self_contained_and_ordered():
 import re
 text=(ROOT/'docs/research/2026-12-07-ingestion-review/issues-81-87.md').read_text(encoding='utf8')
 expected=['Coordinates','Time coverage','Duplication check','Interpretation','Reuse terms','Validation and files','Potential blockers for ingestion']
 sections=re.split(r'\*\*Issue (\d+):[^\n]+\n',text)
 for i in range(1,len(sections),2):
  issue=int(sections[i]);body=sections[i+1]
  assert re.findall(r'^## (.+)$',body,re.M)==expected
  assert 'observations supported for review' in body
  assert '<details>' in body and '</details>' in body
  assert not re.search(r'https://github.com/jonschwenk/cusp/issues/(?!'+str(issue)+r'\b)\d+',body)
 assert len(sections)==15
