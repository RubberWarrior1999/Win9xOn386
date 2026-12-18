"""RAM-only positive and adversarial controls; no emulator or saved RAM image."""
from pathlib import Path
import sys,json,struct,datetime,hashlib
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from system_profile_runtime import LinearReader
from live_nmi_snapshot import capture
c=json.loads((N/'Me11-live-NMI-byte-contract.json').read_text())
class Fixture:
 def __init__(self,cross=False):
  self.ram=bytearray(32*1024*1024);self.cr3=0x1000;self.pt={};self.next_pt=0x2000
  self.bases={1:0xc0100000,6:0xc0200000};self.parity_base=0xc0300000
  self.pa1=0x17c000 if cross else 0x200000
  self.map(self.bases[1],self.pa1,0x16000);self.map(self.bases[6],0x300000,0x5000);self.map(self.parity_base,0x400000,0x1000)
  self.install('VMM',self.bases);self.install('PARITY',{1:self.parity_base})
  b=self.bases[1];self.put(b+0x52dc,struct.pack('<I',self.parity_base+0x63))
  self.put(self.parity_base+0x50,struct.pack('<I',self.bases[6]+0x19a7))
  # A stale physical copy is deliberately present but has no matching linear alias.
  ddb=self.get(b+c['VMM']['DDB']['offset'],60);self.ram[0x600000:0x60003c]=ddb
 def read_phys(self,a,n):return bytes(self.ram[a:a+n])
 def map(self,va,pa,n):
  for j in range(0,n,4096):
   x=va+j;index=x>>22
   if index not in self.pt:
    self.pt[index]=self.next_pt;self.next_pt+=4096;struct.pack_into('<I',self.ram,self.cr3+index*4,self.pt[index]|3)
   struct.pack_into('<I',self.ram,self.pt[index]+4*((x>>12)&1023),(pa+j)|3)
 def translate(self,va):return LinearReader(self).translate(self.cr3,va)[0]
 def put(self,va,data):
  while data:
   pa=self.translate(va);n=min(len(data),4096-(va&4095));self.ram[pa:pa+n]=data[:n];va+=n;data=data[n:]
 def get(self,va,n):return LinearReader(self).read(self.cr3,va,n)[0]
 def install(self,name,bases):
  m=c[name];d=m['DDB'];b=bytearray(60)
  struct.pack_into('<HH',b,4,int(d['SDK'],16),int(d['device_ID'],16));b[12:20]=name.encode().ljust(8,b' ')
  struct.pack_into('<I',b,0x18,bases[d['control'][0]]+d['control'][1]);struct.pack_into('<I',b,0x34,d['service_count'])
  if d['service_table']:struct.pack_into('<I',b,0x30,bases[d['service_table'][0]]+d['service_table'][1])
  self.put(bases[1]+d['offset'],b)
  for w in m['windows']:
   raw=bytearray.fromhex(w['bytes'])
   for f in w['HIGHLOW_internal_fields']:
    o,a=f['target'];struct.pack_into('<I',raw,f['offset'],bases[o]+a)
   self.put(bases[w['object']]+w['offset'],raw)
  if name=='VMM':self.put(bases[1]+d['service_table'][1]+0x16*4,struct.pack('<2I',bases[6]+0x199a,bases[6]+0x19a1))
tests=[]
def test(name,change=None,fail=False,expect=None,cross=False):
 f=Fixture(cross);reader=LinearReader(f)
 if change:change(f)
 before=hashlib.sha256(f.ram).hexdigest();error=None;result=None
 try:result=capture(reader,f.cr3)
 except (AssertionError,ValueError) as ex:error=str(ex)
 assert (error is not None)==fail,(name,error)
 assert hashlib.sha256(f.ram).hexdigest()==before,'read-only auditor modified RAM'
 if expect:expect(result)
 tests.append({'test':name,'expected_rejection':fail,'passed':True,'error':error,
  'chain_terminated':result['chain_reached_known_default_at_snapshot'] if result else None})
test('PARITY_to_native_default_stale_copy_rejected',expect=lambda r:(_ for _ in ()).throw(AssertionError()) if not(r['chain_reached_known_default_at_snapshot'] and len(r['immediate_chain'])==2 and len(r['rejected'])>=1) else None)
test('VMM_signature_crosses_physical_scan_chunk',cross=True,expect=lambda r:(_ for _ in ()).throw(AssertionError()) if not r['chain_reached_known_default_at_snapshot'] else None)
test('default_without_PARITY_head',lambda f:f.put(f.bases[1]+0x52dc,struct.pack('<I',f.bases[6]+0x19a7)))
test('unknown_head_not_invented_as_chain',lambda f:f.put(f.bases[1]+0x52dc,struct.pack('<I',0xc0400000)),expect=lambda r:(_ for _ in ()).throw(AssertionError()) if r['chain_reached_known_default_at_snapshot'] else None)
test('cyclic_PARITY_predecessor_rejected',lambda f:f.put(f.parity_base+0x50,struct.pack('<I',f.parity_base+0x63)),fail=True)
test('changed_native_getter_rejected',lambda f:f.put(f.bases[6]+0x199a,b'\x90'),fail=True)
test('changed_native_helper_rejected',lambda f:f.put(f.bases[1]+0xb89c,b'\x90'),fail=True)
test('wrong_getter_relocation_rejected',lambda f:f.put(f.bases[6]+0x199c,struct.pack('<I',f.bases[1]+0x52e0)),fail=True)
test('wrong_service_count_rejected',lambda f:f.put(f.bases[1]+c['VMM']['DDB']['offset']+0x34,struct.pack('<I',449)),fail=True)
test('wrong_service_table_alias_rejected',lambda f:f.put(f.bases[1]+c['VMM']['DDB']['offset']+0x30,struct.pack('<I',f.bases[1]+14412)),fail=True)
def wrong_cr3(f):f.cr3=0x1f000
test('wrong_CR3_rejected',wrong_cr3,fail=True)
def corrupt_parity(f):f.put(f.parity_base+0x63,b'\x90')
test('changed_PARITY_not_identified',corrupt_parity,expect=lambda r:(_ for _ in ()).throw(AssertionError()) if r['chain_reached_known_default_at_snapshot'] else None)
def duplicate(f):
 bases={1:0xc0500000,6:0xc0600000};f.map(bases[1],0x700000,0x16000);f.map(bases[6],0x800000,0x5000);f.install('VMM',bases)
test('two_distinct_valid_VMM_bindings_rejected',duplicate,fail=True)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'controls':tests,'passed':len(tests),
 'RAM_fixtures_saved':False,'VM_started':False,'NMI_injected':False,'native_Windows_result':False}
(N/'live-NMI-snapshot-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'passed':len(tests),'RAM_saved':False,'VM_started':False}))
