"""Reconstruct original plan/control checks from pinned report and public imagery.

Run: python reproduce_coordinate_controls.py original.pdf /temporary/review
Requires Poppler on PATH or --pdftoppm /path/to/pdftoppm; Pillow, pyproj, numpy,
matplotlib. Only the derived attributed control plot is saved into the package.
"""
import argparse,csv,hashlib,json,subprocess,urllib.request
from pathlib import Path
import matplotlib.pyplot as plt
from PIL import Image,ImageDraw
HERE=Path(__file__).resolve().parent
SHA256='d8d8fd5d5a77417569a3ba8d26fdd2313a0f9e295743671c4b763cbefb4d6d94'
URL='https://elevation.alaska.gov/arcgis/services/apps/elevation_app_prod/MapServer/WMSServer?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=554&STYLES=&SRS=EPSG:4326&BBOX=-135.948,59.385,-135.870,59.422&WIDTH=2400&HEIGHT=2200&FORMAT=image/png'
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pdf',type=Path);p.add_argument('output',type=Path);p.add_argument('--pdftoppm',default='pdftoppm');a=p.parse_args()
    assert hashlib.sha256(a.pdf.read_bytes()).hexdigest()==SHA256;a.output.mkdir(parents=True,exist_ok=True)
    c=json.loads((HERE/'plan_coordinate_controls.json').read_text())
    for sheet in [37,38,39,40,41,42]:
        page=sheet+66;subprocess.run([a.pdftoppm,'-f',str(page),'-l',str(page),'-r','100','-png','-singlefile',str(a.pdf),str(a.output/f'plan-{sheet}')],check=True)
    small=a.output/'reference-controls.png';urllib.request.urlretrieve(c['reference_imagery']['url'],small)
    assert hashlib.sha256(small.read_bytes()).hexdigest()==c['reference_imagery']['sha256'],'DGGS WMS response changed; independently review feature alignment before updating controls.'
    im=Image.open(small);draw=ImageDraw.Draw(im)
    for r in [c['anchor']]+c['independent_roof_checks']:
        x,y=r['reference_pixel'];draw.ellipse((x-6,y-6,x+6,y+6),outline='magenta',width=2);draw.text((x+7,y),r['feature'],fill='magenta')
    im.save(small)
    points=list(csv.DictReader((HERE/'digitized_boreholes.csv').open(encoding='utf-8')))
    for sheet in [37,38,39,40,41,42]:
        im=Image.open(a.output/f'plan-{sheet}.png');draw=ImageDraw.Draw(im);assert im.size==(1700,1100)
        for r in points:
            if int(r['plan_sheet'])!=sheet:continue
            x,y=float(r['map_x_px']),float(r['map_y_px']);draw.ellipse((x-7,y-7,x+7,y+7),outline='magenta',width=2);draw.text((x+8,y),r['site_id'],fill='magenta')
        im.save(a.output/f'plan-{sheet}-points.png')
    background=a.output/'historical-control-background.png';urllib.request.urlretrieve(URL,background)
    rows=[r for r in csv.DictReader((HERE/'processed_dowl_2009_haines.csv').open(encoding='utf-8')) if r['quality_flag_coord_site_level']=='False']
    fig,ax=plt.subplots(figsize=(10,9));ax.imshow(Image.open(background),extent=(-135.948,-135.870,59.385,59.422),aspect='auto')
    ax.scatter([float(r['lon']) for r in rows],[float(r['lat']) for r in rows],s=30,facecolors='none',edgecolors='#ff38ee',linewidth=1.4)
    for r in rows:ax.annotate(r['site_id'],(float(r['lon']),float(r['lat'])),xytext=(5,0),textcoords='offset points',color='#9e007d',fontsize=8,bbox=dict(facecolor='white',alpha=.7,edgecolor='none',pad=.5))
    ax.set_title('Eight original-map boring positions on 2014 road imagery\n75 m estimated location support; no surveyed-position claim')
    ax.set_xlabel('Longitude (WGS84)');ax.set_ylabel('Latitude (WGS84)');ax.ticklabel_format(useOffset=False,style='plain');ax.set_aspect(1/__import__('math').cos(__import__('math').radians(59.4)))
    fig.text(.03,.025,'Control imagery: Wolken et al. (2017), DGGS RDF2017-6, doi:10.14509/29736; acquired 26 May 2014.\nModification: overlaid recovered boring positions/labels; no State approval implied. Original plans: DOWL HKM (2009).',fontsize=8)
    fig.tight_layout(rect=(0,.075,1,.97));fig.savefig(HERE/'coordinate_control_map.png',dpi=160);plt.close(fig)
    print('Reconstructed review inputs:',a.output)
if __name__=='__main__':main()
