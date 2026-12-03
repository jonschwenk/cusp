"""Download pinned original for source checks; keep complete PDF outside Git."""
import argparse,hashlib,urllib.request
from pathlib import Path
URL='https://dot.alaska.gov/sereg/projects/haines_hwy/assets/GEOTECH_REPORT042114.pdf'
SHA256='d8d8fd5d5a77417569a3ba8d26fdd2313a0f9e295743671c4b763cbefb4d6d94'
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path);a=p.parse_args();urllib.request.urlretrieve(URL,a.output)
    assert hashlib.sha256(a.output.read_bytes()).hexdigest()==SHA256,'Provider changed report bytes; review before updating factual extraction.'
    print('Verified original report',a.output)
