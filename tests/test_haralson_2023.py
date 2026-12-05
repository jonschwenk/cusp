"""Logged ice is usable without turning sediment-interval edges into fronts."""
import csv
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/'data/Haralson_2023'

def read(name):
    with (HERE/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def test_logged_ice_recovers_presence_bounds_without_exact_fronts():
    rows=read('processed_haralson_2023.csv')
    assert len(rows)==29
    recovered={r['site_id']:r for r in rows if r['decision']=='retained_logged_ice_presence_bound'}
    assert set(recovered)=={'22HAH001','22HAH002'}
    for station,limit in [('22HAH001',225.0),('22HAH002',276.0)]:
        r=recovered[station]
        assert float(r['obs_limit'])==limit
        assert r['pf_observed']=='1' and r['method']=='aug'
        assert not r['thaw_depth'] and not r['pf_depth']
        assert r['quality_flag_upper_bound_presence']=='True'
        assert r['quality_flag_pf_state_assumed']=='True'
        assert r['quality_flag_summary_statistic']=='False'
        assert not r['probe_replicate_count']

def test_original_probe_measurements_and_unsupported_contacts_remain_distinct():
    rows=read('processed_haralson_2023.csv');audit=read('processing_audit.csv')
    probes=[r for r in rows if r['decision']=='retained_frozen_probe']
    assert len(probes)==27 and sum(r['quality_flag_summary_statistic']=='True' for r in probes)==17
    assert all(r['method']=='tp' and not r['obs_limit'] for r in probes)
    assert len(audit)==92 and sum(r['decision'].startswith('excluded_') for r in audit)==63
    # Unfrozen wording in only one interval is not absence for the whole hole.
    unfrozen=next(r for r in audit if r['site_id']=='22HAH003')
    assert 'unfrozen' in unfrozen['upstream_interval_descriptions']
    assert unfrozen['decision'].startswith('excluded_') and not unfrozen['pf_observed']
    assert all(not r['pf_observed'] for r in audit if r['upstream_refusal_type'] in {'Rock','Bedrock','Other','Unknown'})
