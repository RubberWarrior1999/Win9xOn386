"""Extend the immutable VMM observer with bounded live DDB/service provenance."""
from pathlib import Path
import sys,json,struct,hashlib
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
import live_memory_observer as V
from vcache_composition_fixture import le as CACHE,meta as CACHE_META
u32=lambda b:struct.unpack_from('<I',b)[0]
def cache_expected(off,length,base):
 b=bytearray(CACHE.at(1,off,length));fields=[]
 for f in CACHE.records:
  if f['source'][0]!=1 or not(off<=f['source'][1]<off+length):continue
  assert f['source'][1]+f['width']<=off+length and f['source_type'] in [7,8] and f['target'][0]==1 and f['additive'] is None
  value=base+f['target'][1]
  if f['source_type']==8:value-=base+f['source'][1]+4
  struct.pack_into('<I',b,f['source'][1]-off,value&0xffffffff);fields.append(f)
 return bytes(b),fields
def capture(reader,cr3,nmi):
 result=V.capture(reader,cr3,nmi);result['extended_observer_SHA256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 root=nmi['VMM']['DDB_linear'];chain=[];seen=set();candidates=[];ddb=CACHE_META['DDB'];terminated=False
 try:
  for _ in range(256):
   if root==0:terminated=True;break
   assert root>=0x80000000 and root not in seen,'DDB pointer invalid/cyclic'
   seen.add(root);b,w=reader.read(cr3,root,60)
   chain.append(dict(linear=root,name=b[12:20].decode('ascii',errors='replace'),device=int.from_bytes(b[6:8],'little'),walk=w))
   if b[12:20]==b'VCACHE  ':
    assert int.from_bytes(b[4:6],'little')==int(ddb['SDK'],16) and int.from_bytes(b[6:8],'little')==0x48b
    assert u32(b[0x34:])==31
    base=u32(b[0x18:])-ddb['control'][1]
    assert base>=0x80000000 and root==base+ddb['offset'] and u32(b[0x30:])==base+ddb['service_table'][1]
    slot,wslot=reader.read(cr3,u32(b[0x30:])+0x12*4,4);assert u32(slot)==base+0x1267
    whole,wcode=reader.read(cr3,base+0x1267,0x43);expected,fixups=cache_expected(0x1267,0x43,base)
    assert whole==expected,'Actual VCache provider bytes/fixups differ'
    candidates.append(dict(base=base,DDB_linear=root,DDB_bytes=b.hex(),service_slot_walk=wslot,
      provider_bytes=whole.hex(),provider_walk=wcode,provider_fixups=fixups))
   root=u32(b)
  assert terminated and len(candidates)==1,('DDB chain not fully unique/terminated',terminated,len(candidates))
  cache=candidates[0];base=cache['base'];new=[];neg=[]
  for label,off,length in [('VCACHE_provider',0x1267,0x43),('VCACHE_selection_wrapper',0x15bb,0x23),
     ('VCACHE_fallback_callback',0x12d4,4),('VCACHE_accounting',0x14a8,13),('VCACHE_STI',0x15c4,4)]:
   try:
    expected,fields=cache_expected(off,length,base);b,w=reader.read(cr3,base+off,length);assert b==expected
    new.append(dict(label=label,object='VCACHE1',offset=off,linear=base+off,bytes=b.hex(),walk=w,semantic_fixups=fields))
   except (AssertionError,ValueError) as ex:neg.append(dict(label=label,reason=str(ex),no_execution_or_absence_inferred=True))
  globals=[]
  for label,off in [('cache_total',0xc8c),('cache_reserved',0xc28),('busy_word',0xc30),('threshold',0xc90)]:
   b,w=reader.read(cr3,base+off,4);globals.append(dict(label=label,linear=base+off,value=u32(b),walk=w))
  result['VCACHE']=dict(binding=cache,accepted_sites=new,negative_sites=neg,globals=globals,source_SHA256=CACHE_META['source_sha256'])
  result['accepted_sites']+=new;result['negative_sites']+=neg
 except (AssertionError,ValueError) as ex:result['VCACHE_negative']=dict(reason=str(ex),no_forced_page_in_or_patch=True)
 result['DDB_chain']=chain;result['DDB_chain_terminated']=terminated
 # A free-service count complements allocation/locking, within the16 slots.
 try:
  slot,w=reader.read(cr3,nmi['VMM']['service_table']+0x54*4,4);assert u32(slot)==result['object_bases'][7]+0x1994
  expected,fields=V.expected_window(7,0x1994,4,result['object_bases']);b,w=reader.read(cr3,u32(slot),4);assert b==expected
  result['accepted_sites'].append(dict(label='PageFree_service',object=7,offset=0x1994,linear=u32(slot),bytes=b.hex(),walk=w,semantic_fixups=fields))
 except (AssertionError,ValueError) as ex:result['negative_sites'].append(dict(label='PageFree_service',reason=str(ex),no_execution_or_absence_inferred=True))
 assert len(result['accepted_sites'])<=16
 result['not_actual_Windows_frequency_until_armed_and_retired']=True
 return result
