"""Download the original report for independent page checks; do not commit the PDF."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args()
m=json.loads((Path(__file__).parent/'source_provenance.json').read_text())
urllib.request.urlretrieve(m['original_url'],a.output)
assert hashlib.sha256(a.output.read_bytes()).hexdigest()==m['original_sha256'],'Provider bytes changed; review before replacing the pinned extraction.'
print('Verified original report:',a.output)
