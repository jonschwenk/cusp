"""Compare a supplied original Rocha monitoring table with the held transects.

python data/Moore_et_al_2025/audit_rocha_reference.py --reference PATH_TO_CSV
This diagnostic never alters processed observations or assigns field dates.
"""
from pathlib import Path
import argparse,collections,hashlib,json
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--output',type=Path,default=HERE/'rocha_reference_comparison.json')
    args=parser.parse_args();path=args.reference
    reference=pd.read_csv(path)
    reference['_date']=pd.to_datetime(reference.Date,format='%d-%b-%Y',errors='raise').dt.strftime('%Y-%m-%d')
    held=pd.read_csv(HERE/'deferred_rocha_date_conflicts.csv')
    mapping={'Mod_Rocha':'Thaw depth Moderate','Sev 1_Rocha':'Thaw depth Severe','Sev N_Rocha':'Thaw depth Severe','Unb_Rocha':'Thaw depth Unburned','Unb N_Rocha':'Thaw depth Unburned'}
    summary=dict(filename=path.name,local_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size,rows=len(reference),measurement_columns=list(reference.columns[:-1]),date_min=reference._date.min(),date_max=reference._date.max(),unique_dates=int(reference._date.nunique()),per_date_counts=reference.groupby('_date').size().to_dict(),comparisons=[])
    summary['scope']='Compare reported numerical depths within corresponding burn-severity columns. The reference has no point IDs or coordinates; burn class alone does not establish identical sites. Partial integer-depth overlap cannot establish an event date. No independent unit metadata is present in the supplied CSV.'
    for site,frame in held.groupby('site_id'):
        frame=frame.copy()
        frame['_point']=frame.native_plot_point_ids.map(lambda x:float(json.loads(x)[0][1]))
        wanted=frame.sort_values('_point').thaw_depth_cm.to_numpy()
        counter=collections.Counter(wanted);candidates=[]
        for date,group in reference.groupby('_date',sort=True):
            actual=pd.to_numeric(group[mapping[site]],errors='coerce').dropna().to_numpy()
            overlap=sum((counter&collections.Counter(actual)).values())
            starts=[i for i in range(max(0,len(actual)-len(wanted)+1)) if np.array_equal(actual[i:i+len(wanted)],wanted)]
            candidates.append(dict(date=date,original_n=len(actual),target_n=len(wanted),multiset_matches=overlap,all_target_values_present=overlap==len(wanted),contiguous_vector_starts=starts))
        candidates.sort(key=lambda x:(bool(x['contiguous_vector_starts']),x['multiset_matches']),reverse=True)
        summary['comparisons'].append(dict(site=site,reference_column=mapping[site],target_n=len(wanted),best_numerical_overlaps=candidates[:5],complete_value_matches=[x for x in candidates if x['all_target_values_present']],complete_vector_matches=[x for x in candidates if x['contiguous_vector_starts']]))
    summary['inference']='No date selected. Absence from this monitoring series does not exclude a separate transect survey on that date.'
    args.output.write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:summary[k] for k in ['filename','rows','date_min','date_max','unique_dates','inference']}))

if __name__=='__main__':main()
