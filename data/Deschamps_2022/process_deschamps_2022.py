"""
metadata_schema_version = 1
source_key = "Deschamps_2022"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Deschamps, Lucas and colleagues (2022). Deschamps et al. 2022 Journal of Ecology: data and codes. Figshare version 2. https://doi.org/10.6084/m9.figshare.21551970.v2. Related field-method paper https://doi.org/10.1111/1365-2745.14037."
processing_assumptions = ["Extract all 430 measured subplot/date means from 2-4 probes within each physical subplot. These source summaries are scientifically acceptable but require an individual subplot location. Hold all 430 and write only deferred_observations.csv.", "Correct original years0017/0018/0019 to 2017/2018/2019 using the Year field and paper methods, preserving original date/year and RC."]
temporal_handling = ["Keep actual month/day and corrected campaign year from the measurement CSV; the paper methods explicitly date these measurements to summers 2017-2019."]
spatial_handling = ["Original paper locates Qarlikturvik valley at 73 degrees08 minutes N,80 degrees00 minutes W. It does not locate ROC3/ROC6/ROC7/ROC8 experimental blocks or their subplots. Four blocks are at least500 m apart. The 70 square km valley coordinate cannot replace individual subplot support; canonical lat/lon stay blank."]
manual_steps = ["Extract original Data/Thaw_depth.csv from Figshare file 38202795; retain unchanged bytes. The pinned Figshare API record supplies version and CC BY 4.0 terms."]
known_limitations = ["Revisit when actual block/subplot maps or source positions/documented geometry support individual subplot locations. Within-subplot means and repeated dates are acceptable; generic valley support is the sole new coordinate failure."]
external_dependencies = ["Python standard library and pinned original thaw CSV and archive metadata. Separate map/overlap workflows require matplotlib/scipy."]
notes = "Issue #69. Archive declares CC BY 4.0. Report reuse evidence for maintainer decision; needs_review does not block scientific processing. Original paper methods sections 2.1, 2.2, 2.3.2 establish site coordinate, block design, dates, probing and averaging."
"""
import csv
import hashlib
import json
from datetime import date
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    for name,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    raw=list(csv.DictReader((HERE/'Thaw_depth.csv').open(encoding='utf-8-sig',newline='')))
    assert len(raw)==430
    rows=[];keys=set()
    for i,r in enumerate(raw,2):
        yyyy,mm,dd=map(int,r['Date'].split('-'));year=int(r['Year'])
        assert yyyy==year and year in {17,18,19}
        observed=date(2000+year,mm,dd).isoformat();depth=float(r['Thaw_depth']);assert 0<depth<=53
        site='_'.join([r['Parcelle'],r['Fertilization'].replace(' ','-'),r['Grazing']])
        key=(site,observed);assert key not in keys;keys.add(key)
        rows.append(dict(source='Deschamps_2022',site_id=site,date=observed,lat='',lon='',
                         pf_observed=1,thaw_depth=depth,pf_depth='',obs_limit='',method='tp',
                         quality_flag_summary_statistic=True,quality_flag_coord_site_level=True,
                         quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,
                         quality_flag_source_unit_or_code_recoded=True,source_row=i,source_date=r['Date'],source_year=r['Year'],
                         source_block=r['Parcelle'],source_fertilization=r['Fertilization'],source_grazing=r['Grazing'],
                         source_coordinate='73 degrees 08 minutes N; 80 degrees 00 minutes W',
                         coordinate_support='published study-site position, not individual block GPS',decision='held_missing_individual_subplot_coordinate'))
    assert {r['source_block'] for r in rows}=={'ROC3','ROC6','ROC7','ROC8'}
    assert not list(HERE.glob('processed_*.csv')), 'Deferred source must not have build-discoverable output'
    for filename in ['deferred_observations.csv','processing_audit.csv']:
        with (HERE/filename).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
    print('Deschamps_2022:0 eligible;430 subplot/date means held without individual subplot coordinates')


if __name__=='__main__':main()
