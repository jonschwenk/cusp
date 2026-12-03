"""Re-extract every original factual log header for independent input checks.

Run: python extract_profiles_from_original.py original.pdf --output /tmp/check.csv
The extraction does not copy log prose or the full report into the source package.
"""
import argparse,csv,hashlib,re
from datetime import datetime
from pathlib import Path
from pypdf import PdfReader
SHA256='d8d8fd5d5a77417569a3ba8d26fdd2313a0f9e295743671c4b763cbefb4d6d94'
def extract(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==SHA256
    rows=[]
    # Skip the CAD-heavy map sheets: only original Appendix B log pages can
    # supply observation records. This range includes all actual dated logs.
    reader=PdfReader(path)
    for page in range(112,228):
        p=reader.pages[page-1]
        s=p.extract_text();hole=re.search(r'HOLE #\s*(\d+)',s);pit=re.search(r'TEST PIT #\s*(\d+)',s)
        if not (hole or pit):continue
        date=re.search(r'Date:\s*(\d+/\d+/\d+)\s*-\s*(\d+/\d+/\d+)',s);assert date,(page,'date')
        total=re.search(r'Total Depth:\s*([\d.]+)\s*feet',s);assert total,(page,'bottom')
        station=re.search(r'Station / Location:\s*(\d+\+\d+|MP\s+\d+)',s);offset=re.search(r'Offset:[ \t]*([\d.]+[LR]?)?',s);method=re.search(r'Drilling Method:\s*(Hollow-Stem Auger|Test Pit)',s)
        ispit=bool(pit) or (method and method[1].strip()=='Test Pit')
        date0=datetime.strptime(date[1],'%m/%d/%Y').date().isoformat();date1=datetime.strptime(date[2],'%m/%d/%Y').date().isoformat();assert date0==date1
        rows.append(dict(site_id=(hole or pit)[1].strip(),source_log_type='test_pit' if ispit else 'test_boring',source_pdf_page=page,date=date1,
            bottom_ft=total[1],station=station[1].strip() if station else '',offset=(offset[1] or '').strip() if offset else '',source_method='Test Pit' if ispit else method[1].strip(),
            refusal='refusal' in s.lower(),uppercase_frozen_description=bool(re.search(r'\bFROZEN\b',s)),decision='review_pit_state_not_covered_by_boring_summary' if ispit else 'retained_bounded_non_detection'))
    assert len(rows)==116 and sum(x['source_log_type']=='test_boring' for x in rows)==95
    assert len({r['site_id'] for r in rows})==116
    return rows
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pdf',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    rows=extract(a.pdf)
    with a.output.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
    print('Re-extracted 116 factual profiles:',a.output)
if __name__=='__main__':main()
