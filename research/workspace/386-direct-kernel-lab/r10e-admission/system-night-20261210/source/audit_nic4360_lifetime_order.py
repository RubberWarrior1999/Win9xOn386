"""Read-only, local lifetime ordering. No external NDIS scheduling assumption."""
from pathlib import Path
import sys,json,hashlib,datetime,struct
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python')]
import pefile,capstone as C
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
path=P/'full-audit/stock/me/BASE2/nic1394.sys';raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e898ef76287b0112b100edf8969c7622129dd44954a2e5e4b7e285ed79c5f416'
pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase;assert base==0x10000
e=json.loads((N/'NIC4360-entry-audit.json').read_text())
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
ins={int(r['RVA'],16):next(md.disasm(bytes.fromhex(r['bytes']),int(r['RVA'],16))) for r in e['function_CFG']}
succ={a:set() for a in ins}
for a,i in ins.items():
 if i.group(C.CS_GRP_RET):continue
 if i.group(C.CS_GRP_JUMP):
  succ[a].add(i.operands[0].imm)
  if i.mnemonic!='jmp':succ[a].add(a+i.size)
 else:succ[a].add(a+i.size)
 assert succ[a]<=set(ins)
def reachable(a,b,removed=()):
 todo=[a];seen=set(removed)
 while todo:
  a=todo.pop()
  if a in seen:continue
  if a==b:return True
  seen.add(a);todo.extend(succ[a])
 return False
assert reachable(0x4360,0x4397)
assert not reachable(0x4360,0x4397,{0x4390})
assert not reachable(0x4360,0x4397,{0x4382})
assert not reachable(0x430e,0x4397,{0x4360})
assert not reachable(0x4360,0x439e,{0x4397})
# Read/copy actual local helpers, including the two different reference fields.
windows={hex(a):pe.get_data(a,n).hex() for a,n in [(0x59b2,17),(0x59d4,17),(0x5962,48),(0x58ba,16)]}
assert pe.get_data(0x5967,3).hex()=='8d463c'
assert pe.get_data(0x58bf,3).hex()=='8d4608'
assert pe.get_data(0x59d8,3).hex()=='83c03c'
assert pe.get_data(0x59b6,3).hex()=='83c008'
assert pe.get_data(0x4382,5).hex()=='e833150000'
assert pe.get_data(0x4397,5).hex()=='e8c6150000'
assert pe.get_data(0x42a7,2).hex()=='8930'
assert pe.get_data(0x42b8,5).hex()=='e817170000'
rows=[]
for allocation in [0x30000,0x31000,0x31fd8,0x33004]:
 for parent_refs in [1,2,7,0x7fffffff]:
  u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0,0x100000)
  u.mem_write(base,pe.get_memory_mapped_image())
  u.mem_write(0x7da0,bytes(8)+bytes.fromhex('ffff0000009acf00ffff00000092cf00'))
  u.reg_write(UC_X86_REG_GDTR,(0,0x7da0,23,0));u.reg_write(UC_X86_REG_CR0,1)
  u.reg_write(UC_X86_REG_CS,8)
  for reg in [UC_X86_REG_SS,UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_FS,UC_X86_REG_GS]:u.reg_write(reg,16)
  frame=0x70000;output=0x71000;parent=0x40000;obj=allocation+8
  def rd(a):return struct.unpack('<I',u.mem_read(a,4))[0]
  def wr(a,v):u.mem_write(a,struct.pack('<I',v&0xffffffff))
  u.mem_write(obj,bytes([0xa5])*0x130)
  wr(allocation,0x130);wr(allocation+4,0x6433314e)
  wr(frame+8,allocation);wr(frame+12,0x12345678);wr(frame+16,output)
  wr(parent,0x6333314e);wr(parent+8,parent_refs);wr(parent+0x1c,0x42000)
  wr(output,0xdeadbeef)
  for reg,v in [(UC_X86_REG_EBP,frame),(UC_X86_REG_ESP,0x6ff00),(UC_X86_REG_EBX,parent),(UC_X86_REG_ESI,0x6433314e),(UC_X86_REG_EFLAGS,2)]:u.reg_write(reg,v)
  events=[]
  def hook(uc,at,size,data):
   rva=at-base
   if rva in [0x42a9,0x42bd,0x42c3]:
    events.append(dict(after={0x42a9:'output-context-store',0x42bd:'own-reference-increment',0x42c3:'parent-reference-increment'}[rva],
                       EIP=hex(at),output=hex(rd(output)),own_refs=rd(obj+0x3c),parent_refs=rd(parent+8)))
   if rva==0x42c3:uc.emu_stop();return
   if rva in [0x59dc,0x59ba]:
    assert pe.get_data(rva,6).hex()=='ff1520ab0100'
    sp=uc.reg_read(UC_X86_REG_ESP);address=rd(sp);value=(rd(address)+1)&0xffffffff
    wr(address,value);uc.reg_write(UC_X86_REG_EAX,value)
    # Explicit import cut: stdcall increment consumes its argument. CALL itself
    # is skipped, so no artificial return address is created.
    uc.reg_write(UC_X86_REG_ESP,sp+4);uc.reg_write(UC_X86_REG_EIP,at+6)
  u.hook_add(UC_HOOK_CODE,hook)
  u.emu_start(base+0x4266,0,count=2000)
  assert len(events)==3 and all(x['output']==hex(obj) for x in events)
  assert [x['own_refs'] for x in events]==[0,1,1]
  assert [x['parent_refs'] for x in events]==[parent_refs,parent_refs,(parent_refs+1)&0xffffffff]
  rows.append(dict(allocation=hex(allocation),parent_refs_initial=parent_refs,events=events))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=str(path),SHA256=hashlib.sha256(raw).hexdigest(),
 rooted_callback_instructions=len(ins),helper_windows=windows,constructor_prefix_controls=rows,
 local_closed=['On the registered 430Eh root, reaching 4397h requires passing candidate4360h, parent-release4382h and unlock4390h.',
               'After candidate4360h, normal local return requires own-reference release4397h; no own-release call precedes it on this callback path.',
               'Actual create prefix stores the output context at42A7h while own+3Ch reference is still zero, then increments it via59D4h; parent+8h is a distinct field via59B2h.',
               'Own release5962h decrements object+3Ch; parent release58BAh decrements its argument+8h. These are not interchangeable lifetime proofs.'],
 explicit_model_cuts=['Allocator already succeeded; start4266h with its returned pointer in[EBP+8].',
                      'Valid flat32 segments, DF=0, ordinary mapped private RAM, stable object/parent and instruction bytes.',
                      'Two NdisInterlockedIncrement imports are explicit sequential integer cuts, not a concurrency or allocator proof.'],
 publication_gate='Output pointer publication alone does not establish lifetime: provider must not dispatch callbacks before successful CreateVc initialization/return. The local early-publication window is real, but reachability of premature dispatch in Windows Me is NOT established.',
 remaining=['Actual NDIS create/delete scheduling and outstanding references across callbacks',
            'Parent lifetime and shared-lock ownership through parent release',
            'Installed driver binding, indirect entries, native recovery and workload regression'],
 no_claim_of_reachable_Windows_race=True,admitted=False,ISO_or_disk_writes=False)
q=N/'NIC4360-lifetime-order-controls.json';assert not q.exists();q.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(prefix_controls=len(rows),local_CFG_order_checks=5,early_publication_observed=True,Windows_race_proven=False,admitted=False)))
