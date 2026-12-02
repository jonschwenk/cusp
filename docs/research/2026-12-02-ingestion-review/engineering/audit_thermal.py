"""Audit all original ThinIce channels without overwriting duplicate CSV headers.

Usage: python audit_thermal.py INPUT_DIRECTORY [--output thermal_channels.json]
Download the three ZIP files listed in README.md into INPUT_DIRECTORY first.
Only the standard library is required. No permafrost observations are generated.
"""
import argparse
from collections import Counter
import csv
from datetime import datetime
import hashlib
from io import StringIO
import json
from pathlib import Path
from zipfile import ZipFile

EXPECTED={
    'Kamik_F38.zip':'16b8f487c02c65d3e8e74c93a36292a6',
    'Parsons_E02.zip':'16e1fc93123b37c37b1151e4e53f32fe',
    'TukTuk_A12.zip':'3d9580487e30d0ab7711db2bf64daa4c',
}
def parse_date(s):
    for f in ['%m/%d/%y %I:%M %p','%m/%d/%y %H:%M','%Y-%m-%d %H:%M:%S','%m/%d/%Y %H:%M']:
        try:return datetime.strptime(s,f)
        except ValueError:pass
    raise ValueError(s)

def audit(directory):
    result=[];raw_count=0;file_count=0
    for filename,md5 in EXPECTED.items():
        path=directory/filename
        assert hashlib.md5(path.read_bytes()).hexdigest()==md5, filename
        with ZipFile(path) as archive:
            for name in archive.namelist():
                if not name.endswith('.csv'):continue
                file_count+=1
                rows=list(csv.reader(StringIO(archive.read(name).decode('utf-8-sig'))))
                dates=[parse_date(row[0]) for row in rows[1:]]
                assert dates==sorted(dates),name
                raw_count+=len(dates)
                for j,channel in enumerate(rows[0][1:],1):
                    pairs=[(t,float(row[j])) for t,row in zip(dates,rows[1:]) if row[j].strip()]
                    if not pairs:continue
                    times=[t for t,v in pairs];values=[v for t,v in pairs]
                    start=None;longest=0
                    for time,value in pairs:
                        if value>0:start=None
                        else:
                            if start is None:start=time
                            longest=max(longest,(time-start).total_seconds()/86400)
                    result.append(dict(file=name,column_index=j,channel=channel,
                        valid_n=len(pairs),start=min(times).isoformat(),end=max(times).isoformat(),
                        max_gap_hours=max([(b-a).total_seconds()/3600 for a,b in zip(times,times[1:])] or [0]),
                        min_c=min(values),max_c=max(values),positive_n=sum(v>0 for v in values),
                        positive_years=dict(Counter(t.year for t,v in pairs if v>0)),
                        valid_days=len({t.date() for t in times}),optimistic_nonpositive_span_days=longest))
    assert raw_count==52351 and file_count==8 and len(result)==36
    assert max(r['optimistic_nonpositive_span_days'] for r in result)==631.25
    print(f'{file_count} files; {raw_count} timestamp rows; {len(result)} indexed channels; longest optimistic nonpositive span631.25days (<730).')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--output',type=Path,default=Path('thermal_channels.json'))
    args=parser.parse_args()
    args.output.write_text(json.dumps(audit(args.directory),indent=2)+'\n',encoding='utf-8')
