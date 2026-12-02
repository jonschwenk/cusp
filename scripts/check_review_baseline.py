"""Verify the proposed ingestion preserves published v1.4 observation identities."""
import csv
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    def load(p):
        with p.open(encoding='utf-8-sig',newline='') as f:
            return {r['cusp_obs_id']:r for r in csv.DictReader(f)}
    old=load(ROOT/'exports/archived/v1.4/cusp_v1.4.csv');new=load(ROOT/'data/cusp_observations.csv')
    missing=old.keys()-new.keys(); assert not missing, f'{len(missing)} published identities missing'
    numeric={'lat','lon','thaw_depth','pf_depth','obs_limit'}
    changes=[];roundoff=[]
    for key,r in old.items():
        for field,value in r.items():
            current=new[key][field]
            if current==value:continue
            if field in numeric and value and current and abs(float(value)-float(current))<=1e-12:
                roundoff.append((key,field))
            else:changes.append((key,field,value,current))
    assert not changes, changes[:5]
    result=dict(baseline_rows=len(old),proposed_rows=len(new),new_observation_ids=len(new.keys()-old.keys()),missing_published_ids=len(missing),substantive_changed_cells=len(changes),serialization_roundoff_cells=len(roundoff),roundoff_absolute_tolerance=1e-12)
    out=ROOT/'docs/research/2026-12-02-ingestion-review/baseline_validation.json'
    out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
