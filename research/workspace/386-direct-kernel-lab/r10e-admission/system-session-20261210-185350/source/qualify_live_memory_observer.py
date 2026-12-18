"""No VM: prove observer fail-closed behavior against synthetic module views."""
from pathlib import Path
import sys,json,struct,hashlib,datetime,copy
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
import live_memory_observer as M
bases={o['object']:0xc0000000+o['object']*0x100000 for o in M.LE_STOCK.objects};images={}
for obj in [1,6,7,11,12]:
 data=bytearray(M.LE_STOCK.buffers[obj])
 for f in M.LE_STOCK.records:
  if f['source'][0]!=obj or f['source_type'] not in [7,8]:continue
  assert f['target'] and f['additive'] is None
  at=f['source'][1];value=bases[f['target'][0]]+f['target'][1]
  if f['source_type']==8:value-=bases[obj]+at+4
  struct.pack_into('<I',data,at,value&0xffffffff)
 images[obj]=data
ddb=M.meta['DDB'];address=bases[1]+ddb['offset'];ddbbytes=bytes(images[1][ddb['offset']:ddb['offset']+60])
snapshot=dict(explicit_CR3=0x1000,contract_SHA256=hashlib.sha256((M.N/'Me11-live-NMI-byte-contract.json').read_bytes()).hexdigest(),
 VMM=dict(object1_base=bases[1],object6_base=bases[6],service_table=bases[1]+ddb['service_table'][1],DDB_linear=address,DDB_bytes=ddbbytes.hex()))
class Reader:
 def __init__(self,mode):self.mode=mode
 def read(self,cr3,va,n):
  assert cr3==0x1000
  for obj,buf in images.items():
   off=va-bases[obj]
   if not 0<=off<=len(buf)-n:continue
   if self.mode=='pressure_absent' and obj==1 and off//4096==0xe000//4096:raise ValueError('Synthetic absent code page; no force-page-in')
   if self.mode=='PageCommit_absent' and obj==7:raise ValueError('Synthetic cold object7 absent')
   value=bytes(buf[off:off+n])
   if self.mode=='bad_DDB' and va==address:value=bytes([value[0]^1])+value[1:]
   if self.mode=='bad_Heap_slot' and va==bases[1]+ddb['service_table'][1]+0x1a7*4:value=(0xc0000004).to_bytes(4,'little')
   if self.mode=='NULL_service' and va==bases[1]+ddb['service_table'][1]+0x53*4:value=bytes(4)
   if self.mode=='bad_loop_prefix' and va==bases[1]+0xe363:value=b'\xcc'+value[1:]
   if self.mode=='bad_load_fixup' and va==bases[1]+0x10228:value=value[:1]+bytes([value[1]^4])+value[2:]
   return value,[dict(synthetic=True,linear=va,bytes=n)]
  raise ValueError('Synthetic unmapped address')
cases=[]
for mode in ['normal','pressure_absent','PageCommit_absent','bad_loop_prefix','bad_load_fixup','bad_DDB','bad_Heap_slot','NULL_service']:
 try:
  result=M.capture(Reader(mode),0x1000,snapshot)
  assert mode not in ['bad_DDB','bad_Heap_slot','NULL_service']
  expected=0 if mode=='normal' else 2 if mode in ['pressure_absent','PageCommit_absent'] else 1
  assert len(result['negative_sites'])==expected,(mode,result['negative_sites'])
  assert len(result['accepted_sites'])==10-expected
  cases.append(dict(case=mode,accepted=len(result['accepted_sites']),negatives=len(result['negative_sites']),no_page_in_or_write=True))
 except AssertionError as ex:
  assert mode in ['bad_DDB','bad_Heap_slot','NULL_service'],(mode,ex)
  cases.append(dict(case=mode,rejected_binding=True))
for field,value in [('explicit_CR3',0x2000),('contract_SHA256','00'*32)]:
 bad=dict(snapshot);bad[field]=value
 try:M.capture(Reader('normal'),0x1000,bad);raise RuntimeError('Bad provenance accepted')
 except AssertionError:cases.append(dict(case='reject_'+field,rejected_binding=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=len(cases),controls=cases,
 observer_SHA256=hashlib.sha256((S/'source/live_memory_observer.py').read_bytes()).hexdigest(),
 actual_Windows_observation=False,not_a_residency_or_lifetime_certificate=True,VM_or_ISO_or_guest_write=False)
(S/'live-memory-observer-qualification.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(cases),native_pending=True)))
