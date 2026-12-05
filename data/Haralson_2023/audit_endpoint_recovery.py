"""Reproduce the additional field/companion review requested in issue 53."""
from collections import Counter
import csv,hashlib,json,re
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import openpyxl

HERE=Path(__file__).resolve().parent
FIELD='rdf2023_012_2022-astar-field-station-data.zip'
COMPANION='rdf2023_013_2022-astar-sample-descriptions.zip'

def table(zname,member,sheet):
    with ZipFile(HERE/zname) as z:
        wb=openpyxl.load_workbook(BytesIO(z.read(member)),data_only=True)
    values=list(wb[sheet].values)
    return [dict(zip(values[0],r)) for r in values[1:] if r[0]]

def main():
    field=table(FIELD,'data/rdf2023_012_field-station-interval-data.xlsx','ASTAR_intervals_2022')
    samples=table(COMPANION,'data/rdf2023_013_analytical-sample-data.xlsx','astar_samples_2022')
    by_station={}
    for r in field:by_station.setdefault(r['field_station_number'],[]).append(r)
    excluded={k:v for k,v in by_station.items() if v[0]['refusal_type']!='Frozen ground (ice)'}
    review=[]
    for station,rows in sorted(excluded.items()):
        sr=[r for r in samples if r['field_station_number']==station]
        ice=[r for r in rows if re.search(r'\bice\b',str(r['interval_desc'] or ''),re.I)]
        decision='recover_logged_ground_ice_presence_bound' if ice else 'held_no_demonstrated_frozen_endpoint_or_permafrost_absence'
        review.append(dict(site_id=station,refusal_type=rows[0]['refusal_type'],refusal_depth_cm=rows[0]['refusal_depth_cm'],station_description=rows[0]['station_description'],sampling_method=rows[0]['data_collection_method'],intervals=[{k:r[k] for k in ['interval_label','interval_depth_top_cm','interval_depth_bottom_cm','interval_desc']} for r in rows],companion_sample_count=len(sr),companion_descriptions=[dict(interval_label=r['interval_label'],sample_description=r['sample_description'],sample_description_date=r['sample_description_date']) for r in sr],ice_interval_labels=[r['interval_label'] for r in ice],decision=decision))
    assert len(field)==151 and len(by_station)==92 and len(excluded)==65 and len(samples)==83
    recovered=[r for r in review if r['ice_interval_labels']]
    assert {r['site_id'] for r in recovered}=={'22HAH001','22HAH002'}
    report=dict(review_date='2026-12-05',maintainer_instruction='https://github.com/jonschwenk/cusp/issues/53#issuecomment-7443212426',field_intervals=len(field),field_stations=len(by_station),formerly_excluded_stations=len(excluded),companion_samples=len(samples),formerly_excluded_stations_with_companion_samples=sum(bool(r['companion_sample_count']) for r in review),formerly_excluded_refusal_types=dict(Counter(str(v[0]['refusal_type'] or 'blank') for v in excluded.values())),recovered_ground_ice_stations=[r['site_id'] for r in recovered],retained_probe_observations=27,recovered_presence_bounds=2,eligible_total=29,remaining_held=63,sha256={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in [FIELD,COMPANION,'rdf2023_012.pdf','rdf2023_013.pdf']},interpretation='Exact field ice intervals support frozen presence by their bottoms, not an exact thaw/permafrost boundary. Late-summer permafrost interpretation remains assumed. Companion laboratory samples were air-dried before description; wet/dry/moist labels and lab dates do not establish original field frozen state. Unknown or rock contacts and unlabeled intervals are not permafrost non-detections.',station_reviews=review)
    (HERE/'endpoint_recovery_audit.json').write_text(json.dumps(report,indent=2,default=str)+'\n',encoding='utf-8')
    print({k:v for k,v in report.items() if k!='station_reviews'})

if __name__=='__main__':main()
