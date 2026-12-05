"""
metadata_schema_version = 1
source_key = "Schuuring_2024"
release_clearance = "deferred"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = '''
Schuuring, Sil; University Centre in Svalbard (2024). Active layer thaw and
vegetation data for a study of soil thaw and vegetation relationship in Svalbard.
NIRD RDA, version 1. https://doi.org/10.11582/2024.00092.
Actual measurement workbooks recovered from Schuuring, Sil (2024), companion
author archive v1.0: https://doi.org/10.5281/zenodo.11402162.
Related paper: Schuuring and colleagues (2024), High Arctic Vegetation Communities
With a Thick Moss Layer Slow Active Layer Thaw, JGR Biogeosciences 129,
e2023JG007880. https://doi.org/10.1029/2023JG007880.
'''
processing_assumptions = ["Extract and audit all 632 workbook rows: 557 positive seasonal frost-tube depths from 79 native plots, 75 missing readings. Preserve actual dates, plot, row, column and measured depths in deferred_observations.csv; do not create a build-discoverable processed CSV.", "Positive field depths remain valid measurements, but all 557 lack source-reported or reasonably reconstructed individual tube positions. No averaging or synthetic coordinates can cure that gap."]
temporal_handling = ["Preserve each original Excel calendar date in 2021. Do not substitute week-since-snowmelt, publication dates or the installed-in-2020 year."]
spatial_handling = ["Table S1 locates four 8 by 20 m grids, not the individual tubes. Workbook row/column supplies relative topology but no documented georeferenced grid origin and bearing. Main paper Figure 1 maps grid markers; supplement Figure S1 contains statistical models, not tube locations.", "Native grids 1/2 independently match paper grid labels and vertical ranges; native 5/6 to paper 3/4 remains unresolved. Even grids 1/2 need individual tube-position reconstruction. Hold all numeric readings; candidate grid coordinates are provenance only and lat/lon remain blank."]
manual_steps = [
  "Extract unchanged Raw Data.xlsx and Explanation of variables.xlsx from the author Zenodo v1.0 ZIP; preserve their pinned SHA-256 bytes as raw_data.xlsx and variable_dictionary.xlsx.",
  "User downloaded the original paper Supporting Information S1 DOCX into Downloads on 2026-12-02 after two normal publisher routes returned agent HTTP403; copied unchanged as supporting_information.docx. Exact filename, source URL and digest are recorded in README.md/input_sha256.json.",
]
known_limitations = ["Revisit when original individual tube positions or georeferenced grid origin/bearing and a verified native-grid crosswalk are available. Do not use any grid center or two-grid midpoint as an individual tube coordinate.", "The nominal NIRD NetCDF is empty/fill-valued; actual measurements come from the pinned author workbook. Original dates and cm units remain usable. Installed tube range 100-140 cm does not establish per-tube observation limits."]
external_dependencies = ["Python standard library; openpyxl; original pinned workbooks and user-supplied original DOCX. Matplotlib for the separate review map."]
notes = "CUSP issue #60. NIRD explicitly declares CC BY 4.0 and the original author's Zenodo description states the bundled data are also published there. Cite both accessed Zenodo workbook and NIRD data record, preserving original authors. Supporting paper is CC BY. This linked measurement-data reuse basis is distinct from GPL software; scientific/release clearance is deferred for missing individual tube coordinates."
"""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import openpyxl

HERE=Path(__file__).resolve().parent
SOURCE='Schuuring_2024'
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def supporting_grids():
    with ZipFile(HERE/'supporting_information.docx') as archive:
        root=ET.fromstring(archive.read('word/document.xml'))
    tables=[]
    for table in root.iter(W+'tbl'):
        rows=[[''.join(n.text or '' for n in cell.iter(W+'t')) for cell in row.findall(W+'tc')] for row in table.findall(W+'tr')]
        if rows and rows[0][0]=='Grid number':tables.append(rows)
    assert len(tables)==1
    grids={}
    for row in tables[0][1:]:
        grid=int(re.fullmatch(r'Grid (\d)',row[0])[1])
        vertical=float(row[1].replace(',','.').split()[0])
        match=re.search(r'N(\d+)°([\d.]+) E(\d+)°([\d.]+)',row[2])
        assert match is not None,row
        a,b,c,d=map(float,match.groups())
        grids[grid]=dict(lat=a+b/60,lon=c+d/60,coordinate_string=match[0],vertical_range_m=vertical)
    assert set(grids)=={1,2,3,4}
    assert grids[1]['coordinate_string']=='N78°12.784 E15°42.180'
    assert grids[2]['coordinate_string']=='N78°12.677 E15°41.482'
    return grids

