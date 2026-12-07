"""Recover pinned public originals from input_manifest.json without overwriting source bytes.
Run from the repository environment. A changed upstream file fails its pinned checksum.
Derived guide text is preserved locally; recover it from the corresponding provider PDF.
"""
from pathlib import Path
import hashlib,json
import requests
HERE=Path(__file__).resolve().parent

def main():
    for row in json.loads((HERE/'input_manifest.json').read_text(encoding='utf8')):
        path=HERE/row['file']
        if path.exists():
            assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'],str(path)
            continue
        if not row['url'].startswith(('http://','https://')):
            raise RuntimeError('Derived guide text missing: recover from the corresponding original PDF: '+str(path))
        response=requests.get(row['url'],timeout=90);response.raise_for_status()
        digest=hashlib.sha256(response.content).hexdigest()
        if digest!=row['sha256']:raise ValueError('Provider content changed; preserve and review before repinning: '+row['url'])
        path.write_bytes(response.content)
        print('Recovered',row['file'])
if __name__=='__main__':main()
