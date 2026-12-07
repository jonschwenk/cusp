"""An archive refresh must preserve history and not append corrected copies."""
import hashlib
import importlib.util
import json
from pathlib import Path
import pandas as pd
import pytest

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'data/Moore_et_al_2025'
SPEC=importlib.util.spec_from_file_location('smalt_update_test',FOLDER/'process_moore_et_al_2025.py')
MODULE=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(MODULE)

def test_approved_history_stays_exact_outside_identified_location_holds():
    baseline=pd.read_csv(FOLDER/'approved_baseline_moore_2025.csv')
    current=pd.read_csv(FOLDER/'processed_moore_et_al_2025.csv')
    legacy=current.loc[current.source_update_status.eq('previously_approved_unchanged')]
    expected=baseline.loc[~(baseline.site_id.isin(MODULE.ROCHA_REVIEW_SITES)&baseline.date.eq('2013-08-11'))]
    keys=['site_id','date','lat','lon','method']
    pd.testing.assert_frame_equal(legacy[baseline.columns].sort_values(keys).reset_index(drop=True),expected.sort_values(keys).reset_index(drop=True),check_dtype=False,check_exact=False,rtol=0,atol=1e-12)
    assert len(legacy)==18940 and len(current)==20278

def test_new_points_preserve_native_identity_and_seasonal_depth_meaning():
    current=pd.read_csv(FOLDER/'processed_moore_et_al_2025.csv')
    new=current.loc[current.source_update_status.ne('previously_approved_unchanged')]
    assert len(new)==1338 and new.pf_depth.isna().all() and new.obs_limit.isna().all()
    assert new.quality_flag_pf_state_assumed.all()
    assert new.source_csv_data_rows.notna().all()
    scotty=new.loc[new.source_update_status.eq('new_2023_2024_survey')]
    assert len(scotty)==320 and scotty.source_raw_row_count.sum()==970
    assert not scotty.quality_flag_summary_statistic.any()
    assert {x[:4] for x in scotty.date}=={'2023','2024'}
    for row in scotty.itertuples():assert len(json.loads(row.source_native_plot_point_ids))==1
    corrected=new.loc[new.source_update_status.eq('newly_usable_source_date_correction')]
    assert len(corrected)==1018 and corrected.quality_flag_source_unit_or_code_recoded.all()
    # Two independent equal-valued probes remain a mean, unlike copied
    # soil-moisture companion rows for one original point.
    equal_replicates=new.loc[new.site_id.eq('NS_AlaskaTundraFire')&new.thaw_depth.eq(75)&new.source_native_plot_point_ids.str.contains('Floodplain 1-1',na=False)]
    assert len(equal_replicates)==1 and equal_replicates.quality_flag_summary_statistic.all()
    assert new.loc[new.method.eq('unknown'),'quality_flag_method_approximate_or_unknown'].all()

def test_republished_rocha_points_and_old_line_means_are_both_withheld():
    held=pd.read_csv(FOLDER/'deferred_rocha_date_conflicts.csv')
    legacy=pd.read_csv(FOLDER/'deferred_legacy_location_means.csv')
    assert len(held)==253 and len(legacy)==5
    assert set(held.site_id)==set(legacy.site_id)==MODULE.ROCHA_REVIEW_SITES
    assert set(held.date)=={'2018-08-26'} and set(legacy.date)=={'2013-08-11'}
    current=pd.read_csv(FOLDER/'processed_moore_et_al_2025.csv')
    assert not current.site_id.isin(MODULE.ROCHA_REVIEW_SITES).any()

def test_unknown_snapshot_fails_before_overwriting_output(tmp_path):
    bad=tmp_path/'wrong.csv';bad.write_text('not the verified archive')
    target=tmp_path/'output.csv';target.write_text('preserve me')
    with pytest.raises(RuntimeError,match='Unexpected SMALT archive'):
        MODULE.main(input_file=bad,output_file=target)
    assert target.read_text()=='preserve me'

def test_changed_approved_snapshot_is_not_silently_accepted(tmp_path):
    (tmp_path/'approved_baseline_moore_2025.csv').write_text('altered historical data')
    with pytest.raises(RuntimeError,match='approved Moore baseline snapshot changed'):
        MODULE.reconcile_archive_update(pd.DataFrame(),pd.DataFrame(),tmp_path)

@pytest.fixture(scope='module')
def farmers():
    if not MODULE.INPUT_FILE.exists():pytest.skip('Authenticated large raw CSV not available')
    df=pd.read_csv(MODULE.INPUT_FILE,low_memory=False)
    return df.loc[df.site_name.isin(MODULE.FARMERS_LOOP_SPECS)&df.ALT.ne(-9999)].copy()

def test_lexical_plot_order_is_restored_without_relaxing_original_guards(farmers):
    repaired=MODULE.repair_farmers_loop_import(farmers)
    assert len(repaired)==1917
    assert repaired._date_repaired.sum()==1488 and repaired._coord_repaired.all()
    assert not repaired.date.str.startswith('2005-').any()

def test_ambiguous_plot_tie_reordering_still_fails_independent_vectors(farmers):
    rows=farmers.loc[farmers.site_name.eq('Farmers-T1')&farmers.date.eq('2007-01-10')&farmers['plot'].eq('Farmers-T1-1')]
    assert len(rows)==3
    changed=farmers.copy();changed.loc[rows.index,'ALT']=rows.ALT.iloc[::-1].to_numpy()
    with pytest.raises(RuntimeError,match='depth-vector validation changed'):
        MODULE.repair_farmers_loop_import(changed)
