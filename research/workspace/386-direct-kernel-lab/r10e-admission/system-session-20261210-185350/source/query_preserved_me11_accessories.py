"""Query immutable base+delta through bounded block reads, without a RAW image."""
from pathlib import Path
import json,struct,zlib,hashlib,collections,datetime
S=Path(__file__).resolve().parents[1];E=S.parent;P=E.parent;parent=E/'windows/me-apps-11'
c=json.loads((parent/'disk-checkpoint-closed.json').read_text());rows={r['image_offset']:r for r in c['rows']}
class DeltaView:
 def __init__(self):
  self.base=Path(c['base_path']).open('rb');self.pack=(parent/'disk-checkpoint.zlibdelta').open('rb');self.pos=0;self.cache=collections.OrderedDict();self.blocks_read=0
 def seek(self,at,whence=0):
  self.pos=at if whence==0 else self.pos+at if whence==1 else c['logical_bytes']+at;return self.pos
 def read(self,n):
  n=min(n,c['logical_bytes']-self.pos);out=bytearray()
  while n>0:
   at=(self.pos//c['block_bytes'])*c['block_bytes'];off=self.pos-at
   if at not in self.cache:
    if at in rows:
     r=rows[at];self.pack.seek(r['pack_offset']);b=zlib.decompress(self.pack.read(r['compressed_bytes']));assert hashlib.sha256(b).hexdigest()==r['sha256']
    else:self.base.seek(at);b=self.base.read(c['block_bytes'])
    self.cache[at]=b;self.blocks_read+=1
    if len(self.cache)>8:self.cache.popitem(last=False)
   b=self.cache[at];take=min(n,len(b)-off);assert take>0
   out.extend(b[off:off+take]);self.pos+=take;n-=take
  return bytes(out)
 def close(self):self.base.close();self.pack.close()
view=DeltaView();source=(P/'r6/source/win9x-r6-fat.py').read_text()
a="self.path=Path(path);self.f=self.path.open('r+b'if writable else'rb');self.writable=writable"
b="assert not writable;self.path=Path('immutable-Me11-base-plus-delta');self.f=path;self.writable=False"
assert source.count(a)==1;source=source.replace(a,b);ns={'__name__':'readonly_FAT_delta_view'};exec(compile(source,'preserved-FAT-helper-readonly-stream-adapter','exec'),ns)
f=ns['Fat16'](view);found=[];visited=set();todo=[('',0)];directories=0
try:
 while todo:
  prefix,cluster=todo.pop()
  if cluster in visited:continue
  visited.add(cluster);directories+=1;assert directories<10000
  for e in f.directory(cluster):
   if e['name'] in ['.','..']:continue
   path=(prefix+'/'+e['name']).strip('/')
   if e['attr']&16:todo.append((path,e['cluster']))
   elif e['name'].upper() in ['CALC.EXE','MSPAINT.EXE','NOTEPAD.EXE']:
    data=f.read(path);found.append(dict(path=path,bytes=len(data),SHA256=hashlib.sha256(data).hexdigest()))
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),snapshot_target_SHA256=c['target_sha256'],found=found,directories_scanned=directories,
          blocks_read=view.blocks_read,max_cached_bytes=8*c['block_bytes'],no_RAW_materialized=True,no_mutable_live_disk_read=True,no_VM_or_guest_writes=True)
 p=S/'Me11-accessory-path-query.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps(out))
finally:f.close()