def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)

def main():
    for name,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    workbook=openpyxl.load_workbook(HERE/'raw_data.xlsx',data_only=True)
    cells=list(workbook.active.values)
    raw=[dict(zip(cells[0],r)) for r in cells[1:]]
    assert len(raw)==632 and len({r['Plot'] for r in raw})==79
    assert Counter(r['Grid'] for r in raw)=={1:160,2:152,5:160,6:160}
    grids=supporting_grids(); by_grid=defaultdict(list)
    for r in raw:by_grid[r['Grid']].append(r)
    observed_ranges={g:max(r['Relative elevation'] for r in rows)-min(r['Relative elevation'] for r in rows) for g,rows in by_grid.items()}
    assert observed_ranges=={1:6.51,2:4.58,5:6.28,6:2.24}
    for grid in [1,2]:assert observed_ranges[grid]==grids[grid]['vertical_range_m']
    audit=[];retained=[];keys=set()
    for n,r in enumerate(raw,2):
        grid=r['Grid']; value=r['Thaw depth']; numeric=isinstance(value,(int,float))
        assert numeric or value=='-',(n,value)
        if numeric:assert value>0
        if hasattr(r['Date'],'date'):
            date=r['Date'].date().isoformat();assert date.startswith('2021-')
        else:
            assert r['Date']=='-' and not numeric,(n,r['Date'],value)
            date='-'
        decision='excluded_missing' if not numeric else 'held_missing_individual_tube_coordinate'
        a=dict(source_row=n,site_id=r['Plot'],native_grid=grid,column=r['Column'],row=r['Row'],date=date,
               source_thaw_depth_cm=value,relative_elevation_m=r['Relative elevation'],decision=decision)
        audit.append(a)
        if numeric:
            assert value<=140
            key=(r['Plot'],date);assert key not in keys;keys.add(key)
            shared=grid in [5,6]
            position=dict(coordinate_string='',vertical_range_m='') if shared else grids[grid]
            retained.append(dict(source=SOURCE,site_id=r['Plot'],lat='',lon='',date=date,
                pf_observed=1,thaw_depth=value,pf_depth='',obs_limit='',method='tt',
                quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=True,
                quality_flag_coord_source_flagged=True,quality_flag_pf_state_assumed=True,
                source_row=n,native_grid=grid,paper_grid='' if shared else grid,grid_coordinate=position['coordinate_string'],
                coordinate_support='individual tube position unresolved; paper-grid identity also unresolved' if shared else 'individual tube position unresolved; grid reference only',
                candidate_paper_grids='3;4' if shared else str(grid),
                candidate_coordinates=';'.join(grids[g]['coordinate_string'] for g in [3,4]) if shared else grids[grid]['coordinate_string'],
                grid_vertical_range_m=position['vertical_range_m'],source_column=r['Column'],source_row_in_grid=r['Row'],
                days_since_snowmelt=r['Days since snowmelt'],week_of_thaw=r['Week of Thaw']))
    assert Counter(r['decision'] for r in audit)=={'held_missing_individual_tube_coordinate':557,'excluded_missing':75}
    assert len({r['site_id'] for r in retained})==79
    assert not list(HERE.glob('processed_*.csv')), 'Deferred source must not have build-discoverable output'
    write('deferred_observations.csv',retained);write('processing_audit.csv',audit)
    print('Schuuring_2024: 632 rows -> 0 eligible; 557 held without individual tube coordinates; 75 missing.')

if __name__=='__main__':main()
