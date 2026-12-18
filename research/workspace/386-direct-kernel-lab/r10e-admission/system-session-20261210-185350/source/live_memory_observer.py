"""Prepared read-only VMM observer. Never pages in, patches, or changes PTEs."""
from pathlib import Path
import json,hashlib,struct,sys
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210'
sys.path.insert(0,str(N/'source'));from le_readonly_v3 import LE,modules
meta=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(meta['source']).read_bytes()
assert hashlib.sha256(raw).hexdigest()==meta['source_sha256'];LE_STOCK=LE(raw,dict(modules(raw))['VMM'])
SITES=[('PageAllocate_service',11,0xb2f),('PageCommit_service',7,0x1411),('PageCommit_post_frame_in',7,0x15c2),
 ('PageLock_internal',1,0xd288),('pressure_worker',1,0xe35b),('pressure_loop',1,0xe363),('cache_reclaim_worker',1,0x10228),
 ('PTE_worker',1,0xc22d),('HeapAllocate_service',1,0x11326),('PageLock_service',12,0x14f)]
SERVICES={0x53:(11,0xb2f),0x11e:(7,0x1411),0x55:(12,0x14f),0x1a7:(1,0x11326)}
GLOBALS=[('physical_frame_metadata_base',0),('lock_mask',0x62d0),('other_mask',0x62d4),('locked_page_count',0x6608),
 ('lock_limit',0x6610),('counter_6684',0x6684),('counter_6688',0x6688),('counter_6690',0x6690),
 ('range_6694',0x6694),('available_6698',0x6698),('replacement_PTE_66A0',0x66a0),('reserved_6B2C',0x6b2c)]
def expected_window(obj,off,length,bases):
 expected=bytearray(LE_STOCK.at(obj,off,length));fixups=[]
 for f in LE_STOCK.records:
  if f['source'][0]!=obj or not(off<=f['source'][1]<off+length):continue
  assert f['source'][1]+f['width']<=off+length,'Fingerprint ends inside relocation'
  assert f['source_type'] in [7,8] and f['target'] and f['additive'] is None
  target_obj,target_off=f['target'];assert target_obj in bases,'Need independently bound object for relocation'
  value=bases[target_obj]+target_off
  if f['source_type']==8:value-=bases[obj]+f['source'][1]+4
  struct.pack_into('<I',expected,f['source'][1]-off,value&0xffffffff);fixups.append(f)
 return bytes(expected),fixups
def capture(reader,cr3,nmi_snapshot):
 assert nmi_snapshot['explicit_CR3']==cr3
 assert nmi_snapshot['contract_SHA256']==hashlib.sha256((N/'Me11-live-NMI-byte-contract.json').read_bytes()).hexdigest()
 v=nmi_snapshot['VMM'];base=v['object1_base'];assert base>=0x80000000 and base&4095==0
 ddb=meta['DDB'];assert v['service_table']==base+ddb['service_table'][1]
 # Repeat the DDB anchor from the independently qualified live NMI observer.
 d,walk=reader.read(cr3,v['DDB_linear'],60);assert d.hex()==v['DDB_bytes']
 assert d[12:20]==b'VMM     ' and struct.unpack_from('<I',d,0x34)[0]==448
 bases={1:base,6:v['object6_base']};services=[]
 for ordinal,target in SERVICES.items():
  assert LE_STOCK.target(*[ddb['service_table'][0],ddb['service_table'][1]+ordinal*4])==target
  b,w=reader.read(cr3,v['service_table']+ordinal*4,4);pointer=struct.unpack('<I',b)[0];candidate=pointer-target[1]
  assert candidate>=0x80000000
  if target[0] in bases:assert bases[target[0]]==candidate,'Service object-base disagreement'
  else:bases[target[0]]=candidate
  services.append(dict(ordinal=ordinal,target=target,pointer=pointer,walk=w))
 accepted=[];negative=[]
 for label,obj,off in SITES:
  # Five bytes cover the complete absolute-load fixup at10228. Larger
  # windows are optional: no guessed base or forced page-in is permitted.
  length=5 if label=='cache_reclaim_worker' else 4
  try:
   expected,fixups=expected_window(obj,off,length,bases);b,w=reader.read(cr3,bases[obj]+off,length)
   assert b==expected,'Live byte mismatch'
   accepted.append(dict(label=label,object=obj,offset=off,linear=bases[obj]+off,bytes=b.hex(),walk=w,semantic_fixups=fixups,
    note='Fingerprint for an instruction-entry counter, not complete function semantics or residency lifetime'))
  except (AssertionError,ValueError,KeyError) as ex:negative.append(dict(label=label,reason=str(ex),no_execution_or_absence_inferred=True))
 globals=[]
 for label,off in GLOBALS:
  try:b,w=reader.read(cr3,base+off,4);globals.append(dict(label=label,offset=off,linear=base+off,value=struct.unpack('<I',b)[0],walk=w))
  except (AssertionError,ValueError) as ex:globals.append(dict(label=label,offset=off,unavailable=str(ex)))
 return dict(stock_source_SHA256=meta['source_sha256'],object_bases=bases,DDB_rechecked=True,services=services,
  accepted_sites=accepted,negative_sites=negative,global_snapshots=globals,
  code_or_globals_written=False,force_page_in=False,not_residency_or_lifetime_or_entry_closure=True)
def arm_counts(binding,rpc):
 # A later dedicated cohort may call this only after preserving and closing
 # all earlier intervals; never repurpose a running Me12 counter bank.
 assert len(binding['accepted_sites'])<=16
 rpc('w9p off');rpc('w9p reset')
 rows=[]
 for i,r in enumerate(binding['accepted_sites']):
  value=int.from_bytes(bytes.fromhex(r['bytes'])[:4],'little');rpc(f"w9p watch {i} {r['linear']} {value} 4294967295");rows.append(dict(id=i,**r))
 rpc('w9p on');return rows
