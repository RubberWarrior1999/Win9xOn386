"""Actual Me VMM heap0 construction and native PageAllocate flag provenance.
RAM fixtures only. No claim of live identity, allocation lifetime, or paging proof.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime,random
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
import capstone as C,z3 as Z
r=json.loads((N/'core-LE/me-VMM.json').read_text());source=Path(r['source']);raw=source.read_bytes();assert hashlib.sha256(raw).hexdigest()==r['source_sha256']
le=LE(raw,dict(modules(raw))['VMM']);bases={o['object']:0x100000*o['object'] for o in le.objects}
regions=[(21,0x16509,0x16532),(18,0x189a,0x1965),(18,0x182f,0x189a),(1,0x11326,0x1134a)]
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32)
proof_bytes=[]
for o,a,e in regions:
 proof_bytes.append({'object':o,'start':hex(a),'end_exclusive':hex(e),'hex':le.at(o,a,e-a).hex(),
  'instructions':[{'offset':hex(i.address),'hex':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str} for i in md.disasm(le.at(o,a,e-a),a)]})
assert le.target(21,0x1652e)==(18,0x189a)
assert le.target(21,0x16524)==(1,0x7690)
assert le.target(18,0x18bd)==(1,0x7bfc)
assert le.target(18,0x188b)==(1,0x3994)
assert le.target(1,0x3994)==(11,0xb2f)
assert le.at(18,0x1858,0x12).hex()=='8b90c804000081e28000000081ca00000020'

fixups=[]
def machine():
 u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
 for o in [1,18,21]:
  data=bytearray(le.buffers[o]);u.mem_map(bases[o],(len(data)+4095)&~4095)
  for f in le.records:
   if f['source'][0]!=o:continue
   if f['source_type'] not in [7,8]:continue
   assert f['target'] and f['additive'] is None
   off=f['source'][1];v=bases[f['target'][0]]+f['target'][1]
   if f['source_type']==8:v-=bases[o]+off+4
   struct.pack_into('<I',data,off,v&0xffffffff)
  u.mem_write(bases[o],bytes(data))
 u.mem_map(0x3000000,0x20000);return u

controls=[];rng=random.Random(0x10e16509)
for trial in range(24):
 u=machine();esp=0x301f000-32*trial;eax=rng.getrandbits(32)
 for reg in [UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP]:u.reg_write(reg,rng.getrandbits(32))
 u.reg_write(UC_X86_REG_EAX,eax);u.reg_write(UC_X86_REG_ESP,esp);u.reg_write(UC_X86_REG_EFLAGS,2|(rng.getrandbits(12)&0x8d5))
 u.emu_start(bases[21]+0x16509,bases[21]+0x16532,count=1000)
 descriptor=bases[1]+0x7690
 pointer=struct.unpack('<I',u.mem_read(bases[1]+0x7bfc,4))[0]
 field=lambda x:struct.unpack('<I',u.mem_read(descriptor+x,4))[0]
 assert pointer==descriptor and field(4)==0 and field(0x4c8)==0x80
 assert field(0xc)==0x11000 and u.reg_read(UC_X86_REG_ESP)==esp
 controls.append({'trial':trial,'heap_index':field(4),'heap0_descriptor':hex(pointer),'heap_page_flags_field':hex(field(0x4c8)),'ESP_restored':True})
 # Feed the actual initialized descriptor into the native new-page helper.
 request=0x3001000;u.mem_write(request,struct.pack('<5I',descriptor,0,0,0x1000,0))
 stack=0x301d000;u.reg_write(UC_X86_REG_ESP,stack);u.mem_write(stack,struct.pack('<II',0xdeadbeef,request))
 u.emu_start(bases[18]+0x182f,bases[18]+0x1889,count=100)
 args=struct.unpack('<8I',u.mem_read(u.reg_read(UC_X86_REG_ESP),32))
 assert args[-1]==0x20000080
 controls[-1]['PageAllocate_args_before_CALL']=[hex(x) for x in args]
 controls[-1]['PAGELOCKED_bit_set']=True

flag=Z.BitVec('heap_descriptor_flags',32);zero=Z.BitVecVal(0,32)
q=Z.Solver();q.add((flag&0x80)==0x80,((flag&0x80)|0x20000000)&0x80==zero);assert q.check()==Z.unsat
query=N/'VMM-heap0-page-lock-flag.smt2';query.write_text(q.to_smt2(),encoding='utf-8',newline='\n')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(source),'source_SHA256':r['source_sha256'],
 'Me_stock_VMM_only':True,'regions':proof_bytes,'controls':controls,'passed':len(controls),
 'native_chain':{'caller':[21,'0x16509..0x16532'],'heap_initializer':[18,'0x189a'],
 'heap0_table_cell':[1,'0x7bfc'],'heap0_descriptor':[1,'0x7690'],'page_flag_field':'descriptor+4C8h',
 'page_helper':[18,'0x182f'],'PageAllocate_indirect_cell':[1,'0x3994'],'service_ordinal':'0x53','provider':[11,'0xb2f']},
 'SMT':{'query':query.name,'SHA256':hashlib.sha256(query.read_bytes()).hexdigest(),'result':'unsat'},
 'closed_subcontract':'The recorded stock heap0 initialization writes 80h in the descriptor field consumed by the new-page helper; ordinary flag0 path passes 20000080h to native PageAllocate.',
 'limitations':['No native init reachability/live descriptor or installed VMM byte identity yet','Does not prove all allocator paths, PageAllocate implementation, heap mutation/unlock or residency for the full object lifetime','Does not close target ownership, destructor synchronization, exceptions, indirect entries or NIC caller admission'],
 'interpretation_reference':'https://github.com/JHRobotics/vmdisp9x/blob/main/vmm.h',
 'no_VM_image_or_Windows_binary_written':True,'integration_approved':False}
(N/'VMM-heap0-native-page-flags.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'passed':len(controls),'SMT':'unsat','PageAllocate_flags':'0x20000080','integration_approved':False}))
