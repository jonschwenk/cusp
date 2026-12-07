"""Protect v1.4 history and permit only explicitly documented working withdrawals."""
import csv
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
# Maintainer-directed individual-location audit, 2026-12-05. These are working
# build exclusions, never permission to rewrite the immutable published files.
COORDINATE_WITHDRAWALS={'MyThaw_2026':4399,'Errington_2024':157}
# Issue94 update: five identified historical survey-line means fail the same
# individual-location rule. Never authorize withdrawal of the whole Moore source.
# Maintainer confirmed holding these five back on2026-12-07:
# https://github.com/jonschwenk/cusp/issues/94#issuecomment-7487418016
EVENT_COORDINATE_WITHDRAWALS={
    ('Moore_et_al_2025',site,'2013-08-11')
    for site in ['Mod_Rocha','Sev 1_Rocha','Sev N_Rocha','Unb_Rocha','Unb N_Rocha']
}


def main():
    def load(p):
        with p.open(encoding='utf-8-sig',newline='') as f:
            return {r['cusp_obs_id']:r for r in csv.DictReader(f)}
    old=load(ROOT/'exports/archived/v1.4/cusp_v1.4.csv');new=load(ROOT/'data/cusp_observations.csv')
    withdrawn={k for k,r in old.items() if r['source'] in COORDINATE_WITHDRAWALS}
    event_withdrawn={k for k,r in old.items() if (r['source'],r['site_id'],r['date']) in EVENT_COORDINATE_WITHDRAWALS}
    assert len(event_withdrawn)==5,'Unexpected Moore coordinate-withdrawal identity'
    withdrawn.update(event_withdrawn)
    for source,expected in COORDINATE_WITHDRAWALS.items():
        assert sum(r['source']==source for r in old.values())==expected,source
    missing=old.keys()-new.keys()
    assert missing==withdrawn, f'Unexpected published withdrawals/restorations: {len(missing^withdrawn)}'
    assert not any(r['source'] in COORDINATE_WITHDRAWALS for r in new.values())
    subprocess.run(['git','diff','--exit-code','v1.4','--','exports'],cwd=ROOT,check=True,capture_output=True)
    numeric={'lat','lon','thaw_depth','pf_depth','obs_limit'}
    changes=[];roundoff=[]
    for key,r in old.items():
        if key in withdrawn:continue
        for field,value in r.items():
            current=new[key][field]
            if current==value:continue
            if field in numeric and value and current and abs(float(value)-float(current))<=1e-12:
                roundoff.append((key,field))
            else:changes.append((key,field,value,current))
    assert not changes, changes[:5]
    result=dict(baseline_rows=len(old),proposed_rows=len(new),new_observation_ids=len(new.keys()-old.keys()),missing_published_ids=len(missing),authorized_working_withdrawals=COORDINATE_WITHDRAWALS,rule_based_event_coordinate_withdrawals=[dict(source=s,site_id=i,date=d) for s,i,d in sorted(EVENT_COORDINATE_WITHDRAWALS)],unexpected_missing_published_ids=0,preserved_published_rows=len(old)-len(withdrawn),substantive_changed_cells=len(changes),serialization_roundoff_cells=len(roundoff),roundoff_absolute_tolerance=1e-12,published_exports_unchanged=True)
    out=ROOT/'docs/research/2026-12-02-ingestion-review/baseline_validation.json'
    out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
