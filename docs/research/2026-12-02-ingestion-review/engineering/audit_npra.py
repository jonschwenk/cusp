"""Extract only explicit permafrost descriptions for review, not ingestion.

Usage: python audit_npra.py ORIGINAL_ZIP [--output npra_explicit_permafrost.csv]
Requires pandas, pyogrio and pyproj. Original public URL is in README.md.
"""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import pyproj  # Initialize CRS support before importing the GDAL reader.
import pyogrio

def audit(path,output):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2be0baab4ed0bb48c5d2522ed1657b54fcf20d41255b562ae6b1cb8b3daffa34', 'Original archive changed'
    with TemporaryDirectory() as temp:
        with ZipFile(path) as archive:
            nested=archive.read('data/rdf2025_018_v2_shothole_sample_catalog.zip')
        with ZipFile(BytesIO(nested)) as geodatabase_archive:geodatabase_archive.extractall(temp)
        geodatabase=next(Path(temp).rglob('*.gdb'))
        holes=pyogrio.read_dataframe(geodatabase,layer='shotholes',read_geometry=False)
        notes=pyogrio.read_dataframe(geodatabase,layer='drill_card_notes',read_geometry=False)
        lines=pyogrio.read_dataframe(geodatabase,layer='shotlines',read_geometry=False)
        assert (len(holes),len(notes),len(lines))==(26124,31357,211)
        selected=notes[notes['description'].fillna('').str.contains('permafrost',case=False)]
        selected=selected.merge(holes,on='shothole_id',validate='many_to_one').sort_values('drill_card_notes_id')
        assert len(selected)==23 and selected['shothole_id'].nunique()==23
        assert (selected['top_depth_ft']==0).sum()==17
        fields=['drill_card_notes_id','shothole_id','line_number','shothole_number',
            'latitude_wgs_84_dd','longitude_wgs_84_dd','top_depth_ft','bottom_depth_ft',
            'description','description_remarks','interval_remarks','sample_photo_url']
        selected[fields].to_csv(output,index=False,lineterminator='\n')
        print('26,124 holes;31,357 intervals;23 explicit permafrost intervals/holes;17 top=0ft. No canonical rows generated.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zipfile',type=Path)
    parser.add_argument('--output',type=Path,default=Path('npra_explicit_permafrost.csv'))
    args=parser.parse_args();audit(args.zipfile,args.output)
