"""Synthetic DDB chain/whole-provider regression; no VM or memory writes."""
from pathlib import Path
import sys,json,struct,copy,hashlib,datetime
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
import live_memory_and_vcache_observer as X
parent=S/'source/qualify_live_memory_observer.py';text=parent.read_text();prefix=text[:text.index('cases=[]')]
ns=dict(__file__=str(parent),__name__='reuse_synthetic_VMM_views');exec(compile(prefix,'same-qualified-fake-VMM-declarations','exec'),ns)
OldReader=ns['Reader'];snapshot=copy.deepcopy(ns['snapshot']);vmm_root=snapshot['VMM']['DDB_linear'];BASE=0xc1000000
def cache_code(base):
 bases={o['object']:base+(o['object']-1)*0x10000 for o in X.CACHE.objects};b=bytearray(X.CACHE.buffers[1])
 for f in X.CACHE.records:
  if f['source'][0]!=1 or f['source_type'] not in [7,8]:continue
  assert f['target'] and f['additive'] is None
  v=bases[f['target'][0]]+f['target'][1];a=f['source'][1]
  if f['source_type']==8:v-=base+a+4
  struct.pack_into('<I',b,a,v&0xffffffff)
 struct.pack_into('<I',b,X.CACHE_META['DDB']['offset'],0);return b
image=cache_code(BASE);off=X.CACHE_META['DDB']['offset'];cache_root=BASE+off
rootbytes=bytearray.fromhex(snapshot['VMM']['DDB_bytes']);struct.pack_into('<I',rootbytes,0,cache_root);snapshot['VMM']['DDB_bytes']=rootbytes.hex()
class Reader:
 def __init__(self,mode):self.mode=mode;self.old=OldReader('PageCommit_absent' if mode=='cold_PageCommit' else 'normal')
 def read(self,cr3,va,n):
  if va==vmm_root:
   b=bytes(rootbytes[:n])
   if self.mode=='no_cache_DDB':b=bytes(4)+b[4:]
   return b,[dict(synthetic=True,linear=va)]
  if BASE<=va<=BASE+len(image)-n:
   a=va-BASE;b=bytes(image[a:a+n])
   if self.mode=='bad_SDK' and a==off:b=b[:4]+bytes(2)+b[6:]
   if self.mode=='cycle' and a==off:b=struct.pack('<I',cache_root)+b[4:]
   if self.mode=='bad_provider' and a==0x1267:b=bytes([b[0]^1])+b[1:]
   if self.mode=='cold_provider' and a==0x1267:raise ValueError('Synthetic absent provider page')
   if self.mode=='bad_accounting_fixup' and a==0x14a8:b=b[:2]+bytes([b[2]^1])+b[3:]
   return b,[dict(synthetic=True,linear=va,bytes=n)]
  return self.old.read(cr3,va,n)
rows=[]
for mode in ['normal','no_cache_DDB','bad_SDK','cycle','bad_provider','cold_provider','bad_accounting_fixup','cold_PageCommit']:
 local=copy.deepcopy(snapshot)
 if mode=='no_cache_DDB':local['VMM']['DDB_bytes']=(bytes(4)+rootbytes[4:]).hex()
 r=X.capture(Reader(mode),0x1000,local)
 if mode in ['no_cache_DDB','bad_SDK','cycle','bad_provider','cold_provider']:
  assert 'VCACHE_negative' in r and len(r['accepted_sites'])==11,(mode,r)
 else:
  assert 'VCACHE' in r
  expected=16 if mode=='normal' else 15 if mode=='bad_accounting_fixup' else 13
  assert len(r['accepted_sites'])==expected,(mode,len(r['accepted_sites']))
 rows.append(dict(case=mode,accepted=len(r['accepted_sites']),negative_labels=[x['label'] for x in r['negative_sites']],
  VCACHE_bound='VCACHE' in r,VCACHE_negative=r.get('VCACHE_negative'),no_forced_page_in=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=len(rows),controls=rows,
 source_SHA256=hashlib.sha256((S/'source/live_memory_and_vcache_observer.py').read_bytes()).hexdigest(),
 actual_Windows_binding=False,VM_or_guest_write=False,original_VMM_observer_unchanged=True)
(S/'live-memory-VCACHE-observer-qualification.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),actual_Windows_pending=True)))
