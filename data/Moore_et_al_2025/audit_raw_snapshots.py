"""Compare two authenticated archive snapshots without treating reformatting as additions.

python data/Moore_et_al_2025/audit_raw_snapshots.py --previous /path/to/old.csv
The current input defaults to this source folder. Old raw data are not committed.
"""
from pathlib import Path
import argparse,collections,hashlib,json
import pandas as pd

HERE=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous',type=Path,required=True)
    parser.add_argument('--current',type=Path,default=HERE/'ABoVE_Soil_ThawDepth_Moisture_Validation_V2.csv')
    parser.add_argument('--output',type=Path,default=HERE/'raw_comparison_reproduced.json')
    args=parser.parse_args()
    frames={label:pd.read_csv(p,low_memory=False) for label,p in [('previous',args.previous),('current',args.current)]}
    assert list(frames['previous'].columns)==list(frames['current'].columns)
    combined=pd.concat(frames,ignore_index=False).reset_index(level=0).rename(columns={'level_0':'snapshot'})
    hashes=pd.util.hash_pandas_object(combined.drop(columns='snapshot'),index=False)
    counters={label:collections.Counter(hashes[combined.snapshot.eq(label)]) for label in frames}
    result={'normalization':'Parsed CSV values with common column dtypes; all25fields. Exact-row differences can reflect ancillary metadata or tiny float serialization, not distinct measurements.','normalized_exact_multiset_unchanged':sum((counters['previous']&counters['current']).values())}
    for label,path in [('previous',args.previous),('current',args.current)]:
        frame=frames[label];delta=counters[label]-counters['current' if label=='previous' else 'previous']
        result[label]={'rows':len(frame),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'numeric_ALT_rows':int((frame.ALT.notna()&frame.ALT.ne(-9999)).sum()),'unmatched_full_rows':sum(delta.values())}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
