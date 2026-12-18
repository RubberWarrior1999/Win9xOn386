"""Bounded reachable-code evidence, never a proof that computed writers are absent."""
from pathlib import Path
import sys,json,hashlib,struct,datetime,collections
N=Path(__file__).resolve().parents[1]
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone as C
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True

def audit(m):
 raw=Path(m['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==m['sha256']
 pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase
 code=[s for s in pe.sections if s.Characteristics&0x20]
 def executable(a):return any(s.VirtualAddress<=a<s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData) for s in code)
 roots={pe.OPTIONAL_HEADER.AddressOfEntryPoint,int(m['entry_RVA'],16)}
 roots.update(e.address for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if not e.forwarder and executable(e.address))
 roots.update(p['native_RVA'] for p in m['pointers']);roots.update(p['initial_slow_RVA'] for p in m['pointers'])
 todo=collections.deque(sorted(roots));ins={};edges=[];unresolved=[];bad=[]
 while todo:
  a=todo.popleft()
  while a not in ins and executable(a):
   i=next(md.disasm(pe.get_data(a,15),a,count=1),None)
   if not i:bad.append(a);break
   ins[a]=i;nxt=a+i.size;branch=i.group(C.CS_GRP_JUMP);call=i.group(C.CS_GRP_CALL)
   if branch or call:
    if i.operands and i.operands[0].type==C.x86.X86_OP_IMM:
     t=i.operands[0].imm&0xffffffff;edges.append((a,t,'call' if call else 'branch'))
     if executable(t):todo.append(t)
    else:unresolved.append({'RVA':hex(a),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str})
   if i.group(C.CS_GRP_RET) or i.mnemonic in ['jmp','ljmp','iret','iretd','ud2','hlt']:break
   a=nxt
 assert len(ins)<150000
 owner={}
 for a,i in ins.items():
  for b in range(a,a+i.size):owner.setdefault(b,[]).append(a)
 slots=[]
 for p in m['pointers']:
  va=p['pointer_VA'];needle=struct.pack('<I',va);hits=[];at=raw.find(needle)
  while at>=0:
   try:rva=pe.get_rva_from_offset(at)
   except Exception:rva=None
   starts=set(owner.get(rva,[])) if rva is not None else set()
   hits.append({'file_offset':hex(at),'RVA':hex(rva) if rva is not None else None,
    'reachable_containing_instructions':[{'RVA':hex(a),'bytes':ins[a].bytes.hex(),'asm':ins[a].mnemonic+' '+ins[a].op_str} for a in sorted(starts)]})
   at=raw.find(needle,at+1)
  semantic=[]
  for a,i in ins.items():
   for o in i.operands:
    if o.type==C.x86.X86_OP_MEM and not o.mem.base and not o.mem.index and o.mem.disp&0xffffffff==va:
     semantic.append({'RVA':hex(a),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str,
      'operand_access':o.access,'reads':bool(o.access&C.CS_AC_READ),'writes':bool(o.access&C.CS_AC_WRITE),
      'segment':i.reg_name(o.mem.segment) if o.mem.segment else 'default'})
  slots.append({'slot_RVA':hex(p['pointer_RVA']),'initial_value':hex(struct.unpack('<I',pe.get_data(p['pointer_RVA'],4))[0]),
    'native_RVA':hex(p['native_RVA']),'slow_RVA':hex(p['initial_slow_RVA']),
    'all_raw_exact_VA_occurrences':hits,'reachable_absolute_memory_uses':semantic})
 overlaps=[{'byte_RVA':hex(b),'instruction_starts':[hex(a) for a in starts]} for b,starts in owner.items() if len(starts)>1]
 return {'system':m['system'],'source_SHA256':m['sha256'],'code_sections_include_INIT':True,'roots':len(roots),
  'reachable_instructions':len(ins),'direct_edges':len(edges),'undecodable_heads':[hex(x) for x in bad],
  'overlap_count':len(overlaps),'overlap_examples':overlaps[:30],'unresolved_count':len(unresolved),
  'unresolved_transfers':unresolved,'slots':slots,
  'limits':['Computed or externally modified slot addresses are not excluded','Recursive decoding is evidence from declared roots, not complete code/data certification',
   'Raw literal absence does not exclude base-plus-offset addressing','Slot publication ordering and initialization serialization still require runtime or loader contract']}

if __name__=='__main__':
 c=json.loads((N/'Interlocked-init-selector-contract.json').read_text())
 result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':[audit(m) for m in c['modules']],
  'admitted':False,'Windows_disks_ISOs_modified':False}
 out=N/'KERNEL32-dispatch-reference-evidence.json';assert not out.exists();out.write_text(json.dumps(result,indent=2))
 print(json.dumps([{'system':m['system'],'instructions':m['reachable_instructions'],'unresolved':m['unresolved_count'],
  'slot_uses':[s['reachable_absolute_memory_uses'] for s in m['slots']]} for m in result['modules']],indent=2))
