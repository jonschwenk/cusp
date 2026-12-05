"""
metadata_schema_version = 1
source_key = "Voigt_2023"
release_clearance = "approved"
permission_basis = "public_repository_terms"
original_author = "Codex"
last_substantive_update = "2026-12-05"
source_dataset = "Voigt, Carolina; Sonnentag, Oliver; Virkkala, Anna-Maria; Bennett, Kathryn A; Marushchak, Maija E; Saarela, Taija; Wilcox, Evan James; Chevrier-Dion, Charles; Marquis, Charlotte (2023). Atmospheric methane consumption by upland soils - dataset 2: campaign-based manual chamber measurements. PANGAEA. https://doi.org/10.1594/PANGAEA.953119"
processing_assumptions = ["Use numeric manual-campaign thaw depths only; blank depths are unknown. Preserve collar and landcover identifiers. Supplementary methods describe concurrent manual-campaign measurements but do not specify the thaw instrument: method unknown with MU. PA identifies permafrost state inferred from field thaw depth and site context.", "Do not import automatic flux timestamps or summarize away repeat manual visits. No generic 100/120-cm cap threshold is imposed."]
temporal_handling = ["Retain 96 rows with identical flux/gas dates and 56 with only flux date. For 21 soil-gas-only rows use the sole supplied local field date, retain its association and flag DA/DS because the archive does not separately date the thaw probe.", "Retain the five Scotty Creek rows with discordant adjacent-day dates using the earlier supplied date as a representative index, DA/DS, and preserve both endpoints. This does not claim the thaw probe was measured on that particular day."]
spatial_handling = ["Preserve reported collar-level geographic coordinates; CS marks adjacent thaw measurements supported by collar coordinates. Repeated visits remain separate. Five distinct Havikpak lichen positions share native collar ID HPC_L1; preserve their distinct coordinates and replicate fields without collapsing them or guessing corrected collar IDs."]
manual_steps = []
known_limitations = ["These are seasonal campaign observations, not annual maxima; depth to frozen layer does not independently establish two-year thermal persistence.", "Overlap compared with Wilcox, Errington, CALM/myThaw and all processed baseline sources by dated coordinate/value and native campaign identifiers. No proven copies removed; shared sites do not establish duplication. See overlap_review.csv."]
external_dependencies = ["Python standard library and pinned original PANGAEA text export; original supplementary methods retained for traceability."]
notes = "Issue #68. CC BY 4.0 explicitly stated in original export. Attribution is to the dataset creators, not just the paper author list.  Maintainer approved the staged subset and documented assumptions on 2026-12-05: https://github.com/jonschwenk/cusp/issues/68#issuecomment-7443011856. No new release was authorized or created."
"""
import csv
import io
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def write(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n');w.writeheader();w.writerows(rows)


def main():
    for n,digest in json.loads((HERE/'input_sha256.json').read_text()).items():
        assert hashlib.sha256((HERE/n).read_bytes()).hexdigest()==digest,n
    text=(HERE/'PANGAEA.953119.tab').read_text(encoding='utf-8')
    header,*rows=list(csv.reader(io.StringIO(text.split('*/\n')[1]),delimiter='\t'))
    assert len(rows)==199 and header[45].startswith('Thaw depth') and 'Date_Flux' in header[5] and 'Date_SoilGas' in header[6]
    audit=[]; result=[];keys=set()
    for i,r in enumerate(rows,1):
        flux,gas,depth=r[5],r[6],r[45]
        discordant=bool(flux and gas and flux!=gas)
        if discordant:
            from datetime import date as calendar_date
            assert abs((calendar_date.fromisoformat(flux)-calendar_date.fromisoformat(gas)).days)==1
        decision='excluded_missing_depth' if not depth else 'retained_depth'
        a=dict(source_row=i,source_site=r[1],source_collar=r[11],flux_date=flux,soilgas_date=gas,source_depth_cm=depth,decision=decision)
        audit.append(a)
        if decision=='retained_depth':
            assert flux or gas
            date=min(flux,gas) if discordant else flux or gas; assert date.startswith(r[4]) and float(depth)>0
            site='_'.join([r[0],r[11] or r[10],r[7],r[9]])
            key=(site,date,r[2],r[3],depth);assert key not in keys;keys.add(key)
            result.append(dict(source='Voigt_2023',site_id=site,date=date,lat=r[2],lon=r[3],pf_observed=1,
                               thaw_depth=depth,pf_depth='',obs_limit='',method='unknown',quality_flag_method_approximate_or_unknown=True,
                               quality_flag_pf_state_assumed=True,quality_flag_coord_site_level=True,quality_flag_date_assigned=not flux or discordant,
                               quality_flag_date_source_approximate=not flux or discordant,source_row=i,source_flux_date=flux,source_soilgas_date=gas,
                               date_basis='earlier_of_two_adjacent_dates' if discordant else 'flux' if flux else 'sole_soilgas_event_date',source_date_earliest=min(d for d in [flux,gas] if d),source_date_latest=max(d for d in [flux,gas] if d),source_collar=r[11],source_replicate=r[10],source_site=r[1],source_landcover=r[7],source_microsite=r[8]))
    assert len(result)==178
    write('processed_voigt_2023.csv',result);write('processing_audit.csv',audit)
    print('Voigt_2023:178 retained, including 5 adjacent-day date indices;21 missing depths')


if __name__=='__main__':main()
