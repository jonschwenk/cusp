"""Protect source distinctions that would otherwise change scientific meaning."""
from pathlib import Path
import csv
import runpy
import pytest

ROOT=Path(__file__).resolve().parents[1]
COUNTS={'IngemanNielsen_2026_Kangerlussuaq':112,'Wilson_2024_Bethel':683,'Wendt_2024_Adventdalen':12,'Koch_2020_Ponds':11,'Stantec_2023_Arctic_Bay':15,'Stantec_2023_Gjoa_Haven':9}
def rows(key):
    return list(csv.DictReader(next((ROOT/'data'/key).glob('processed_*.csv')).open(encoding='utf-8')))
@pytest.mark.parametrize('key,count',COUNTS.items())
def test_source_accounting_and_reproduction(key,count):
    folder=ROOT/'data'/key
    before=next(folder.glob('processed_*.csv')).read_bytes()
    runpy.run_path(str(next(folder.glob('process_*.py'))),run_name='__main__')
    assert next(folder.glob('processed_*.csv')).read_bytes()==before
    assert len(rows(key))==count

def test_kanger_plot_extent_is_not_a_measured_frost_boundary():
    rs=rows('IngemanNielsen_2026_Kangerlussuaq')
    assert sum(r['thaw_depth']!='' for r in rs)==56
    r=next(r for r in rs if r['site_id']=='R-70')
    assert r['date']=='1955-11-10' and not r['thaw_depth'] and not r['pf_depth']
    assert r['quality_flag_upper_bound_presence']=='True'
    assert float(r['obs_limit'])==pytest.approx(274.32)
    assert next(r for r in rs if r['site_id']=='TP#1')['pf_observed']=='0'
    assert {r['site_id'] for r in rs if r['site_id'].startswith('KAN2016')}=={'KAN2016-02','KAN2016-03'}
    assert float(next(r for r in rs if r['site_id']=='KAN2016-02')['thaw_depth'])==580
    salty=next(r for r in rs if r['site_id']=='KAN2005-04')
    assert not salty['thaw_depth'] and not salty['pf_depth']
    assert salty['quality_flag_temperature_inferred']=='True' and float(salty['obs_limit'])==500
    dated=next(r for r in rs if r['site_id']=='KAN2005-01')
    assert dated['date']=='2005-07-29' and dated['quality_flag_date_assigned']=='False'

def test_bethel_original_log_correction_and_distinct_reused_ids():
    rs=rows('Wilson_2024_Bethel')
    r=next(r for r in rs if r['source_fid']=='688')
    assert float(r['obs_limit'])==pytest.approx(914.4)
    assert r['source_synthesis_bottom_m']=='6.1'
    assert r['quality_flag_source_unit_or_code_recoded']=='True'
    assert float(r['pf_depth'])==pytest.approx(690)
    assert len([r for r in rs if r['source_synthesis_id']=='1993-DOT-TH1'])==2
    assert len({r['site_id'] for r in rs})==len(rs)
    assert sum(r['pf_observed']=='0' for r in rs)==107
    assert all(not r['pf_depth'] and not r['thaw_depth'] for r in rs if r['pf_observed']=='0')

def test_wendt_observed_thaw_uses_september_not_corrected_alt_or_april():
    rs=rows('Wendt_2024_Adventdalen');r=next(r for r in rs if r['site_id']=='A1')
    assert r['date']=='2023-09-10' and float(r['thaw_depth'])==141
    assert float(r['source_corrected_alt_cm'])==150.8
    assert r['quality_flag_summary_statistic']=='False'
    assert sum(r['quality_flag_summary_statistic']=='True' for r in rs)==9

def test_koch_no_regional_center_or_screen_depth_substitutions():
    rs=rows('Koch_2020_Ponds')
    assert not any(r['source_site'].startswith('Chipp') for r in rs)
    bounded=[r for r in rs if r['pf_observed']=='0'];assert len(bounded)==1
    assert bounded[0]['obs_limit']=='120.0' and not bounded[0]['thaw_depth']
    assert sum(float(r['thaw_depth'] or -1)==85 for r in rs)==1

def test_arctic_bay_winter_presence_is_not_alt():
    rs=rows('Stantec_2023_Arctic_Bay');winter=[r for r in rs if r['date'].startswith('2020')]
    assert len(winter)==12 and all(not r['thaw_depth'] and not r['pf_depth'] for r in winter)
    assert all(r['quality_flag_upper_bound_presence']=='True' for r in winter)
    july=[r for r in rs if r['date'].startswith('2022')]
    assert sorted(float(r['thaw_depth']) for r in july)==pytest.approx([70,80,110])
    assert all(r['source_date_start']=='2022-07-16' and r['source_date_end']=='2022-07-22' for r in july)
    assert all(72<float(r['lat'])<74 and -86<float(r['lon'])<-83 for r in rs)

def test_gjoa_measured_june_readings_are_not_deeper_inferred_table():
    rs=rows('Stantec_2023_Gjoa_Haven');assert len(rs)==9
    assert all(not r['pf_depth'] for r in rs)
    assert min(float(r['thaw_depth']) for r in rs)==24
    assert max(float(r['thaw_depth']) for r in rs)==54
    assert next(r for r in rs if r['site_id']=='BH22-09')['quality_flag_date_assigned']=='True'
