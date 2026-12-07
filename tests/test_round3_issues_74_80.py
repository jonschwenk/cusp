"""Scientific safeguards for the seven original ESS-DIVE campaign families (#74–80)."""
from pathlib import Path
import ast
import hashlib
import json
import runpy
import tomllib

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
 'Rogers_2024_Warming': (245,35,2072),
 'Curtis_2025_Tram': (1232,137,1370),
 'Wales_2020_Bromide': (351,37,353),
 'Arendt_2022_Oxyanion': (65,41,71),
 'Vaughn_2018_Radiocarbon': (9,9,31),
 'Thomas_2024_Rainfall': (3,3,29),
 'Santos_2026_Respiration': (44,42,55),
}

@pytest.mark.parametrize('key',EXPECTED)
def test_original_provenance_metadata_and_deterministic_processor(key):
    p=ROOT/'data'/key
    script=p/f'process_{key.lower()}.py'
    meta=tomllib.loads(ast.get_docstring(ast.parse(script.read_text(encoding='utf-8'))))
    assert meta['source_key']==key and meta['release_clearance']=='needs_review'
    assert meta['permission_basis']=='public_repository_terms'
    assert all(k in meta for k in ['metadata_schema_version','source_dataset','processing_assumptions','temporal_handling','spatial_handling','manual_steps','known_limitations','external_dependencies'])
    manifest=json.loads((p/'input_manifest.json').read_text())
    assert all(hashlib.sha256((p/m['file']).read_bytes()).hexdigest()==m['sha256'] for m in manifest)
    output=p/f'processed_{key.lower()}.csv';before=output.read_bytes()
    runpy.run_path(str(script),run_name='__main__')
    assert output.read_bytes()==before
    d=pd.read_csv(output);audit=pd.read_csv(p/'processing_audit.csv')
    n,coords,raw=EXPECTED[key]
    assert len(d)==n and len(d[['lat','lon']].drop_duplicates())==coords and len(audit)==raw
    assert (d.pf_observed==1).all() and (d.thaw_depth>0).all()
    assert d.pf_depth.isna().all() and d.obs_limit.isna().all()
    assert d.lat.between(-90,90).all() and d.lon.between(-180,180).all()
    assert set(d.method)==({'unknown'} if key=='Vaughn_2018_Radiocarbon' else {'tp'})
    if key=='Vaughn_2018_Radiocarbon':
        assert d.quality_flag_nonstandard_depth_reference.all()
        assert d.quality_flag_method_approximate_or_unknown.all()
    plot=pd.read_csv(p/'review/plot_data.csv')
    assert plot.observations.sum()==n and len(plot)==coords
    overlap=json.loads((p/'overlap_review.json').read_text())
    assert overlap['baseline_count']==84711 and overlap['same_day_within10m_pairs']==0
    assert overlap['removed_cross_source']==0


def test_plot_means_do_not_turn_unlocated_probes_into_points():
    p=ROOT/'data/Rogers_2024_Warming';d=pd.read_csv(p/'processed_rogers_2024_warming.csv');a=pd.read_csv(p/'processing_audit.csv')
    annual=d.loc[d.source_doi!=1784757];nitrogen=d.loc[d.source_doi==1784757]
    assert len(annual)==215 and annual.replicate_count.sum()==1862
    assert len(nitrogen)==30 and nitrogen.replicate_count.sum()==90
    assert not ((d.date.str.startswith('2021')) & d.position.eq('ambient')).any()
    assert sum(a.decision.eq('held_missing_ambient_plot_coordinate'))==180
    r=nitrogen.loc[nitrogen.site_id.eq('2018_ZPW11_AMB_N_A_15N')].iloc[0]
    assert r.thaw_depth==40 and r.lat==pytest.approx(71.27550422) and r.lon==pytest.approx(-156.6402687)
    q=ROOT/'data/Thomas_2024_Rainfall';t=pd.read_csv(q/'processed_thomas_2024_rainfall.csv')
    assert t.replicate_count.sum()==15 and not t.date.str.startswith('2022-07').any()
    assert t.loc[t.site_id.eq('Simulation 1'),'thaw_depth'].iloc[0]==92.4
    assert pd.read_csv(q/'processing_audit.csv').decision.eq('held_unlocated_nearby_july_probes').sum()==14


def test_track_reconstruction_and_nonstandard_reference_are_explicit():
    p=ROOT/'data/Curtis_2025_Tram';d=pd.read_csv(p/'processed_curtis_2025_tram.csv')
    west=d.loc[d.site_id.eq('Tram_1')];east=d.loc[d.site_id.eq('Tram_137')]
    assert west.lat.eq(71.2801917).all() and west.lon.eq(-156.6090722).all()
    assert east.lat.eq(71.2802778).all() and east.lon.eq(-156.6073917).all()
    assert d.quality_flag_coord_lookup_or_interpolated.all() and d.quality_flag_coord_source_flagged.all()
    w=pd.read_csv(ROOT/'data/Wales_2020_Bromide/processed_wales_2020_bromide.csv')
    assert w.quality_flag_nonstandard_depth_reference.all()
    assert w.raw_frost_table_fl.eq('V2').equals(w.quality_flag_coord_source_flagged)


def test_missing_and_inconsistent_coordinates_are_held_without_correction():
    a=pd.read_csv(ROOT/'data/Arendt_2022_Oxyanion/processed_arendt_2022_oxyanion.csv')
    assert not a.site_id.eq('BEO17_DTLB_N_12_0').any()
    s=pd.read_csv(ROOT/'data/Santos_2026_Respiration/processed_santos_2026_respiration.csv')
    assert not s.site_id.isin(['resp29','resp31']).any()
    assert s.loc[s.site_id.eq('resp30'),'thaw_depth'].iloc[0]==48.825


def test_issue_reviews_have_exact_self_contained_sections():
    headings=['Coordinates','Time coverage','Duplication check','Interpretation','Reuse terms','Validation and files','Potential blockers for ingestion']
    report=(ROOT/'docs/research/2026-12-07-ingestion-review/issues-74-80.md').read_text(encoding='utf-8')
    for n in range(74,81):
        text=report.split(f'<!-- Issue #{n} -->',1)[1].split('<!-- Issue #',1)[0]
        assert [line[3:] for line in text.splitlines() if line.startswith('## ')]==headings
        assert 'observations supported for review' in text and 'coordinate pairs' in text
        assert 'github.com/jonschwenk/cusp/' in text and 'ingestion_review.png' in text and 'plot_data.csv' in text
