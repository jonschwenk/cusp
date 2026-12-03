"""
metadata_schema_version = 1
source_key = "Schuuring_2024"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-02"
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
processing_assumptions = [
  "Retain all 557 positive frost-tube thaw measurements at 79 native plots in four grids. These are seasonal field depths, not annual maxima. Preserve native plot identifiers, dates and raw values.",
  "The 75 literal '-' values are missing measurements, not absences. Audit every one of the 632 raw rows. Retain 282 numeric native-grid 5/6 measurements at a shared representative position for the two remaining published grids, preserving both candidate positions and unresolved individual-grid identity.",
  "Only match native grids 1/2 to identically labelled Table S1 grids after verifying their independently reported vertical ranges agree exactly: 6.51 m and 4.58 m. Do not join native 5/6 to individual paper 3/4 IDs by sorted order or elimination. The paper and workbook each cover four grids; after matching 1/2 independently, the two remaining positions jointly locate the remaining site, without identifying either native grid.",
  "Thaw depths were corrected to ground surface by the original observers, subtracting exposed tube length. Frozen-front state is interpreted in the study's permafrost context (PA); no exact persistent permafrost-table depth is assigned.",
]
temporal_handling = ["Preserve each original Excel calendar date in 2021. Do not substitute week-since-snowmelt, publication dates or the installed-in-2020 year."]
spatial_handling = [
  "Convert Table S1 degrees/decimal minutes to decimal degrees and use the source grid coordinate for each plot. CS/CI identify shared grid lookup support; no within-grid bearings or surveyed plot coordinates are invented.",
  "The paper reports 8 by 20 m grids with 1-square-metre plots. Datum and survey accuracy are unspecified; treat geographic coordinates as WGS84 with CF and retain original coordinate strings. Do not claim a measured point uncertainty.",
]
manual_steps = [
  "Extract unchanged Raw Data.xlsx and Explanation of variables.xlsx from the author Zenodo v1.0 ZIP; preserve their pinned SHA-256 bytes as raw_data.xlsx and variable_dictionary.xlsx.",
  "User downloaded the original paper Supporting Information S1 DOCX into Downloads on 2026-12-02 after two normal publisher routes returned agent HTTP403; copied unchanged as supporting_information.docx. Exact filename, source URL and digest are recorded in README.md/input_sha256.json.",
]
known_limitations = [
  "Native grid 6 has a 2.24 m vertical range matching paper grid 3, but native grid 5 has 6.28 m, conflicting with paper grid 4's 5.01 m. Do not assign either native ID to an individual paper grid. Both use the midpoint of the two remaining published grid positions as coarser two-grid site support; the erratum's corrected grid 3/4 positions/elevations are preserved in the supplement.",
  "The nominal NIRD NetCDF is empty/fill-valued with no thaw variable, although its provider MD5 matches. Actual usable bytes are the companion workbook. The author explicitly links these data to NIRD's CC BY 4.0 deposit; software GPL terms are not silently applied to the measurement extraction.",
  "Frost tubes were installed to 100-140 cm below ground, but per-tube limits are not supplied. No observation limit or non-detection is manufactured from that protocol range. Numeric measurements retain their reported meaning; no universal 100 cm censoring threshold is imposed.",
  "The paper acknowledges linear deviation of frost-tube measurements. No undocumented bias correction is applied to the reported field depths.",
  "CALM and other Svalbard measurements are compared by source identity, date, support and depth in overlap_review.csv; no proximity-only deletions are performed.",
]
external_dependencies = ["Python standard library; openpyxl; original pinned workbooks and user-supplied original DOCX. Matplotlib for the separate review map."]
notes = "CUSP issue #60. NIRD explicitly declares CC BY 4.0 and the original author's Zenodo description states the bundled data are also published there. Cite both accessed Zenodo workbook and NIRD data record, preserving original authors. Supporting paper is CC BY. This linked measurement-data reuse basis is distinct from GPL software; scientific/release clearance remains needs_review."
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
        decision='excluded_missing' if not numeric else 'retained_depth' if grid in [1,2] else 'retained_depth'
        a=dict(source_row=n,site_id=r['Plot'],native_grid=grid,column=r['Column'],row=r['Row'],date=date,
               source_thaw_depth_cm=value,relative_elevation_m=r['Relative elevation'],decision=decision)
        audit.append(a)
        if decision=='retained_depth':
            assert value<=140
            key=(r['Plot'],date);assert key not in keys;keys.add(key)
            shared=grid in [5,6]
            position=dict(lat=(grids[3]['lat']+grids[4]['lat'])/2,lon=(grids[3]['lon']+grids[4]['lon'])/2,coordinate_string='shared midpoint of '+grids[3]['coordinate_string']+' and '+grids[4]['coordinate_string'],vertical_range_m='') if shared else grids[grid]
            retained.append(dict(source=SOURCE,site_id=r['Plot'],lat=position['lat'],lon=position['lon'],date=date,
                pf_observed=1,thaw_depth=value,pf_depth='',obs_limit='',method='tt',
                quality_flag_coord_site_level=True,quality_flag_coord_lookup_or_interpolated=True,
                quality_flag_coord_source_flagged=True,quality_flag_pf_state_assumed=True,
                source_row=n,native_grid=grid,paper_grid='' if shared else grid,grid_coordinate=position['coordinate_string'],
                coordinate_support='two published grid positions jointly; individual native-grid identity unknown' if shared else 'single identified grid position',
                candidate_paper_grids='3;4' if shared else str(grid),
                candidate_coordinates=';'.join(grids[g]['coordinate_string'] for g in [3,4]) if shared else grids[grid]['coordinate_string'],
                grid_vertical_range_m=position['vertical_range_m'],source_column=r['Column'],source_row_in_grid=r['Row'],
                days_since_snowmelt=r['Days since snowmelt'],week_of_thaw=r['Week of Thaw']))
    assert Counter(r['decision'] for r in audit)=={'retained_depth':557,'excluded_missing':75}
    assert len({r['site_id'] for r in retained})==79
    write('processed_schuuring_2024.csv',retained);write('processing_audit.csv',audit)
    print('Schuuring_2024: 632 rows -> 557 retained; 75 missing. 79 plots at two individual grid positions plus one shared two-grid site position.')

if __name__=='__main__':main()
