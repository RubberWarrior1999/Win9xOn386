"""Read-only caches limited to one immutable closed-capture analysis pass."""
from object_store import PACK,INDEX
from resources import P
import hashlib,json,zlib
def digest(b):return hashlib.sha256(b).hexdigest()
class ContentReader:
 def __init__(self,case):
  self.manifest=case/'objects-content.json';self.refs=json.loads(self.manifest.read_text());self.table=json.loads(INDEX.read_text());self.source=PACK.open('rb');self.index_hash=digest(INDEX.read_bytes());self.refs_hash=digest(self.manifest.read_bytes());self.cache={};self.hits=0
 def get(self,case,index,kind='object'):
  assert case/'objects-content.json'==self.manifest
  ref=self.refs[f'{kind}-{index:04}.bin'];h=ref['sha256']
  if h in self.cache:self.hits+=1;data=self.cache[h]
  else:
   row=self.table[h];self.source.seek(row['offset']);data=zlib.decompress(self.source.read(row['compressed_bytes']));self.cache[h]=data
  assert len(data)==ref['bytes'] and digest(data)==h
  return data
 def close(self):
  self.source.close();assert self.index_hash==digest(INDEX.read_bytes()) and self.refs_hash==digest(self.manifest.read_bytes())
class DecodeCache:
 def __init__(self,decoder,version):
  self.decoder=decoder;self.version=version;self.source_hash=digest((P/'r10b-sign-hybrid-audit/source/graphics_template_inventory.py').read_bytes());self.cache={};self.calls=0;self.hits=0
 def get(self,data,mode,base,roots,budget=300000):
  key=(digest(data),mode,base,tuple(roots),budget,self.version,self.source_hash)
  if key in self.cache:self.hits+=1;return self.cache[key]
  self.calls+=1;result=self.decoder(data,mode,base,roots,budget);self.cache[key]=result;return result
