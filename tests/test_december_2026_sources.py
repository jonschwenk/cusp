"""Protect consequential source interpretations in the December review batch."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'data'


def rows(source,filename=None):
    directory=ROOT/source
    path=directory/filename if filename else next(directory.glob('processed_*.csv'))
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def test_ely_protocol_limit_is_not_exact_depth_and_leaf_copies_are_removed():
    rr=rows('Ely_2024'); bounds=[r for r in rr if r['source_thaw_cm']=='120.0']
    assert len(bounds)==5
    assert all(r['pf_observed']=='0' and r['obs_limit']=='120' and not r['thaw_depth'] and not r['pf_depth'] for r in bounds)
    ids=[(r['source_sample_ids'],r['date']) for r in rr]
    assert len(ids)==len(set(ids))
    assert all('BNL21834' not in r['source_sample_ids'] for r in rr)
    assert any(r['source_sample_ids']=='BNL21838;BNL21840' and r['thaw_depth']=='83.0' for r in rr)


def test_kolari_laboratory_sections_are_not_independent_permafrost_points():
    rr=rows('Kolari_2026'); audit=rows('Kolari_2026','processing_audit.csv')
    assert len(rr)==20 and len({r['site_id'] for r in rr})==20
    assert sum(int(r['laboratory_rows']) for r in audit)==1257
    winter=next(r for r in rr if r['site_id']=='Wapusk_SKID1')
    assert winter['pf_observed']=='1' and not winter['thaw_depth'] and not winter['pf_depth'] and not winter['obs_limit']
    negative=[r for r in rr if r['pf_observed']=='0']
    assert len(negative)==7 and all(r['obs_limit']==r['source_penetration_cm'] and not r['thaw_depth'] and not r['pf_depth'] for r in negative)


def test_mammal_repeats_retained_but_submerged_reference_excluded():
    rr=rows('McLaren_2024_Herbivory')
    assert len(rr)==1238
    assert all(not r['source_notes'] for r in rr)
    assert len({r['lat']+','+r['lon'] for r in rr})==9
    assert len({r['date'] for r in rr if r['site_id']=='toolik_IM_CT_1'})==4


def test_voigt_keeps_sole_gas_dates_and_bounds_adjacent_day_indices():
    rr=rows('Voigt_2023')
    gas=[r for r in rr if r['date_basis']=='sole_soilgas_event_date']
    assert len(gas)==21
    assert all(r['date']==r['source_soilgas_date'] and r['quality_flag_date_assigned']=='True' for r in gas)
    uncertain=[r for r in rr if r['date_basis']=='earlier_of_two_adjacent_dates']
    assert len(uncertain)==5
    assert all(r['source_date_earliest']==r['date']<r['source_date_latest'] and r['quality_flag_date_assigned']=='True' and r['quality_flag_date_source_approximate']=='True' for r in uncertain)


def test_old_chevak_paired_support_is_preserved():
    rr=rows('Leffler_2025_Old_Chevak')
    one=next(r for r in rr if r['site_id']=='DL11D')
    assert one['thaw_depth']=='28.0'
    assert one['source_thawdepth1_cm']=='27' and one['source_thawdepth2_cm']=='29'
    assert all(r['quality_flag_summary_statistic']=='True' and r['date']=='2023-07-09' for r in rr)


def test_yamal_conflicting_zeros_are_held_and_microsite_means_are_not_averaged():
    rr=rows('Yamal_2007_2008')
    assert len(rr)==37 and all(float(r['thaw_depth'])>0 for r in rr)
    assert all(not r['pf_depth'] and not r['obs_limit'] for r in rr)
    paired=[r for r in rr if r['upstream_microsite_class']]
    assert len(paired)==8
    assert {r['upstream_microsite_class'] for r in paired}=={'NSC','Inter'}


def test_svalbard_preserves_individual_grid_ambiguity_with_coarser_support():
    rr=rows('Schuuring_2024')
    assert len(rr)==557
    assert {r['native_grid'] for r in rr}=={'1','2','5','6'}
    assert len({r['site_id'] for r in rr})==79
    assert len({(r['lat'],r['lon']) for r in rr})==3
    ambiguous=[r for r in rr if r['native_grid'] in {'5','6'}]
    assert len(ambiguous)==282 and all(not r['paper_grid'] and r['candidate_paper_grids']=='3;4' for r in ambiguous)
    assert all(r['date'].startswith('2021-') and r['method']=='tt' and r['quality_flag_coord_site_level']=='True' for r in rr)


def test_recovered_npra_card_correction_is_bound_not_exact_front():
    rr=rows('DGGS_2025_NPRA');assert len(rr)==23
    hole=next(r for r in rr if r['site_id']=='62-75_SP177')
    assert hole['catalog_interval_bottom_ft']=='65.0' and float(hole['obs_limit'])==1219.2
    assert all(not r['thaw_depth'] and not r['pf_depth'] and r['quality_flag_upper_bound_presence']=='True' for r in rr)
    assert sum(r['quality_flag_date_source_approximate']=='True' for r in rr)==3


def test_recovered_ecology_means_preserve_native_identity_and_coarse_support():
    bylot=rows('Deschamps_2022');assert len(bylot)==430
    assert {r['source_year'] for r in bylot}=={'17','18','19'}
    assert all(r['date'].startswith('20'+r['source_year']) for r in bylot)
    larch=rows('Loranty_2018');assert len(larch)==72
    assert len({(r['lat'],r['lon']) for r in larch})==1
    assert all(r['quality_flag_coord_source_flagged']=='True' for r in larch)
    assert all(abs(float(r['thaw_depth'])-(float(r['source_td1_cm'])+float(r['source_td2_cm']))/2)<=.05000001 for r in larch)
