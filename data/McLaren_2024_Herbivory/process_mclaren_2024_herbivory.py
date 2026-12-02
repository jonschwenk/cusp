"""
metadata_schema_version = 1
source_key = "McLaren_2024_Herbivory"
release_clearance = "needs_review"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-02"
source_dataset = "McLaren, Jennie; Uccello, Andrew; Boelman, Natalie; Griffin, Kevin; Gough, Laura; Rastetter, Edward; Rowe, Rebecca; Roy, Austin. Thaw depth measurements from a small mammal experiment near Nome, Toolik and Utqiagvik, 2018-2022. Arctic Data Center. DOIs 10.18739/A2S17SV3G, 10.18739/A2WS8HN8S, 10.18739/A21J97948. Publication dates verified using original DataCite DOI records."
processing_assumptions = ["Retain positive numeric surface-to-frozen-soil thaw depths as field probe detections; retain each treatment/replicate/date measurement independently. Missing values mean unavailable, not absence.", "Exclude underwater-noted measurements until depth reference is resolved, even if numeric; preserve them in the audit."]
temporal_handling = ["Use each actual Date field; verify Year agrees. No entries are manufactured for missing years."]
spatial_handling = ["Use the matching named site's point bounding coordinates from each original EML. CS marks all rows: neither treatments nor replicates have surveyed coordinates here. No transect bearings or point positions are invented."]
manual_steps = []
known_limitations = ["The experimental fencing treatment can change ground conditions and is retained in provenance. Ten replicate positions span a 10-m transect inside each treatment; the map summarizes source-site support only.", "CALM/myThaw and other Toolik/Barrow/Seward data may share regional support but not this fenced herbivory experiment. Original treatment/date/replicate keys are unique. No proximity deduplication; see overlap_review.csv.", "Kling_2025 has one Imnavait watershed summary on the same day as 40 Imnavait experimental probes (2022-08-23). None has equal thaw depth; separate watershed survey and treatment/replicate support are retained. No copied-event evidence was found; shared regional sampling support remains possible."]
external_dependencies = ["Python standard library and three original CSV/EML pairs."]
notes = "Issue #66. CC0 1.0 in each EML. Preserve original creator lists in XML; publication years come from the pinned DataCite DOI records. Source-key year is not a collection date. Release review pending."
"""
import csv
import hashlib
import json
import xml.etree.ElementTree as E
from datetime import datetime
from pathlib import Path

HERE=Path(__file__).resolve().parent


def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n'); w.writeheader(); w.writerows(rows)


def main():
    for n,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/n).read_bytes()).hexdigest()==digest,n
    positions={}
    for region in ['nome','toolik','utqiagvik']:
        root=E.parse(HERE/(region+'.xml')).getroot()
        physical=root.find('dataset/dataTable/physical')
        auth=physical.find('authentication'); assert auth.get('method')=='MD5'
        assert hashlib.md5((HERE/(region+'.csv')).read_bytes()).hexdigest()==auth.text
        for e in root.findall('dataset/coverage/geographicCoverage'):
            desc=e.findtext('geographicDescription'); b=e.find('boundingCoordinates')
            assert b.findtext('northBoundingCoordinate')==b.findtext('southBoundingCoordinate')
            assert b.findtext('eastBoundingCoordinate')==b.findtext('westBoundingCoordinate')
            # Original site abbreviations occur in parentheses at Nome, and in descriptions for the other two regions.
            codes={'nome':{'FA':'Farm','TD':'Tractor','AB':'Ankle'},'toolik':{'ST':'South Toolik','PL':'Pipeline','IM':'Imnavait'},'utqiagvik':{'NO':'NOAA','CE':'Cake Eater','SH':'Shed'}}[region]
            matched=[c for c,s in codes.items() if s in desc]; assert len(matched)==1,desc
            positions[region,matched[0]]=(b.findtext('northBoundingCoordinate'),b.findtext('westBoundingCoordinate'))
    result=[]; audit=[]; rawcounts={}; keys=set()
    for region in ['nome','toolik','utqiagvik']:
        raw=list(csv.DictReader((HERE/(region+'.csv')).open(newline='',encoding='utf-8-sig')));rawcounts[region]=len(raw)
        for r in raw:
            date=datetime.strptime(r['Date'],'%m/%d/%Y').date().isoformat(); assert date[:4]==r['Year']
            key=(region,r['Site'],r['Treatment'],r['Replicate'],date); assert key not in keys; keys.add(key)
            rawdepth=r['ThawDepth (cm)']; note=r.get('Notes','')
            decision='excluded_missing' if rawdepth in ('NA','') else 'review_underwater_reference' if 'water' in note.lower() else 'retained_depth'
            audit.append(dict(region=region,site=r['Site'],date=date,treatment=r['Treatment'],replicate=r['Replicate'],source_depth_cm=rawdepth,notes=note,decision=decision))
            if decision=='retained_depth':
                depth=float(rawdepth); assert depth>0
                lat,lon=positions[region,r['Site']]
                result.append(dict(source='McLaren_2024_Herbivory',site_id='_'.join(key[:4]),date=date,lat=lat,lon=lon,pf_observed=1,
                                   thaw_depth=depth,pf_depth='',obs_limit='',method='tp',quality_flag_coord_site_level=True,
                                   source_region=region,source_site=r['Site'],source_treatment=r['Treatment'],source_replicate=r['Replicate'],source_notes=note))
    assert rawcounts=={'nome':240,'toolik':480,'utqiagvik':600}
    assert len(result)==1238
    write('processed_mclaren_2024_herbivory.csv',result);write('processing_audit.csv',audit)
    print('McLaren:',len(result),'retained;', {d:sum(r['decision']==d for r in audit) for d in sorted({r['decision'] for r in audit})})


if __name__=='__main__': main()
