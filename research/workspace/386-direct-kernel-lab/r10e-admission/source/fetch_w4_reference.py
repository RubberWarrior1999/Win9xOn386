"""Fetch only bounded primary-source format/decompressor references, never OS media."""
from common import *
from resources import require,sample
import urllib.request
require('small-W4-primary-source-reference',1_000_000)
root=O/'references/patcher9x';root.mkdir(parents=True,exist_ok=True)
headers={'User-Agent':'Windows9x-R10e-format-audit'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=20) as r:
  b=r.read(300001);assert len(b)<=300000;return b
commit=json.loads(get('https://api.github.com/repos/JHRobotics/patcher9x/commits/main'))['sha'];rows=[]
for name in ['LICENSE','pe/pew.c','pe/pew.h','pe/ds_decompress.c','pe/doublespace.h']:
 url=f'https://raw.githubusercontent.com/JHRobotics/patcher9x/{commit}/{name}';b=get(url);p=root/name;p.parent.mkdir(exist_ok=True);assert not p.exists();p.write_bytes(b);rows.append({'url':url,'local':str(p),'sha256':sha(p),'bytes':len(b)})
write('references/patcher9x/source-manifest.json',{'commit':commit,'files':rows,'purpose':'Read-only W4/W3 format/decompression audit; no upstream patcher executed and no Windows installation media downloaded.'});sample('bounded-primary-W4-reference-fetched',True);print('Fetched5bounded source/license files at',commit,flush=True)
