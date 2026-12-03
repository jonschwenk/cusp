"""Retrieve review imagery and render original map/controls without redistributing it.

Usage: python reproduce_coordinate_controls.py /path/original.pdf /temporary/output
Requires Poppler pdftoppm on PATH (or --pdftoppm /path/to/executable), Pillow,
numpy, pyproj; original PDF is verified before rendering.
"""
import argparse,hashlib,json,subprocess,urllib.request
from pathlib import Path
from PIL import Image,ImageDraw
import csv
HERE=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pdf',type=Path);p.add_argument('output',type=Path);p.add_argument('--pdftoppm',default='pdftoppm');a=p.parse_args()
    m=json.loads((HERE/'source_provenance.json').read_text());assert hashlib.sha256(a.pdf.read_bytes()).hexdigest()==m['original_sha256']
    a.output.mkdir(parents=True,exist_ok=True)
    subprocess.run([a.pdftoppm,'-f','22','-l','22','-r','130','-png','-singlefile',str(a.pdf),str(a.output/'original-plan')],check=True)
    g=json.loads((HERE/'imagery_georeference.json').read_text()); mosaic=Image.new('RGB',(768,768));manifest=[]
    pinned={r['url']:r['sha256'] for r in json.loads((HERE/'imagery_tile_sha256.json').read_text())}
    for t in g['tiles']:
        name=f"tile-{t['z']}-{t['y']}-{t['x']}.jpg";path=a.output/name;urllib.request.urlretrieve(t['url'],path)
        mosaic.paste(Image.open(path),((t['x']-g['tile_min_x'])*256,(t['y']-g['tile_min_y'])*256))
        manifest.append(dict(t,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        assert manifest[-1]['sha256']==pinned[t['url']],'Provider tile bytes changed; review the original feature match before updating controls.'
    mosaic.save(a.output/'reference-mosaic.png');(a.output/'retrieved-tile-digests.json').write_text(json.dumps(manifest,indent=2))
    plan=Image.open(a.output/'original-plan.png');assert plan.size==(2210,1430)
    controls=list(csv.DictReader((HERE/'coordinate_controls.csv').open()))
    for im,fx,fy in [(plan,'source_x_px','source_y_px'),(mosaic,'reference_x_px','reference_y_px')]:
        draw=ImageDraw.Draw(im)
        for c in controls:
            x,y=float(c[fx]),float(c[fy]);draw.ellipse((x-5,y-5,x+5,y+5),outline='magenta',width=2);draw.text((x+6,y),c['control_id'],fill='magenta')
    plan.save(a.output/'plan-controls.png');mosaic.save(a.output/'reference-controls.png')
    print('Review controls reconstructed in',a.output,'; do not commit copyrighted base imagery.')
if __name__=='__main__':main()
