"""
metadata_schema_version = 1
source_key = "Deschamps_2022"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = "Deschamps, Lucas and colleagues (2022). Deschamps et al. 2022 Journal of Ecology: data and codes. Figshare version 2. https://doi.org/10.6084/m9.figshare.21551970.v2. Related field-method paper https://doi.org/10.1111/1365-2745.14037."
processing_assumptions = ["Retain all 430 measured subplot-date thaw-depth means. Original methods specify a graduated steel probe reaching frozen soil, with 2-4 positions averaged per subplot/date. Preserve treatment, grazing and block IDs; SS marks the published means.", "Repair source years 0017/0018/0019 to 2017/2018/2019 only after checking against the Year field and the paper's explicit measurement seasons. Preserve the raw date/year and RC flag. No dates are assigned to the paper's publication year."]
temporal_handling = ["Keep actual month/day and corrected campaign year from the measurement CSV; the paper methods explicitly date these measurements to summers 2017-2019."]
spatial_handling = ["Use the original paper's Qarlikturvik study-site coordinate, 73 degrees 08 minutes N, 80 degrees 00 minutes W, as a shared approximate location for every experimental block. CS/CI/CF identify site-level coordinate lookup and coarse support. This is not a surveyed block/subplot position.", "The four blocks are at least 500 m apart in a valley reported as roughly 70 square km with surrounding upland. No finite block-position error bound is invented. The source minute precision and missing plot coordinates are preserved as provenance; these observations must not be used as precisely located 30 m samples."]
manual_steps = ["Extract original Data/Thaw_depth.csv from Figshare file 38202795; retain unchanged bytes. The pinned Figshare API record supplies version and CC BY 4.0 terms."]
known_limitations = ["These are treatment-experiment summer visits, not annual maximum ALT. Treatments may alter ground conditions and are retained.", "Previous deferral for lack of individual block GPS was unnecessary: documented study-site support can be retained honestly with spatial flags. No claim of surveyed subplot coordinates is made.", "Independent repeat dates and treatment groups are retained. Compare original experiment identities against CALM/Canadian sources; no proximity-only removal. See overlap_review.csv."]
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
        rows.append(dict(source='Deschamps_2022',site_id=site,date=observed,lat=73+8/60,lon=-80,
                         pf_observed=1,thaw_depth=depth,pf_depth='',obs_limit='',method='tp',
                         quality_flag_summary_statistic=True,quality_flag_coord_site_level=True,
                         quality_flag_coord_lookup_or_interpolated=True,quality_flag_coord_source_flagged=True,
                         quality_flag_source_unit_or_code_recoded=True,source_row=i,source_date=r['Date'],source_year=r['Year'],
                         source_block=r['Parcelle'],source_fertilization=r['Fertilization'],source_grazing=r['Grazing'],
                         source_coordinate='73 degrees 08 minutes N; 80 degrees 00 minutes W',
                         coordinate_support='published study-site position, not individual block GPS',decision='retained_measured_subplot_mean'))
    assert {r['source_block'] for r in rows}=={'ROC3','ROC6','ROC7','ROC8'}
    for filename in ['processed_deschamps_2022.csv','processing_audit.csv']:
        with (HERE/filename).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
    print('Deschamps_2022:430 measured subplot/date means retained; coarse shared study-site location; no exclusions')


if __name__=='__main__':main()
