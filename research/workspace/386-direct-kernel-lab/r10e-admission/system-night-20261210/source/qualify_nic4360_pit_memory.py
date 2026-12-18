"""New benchmark image qualification in RAM only, with explicit fake PIT.

Three guard-capability fixtures are not claims about physical CPUs or86Box.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from unicorn import *
from unicorn.x86_const import *
class Sink:
 def __init__(self):self.writes={}
 def __truediv__(self,x):return self
 def exists(self):return False
 def mkdir(self,**kw):pass
 def write_text(self,text,**kw):self.writes[len(self.writes)]=text
source=(N/'source/generated_nic4360_pit.py').read_text();end=source.index(" source=(P/'r6/source/win9x-r6-microbench.py')")
s=source[:end]+" return locals()\n";ns={'__file__':str(__file__),'__name__':'RAM_only_NIC_benchmark'}
exec(compile(s,'RAM-only-assembly-no-loader-or-VM','exec'),ns);ns['O']=Sink();ns['require']=lambda *a,**k:None
assembled=ns['run_common']('386');image=bytes(assembled['image']);slots=assembled['slots'];uid=assembled['uid']
assert len(slots)==96 and len(assembled['aux_image'])==55232
report=[]
for label,id_supported,ac_supported in [('386-capabilities',False,False),('486-no-CPUID-capabilities',False,True),('CPUID-capable',True,True)]:
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0,0x200000);u.mem_write(0x10000,image)
 seen=set();operations=0;halted=False;reads=0
 def code(uc,pc,size,user):
  global operations
  operations+=1
  if pc in [0x100000+53104,0x100000+53232,0x100000+53243]:seen.add(pc)
  if bytes(uc.mem_read(pc,1))==b'\x9d':
   sp=uc.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0]
   if not id_supported:v&=~0x200000
   if not ac_supported:v&=~0x40000
   uc.mem_write(sp,struct.pack('<I',v))
  if struct.unpack('<I',uc.mem_read(0x70008,4))[0]==1:uc.emu_stop()
 def invalidate(uc,kind,address,size,value,user):
  if address<0x11020 and address+size>0x11000:uc.ctl_remove_cache(0x11000,0x11020)
 def inp(uc,port,size,user):
  global reads
  if port==0x42:reads+=1;return 0xdc if reads&1 else 0xff
  return 0
 u.hook_add(UC_HOOK_CODE,code);u.hook_add(UC_HOOK_MEM_WRITE,invalidate)
 u.hook_add(UC_HOOK_INSN,inp,None,1,0,UC_X86_INS_IN);u.hook_add(UC_HOOK_INSN,lambda *a:None,None,1,0,UC_X86_INS_OUT)
 u.emu_start(0x50000,0,count=2_000_000)
 assert bytes(u.mem_read(0x70000,4))==b'CPT2' and bytes(u.mem_read(0x70010,16))==uid
 assert struct.unpack('<I',u.mem_read(0x70008,4))[0]==1,'first synthetic-I/O slot did not finish'
 controls=[]
 expected=(0x89abcdef,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x87654321,0x12345678,0x8000c,0x46)
 for k in range(4):
  actual=struct.unpack('<9I',u.mem_read(0x73000+k*64,36));assert actual==expected,(label,k,actual)
  controls.append({'snapshot':k,'all9DWORDs_equal_expected':True})
 assert bytes(u.mem_read(0x100000,len(assembled['aux_image'])))==assembled['aux_image']
 expected_route=0x100000+(53232 if ac_supported or id_supported else 53243)
 assert expected_route in seen,(label,seen)
 assert (0x100000+53243 in seen)==(not ac_supported and not id_supported)
 report.append({'fixture':label,'new_full_state_controls':controls,'R4_guard_route_addresses':[hex(x) for x in sorted(seen)],
  'expected_route_verified':True,'first_fake_IO_slot':1,'instruction_count_instrument_only':operations,
  'loaded_PE_bytes_and833_relocations_match':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_SHA256':hashlib.sha256((N/'source/generated_nic4360_pit.py').read_bytes()).hexdigest(),
 'fixtures':report,'new_full_state_controls':12,'first_fake_PIT_slots_completed':3,
 'CPU_capability_policy':'fixture masks unsupported ID/AC bits in emulated POPFD stack input; not native CPU selection evidence',
 'PIT_IO_is_synthetic_not_a_measurement':True,'RAM_or_disk_images_saved':False,'VM_started':False,
 'native_full_state_and_timing_campaign_still_required':True}
(N/'NIC4360-PIT-in-memory-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'fixtures':3,'full_state_controls':12,'fake_IO_slots':3,'images_saved':False,'measurements':False}))
