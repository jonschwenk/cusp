"""Guard the maintainer's individual-observation coordinate requirement."""
import csv
import importlib.util
from pathlib import Path
import pytest

ROOT=Path(__file__).resolve().parents[1]
EXPECTED={'DGGS_2025_NPRA':23,'Haralson_2023':29,'Palmtag_2022':270,'Schneider_2021_Mongolia':54,'Pond_Inlet_2025':36,'Council_2025':40,'Yamal_2007_2008':37,'Schuuring_2024':0,'Leffler_2025_Old_Chevak':54,'Ely_2024':58,'McLaren_2024_Herbivory':0,'Kolari_2026':20,'Voigt_2023':178,'Deschamps_2022':0,'Amec_2018_Inuvik':10,'Stantec_2023_Iqaluit':7,'DOWL_2009_Haines':8,'Loranty_2018':0}
CHANGED={'Palmtag_2022','Schuuring_2024','Ely_2024','McLaren_2024_Herbivory','Deschamps_2022','DOWL_2009_Haines','Loranty_2018'}

@pytest.mark.parametrize('source',EXPECTED)
def test_staged_source_coordinate_count(source):
    folder=ROOT/'data'/source
    if source in CHANGED:
        script=next(folder.glob('process_*.py'))
        spec=importlib.util.spec_from_file_location('coordinate_contract_'+source,script)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        module.main()
    files=list(folder.glob('processed_*.csv'))
    if EXPECTED[source]==0:
        assert not files
        with (folder/'deferred_observations.csv').open(encoding='utf8') as f:
            assert all(not r['lat'] and not r['lon'] for r in csv.DictReader(f))
    else:
        assert len(files)==1
        with files[0].open(encoding='utf-8-sig') as f:
            rows=list(csv.DictReader(f))
        assert len(rows)==EXPECTED[source]
        assert all(-180<=float(r['lon'])<=180 and -90<=float(r['lat'])<=90 for r in rows)
        assert all('representative' not in r.get('coordinate_support','').lower() for r in rows)
        if source=='Ely_2024':assert all(r['source_gps_sample'] and r['coordinate_support']=='surveyed colocated sample' for r in rows)
        if source=='DOWL_2009_Haines':assert all(r['source_plan_sheet'] and r['source_map_pdf_page'] for r in rows)
