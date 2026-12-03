"""Guard consequential engineering interpretations, not approximate map digits."""
import csv,json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'data'
def rows(source,name):
    with (DATA/source/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def test_inuvik_obstruction_limits_do_not_become_permafrost_depths():
    r=rows('Amec_2018_Inuvik','processed_amec_2018_inuvik.csv')
    assert len(r)==10 and sum(x['pf_observed']=='1' for x in r)==9
    absence=next(x for x in r if x['site_id']=='BH17-T1-04A')
    assert absence['pf_observed']=='0' and float(absence['obs_limit'])==330
    assert absence['quality_flag_lower_bound_absence']=='True' and absence['quality_flag_obs_limit_profile_bottom']=='True'
    assert all(not x['thaw_depth'] and not x['pf_depth'] for x in r)
    assert all(68.3<float(x['lat'])<68.4 and -133.8<float(x['lon'])<-133.5 for x in r)
def test_iqaluit_possible_frost_and_repeated_print_are_not_new_binary_records():
    r=rows('Stantec_2023_Iqaluit','processed_stantec_2023_iqaluit.csv');a=rows('Stantec_2023_Iqaluit','processing_audit.csv')
    assert len(r)==7 and len({x['site_id'] for x in r})==7 and len(a)==9
    assert 'BH22-06' not in {x['site_id'] for x in r}
    five=next(x for x in r if x['site_id']=='BH22-05');assert five['pf_observed']=='1' and float(five['obs_limit'])==550
    assert sum(x['pf_observed']=='0' for x in r)==4
    assert all(not x['thaw_depth'] and not x['pf_depth'] for x in r)
    assert all(x['source_date_start']=='2022-09-01' and x['source_date_end']=='2022-09-30' and x['quality_flag_date_assigned']=='True' for x in r)
    fit=json.loads((DATA/'Stantec_2023_Iqaluit'/'coordinate_fit.json').read_text());assert max(fit['independent_check_ground_m'])<10

def test_haines_boulder_refusal_and_seasonal_frost_do_not_change_permafrost_bounds():
    r=rows('DOWL_2009_Haines','processed_dowl_2009_haines.csv');audit=rows('DOWL_2009_Haines','processing_audit.csv')
    assert len(r)==95 and len(audit)==116
    assert all(x['pf_observed']=='0' and not x['thaw_depth'] and not x['pf_depth'] for x in r)
    one=next(x for x in r if x['site_id']=='150')
    assert one['date']=='2006-04-22' and float(one['obs_limit'])==365.76 and one['quality_flag_refusal_or_obstruction_note']=='True'
    assert any(x['source_seasonal_frozen_description']=='True' and x['pf_observed']=='0' for x in r)
    assert '138' not in {x['site_id'] for x in r}
    assert next(x for x in audit if x['site_id']=='138')['source_log_type']=='test_pit'
    point=[x for x in r if x['quality_flag_coord_site_level']=='False'];corridor=[x for x in r if x['quality_flag_coord_site_level']=='True']
    assert len(point)==8 and len(corridor)==87
    assert len({(x['lat'],x['lon']) for x in corridor})==1
    assert all('report corridor' in x['coordinate_support'] and float(x['estimated_horizontal_support_radius_m'])==20000 for x in corridor)
    assert all(float(x['estimated_horizontal_support_radius_m'])==75 for x in point)
