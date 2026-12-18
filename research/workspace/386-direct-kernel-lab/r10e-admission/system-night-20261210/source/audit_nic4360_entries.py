"""Function-rooted boundaries plus exhaustive byte-overapprox of direct branches."""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile,capstone as C
path=next((P/'full-audit/stock/me').glob('*/nic1394.sys'));raw=path.read_bytes();pe=pefile.PE(data=raw)
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;X=C.x86
todo=[0x430e];seen={};edges=[];imports={i.address:(d.dll.decode(),i.name.decode() if i.name else i.ordinal) for d in pe.DIRECTORY_ENTRY_IMPORT for i in d.imports}
while todo:
 pc=todo.pop()
 while pc not in seen:
  assert 0x430e<=pc<=0x43a0
  i=next(md.disasm(pe.get_data(pc,15),pc));seen[pc]={'RVA':hex(pc),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str}
  if i.group(C.CS_GRP_RET):break
  if i.group(C.CS_GRP_CALL):
   target=i.operands[0]
   if target.type==X.X86_OP_IMM:seen[pc]['call_target_RVA']=hex(target.imm)
   elif target.type==X.X86_OP_MEM and not target.mem.base and not target.mem.index:seen[pc]['import']=imports.get(target.mem.disp)
   else:seen[pc]['unknown_call_target']=True
  if i.group(C.CS_GRP_JUMP):
   assert i.operands[0].type==X.X86_OP_IMM
   target=i.operands[0].imm;edges.append({'source':pc,'target':target});todo.append(target)
   if i.mnemonic=='jmp':break
  pc+=i.size
assert all(a in seen for a in [0x433c,0x4348,0x4360,0x4361,0x4362,0x4367])
overapprox=[]
for sec in pe.sections:
 if not sec.Characteristics&0x20000000:continue
 b=sec.get_data()
 for k in range(len(b)):
  n=None;target=None
  if b[k] in [0xe8,0xe9] and k+5<=len(b):n=5;target=sec.VirtualAddress+k+n+struct.unpack_from('<i',b,k+1)[0]
  elif (0x70<=b[k]<=0x7f or b[k] in [0xeb,0xe0,0xe1,0xe2,0xe3]) and k+2<=len(b):n=2;target=sec.VirtualAddress+k+n+struct.unpack_from('<b',b,k+1)[0]
  elif b[k]==15 and k+6<=len(b) and 0x80<=b[k+1]<=0x8f:n=6;target=sec.VirtualAddress+k+n+struct.unpack_from('<i',b,k+2)[0]
  if target is not None and 0x4360<=target<0x4367:
   address=sec.VirtualAddress+k;owner=next((a for a,r in seen.items() if a<address<a+len(bytes.fromhex(r['bytes']))),None)
   overapprox.append({'source_RVA':hex(address),'target_RVA':hex(target),'raw_bytes':b[k:k+n].hex(),
    'known_instruction_boundary':address in seen,'inside_known_instruction_RVA':hex(owner) if owner is not None else None})
assert len(overapprox)==2
assert any(r['source_RVA']=='0x433d' and r['inside_known_instruction_RVA']=='0x433c' for r in overapprox)
assert [e for e in edges if 0x4360<=e['target']<0x4367]==[{'source':0x4348,'target':0x4360}]
literal_refs=[];reloc_refs=[]
for target in range(0x4360,0x4367):
 for value,kind in [(target,'RVA'),(target+pe.OPTIONAL_HEADER.ImageBase,'preferred VA')]:
  at=0;needle=struct.pack('<I',value)
  while True:
   at=raw.find(needle,at)
   if at<0:break
   literal_refs.append({'target_RVA':hex(target),'kind':kind,'file_offset':hex(at)});at+=1
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for r in block.entries:
  if r.type==3:
   t=struct.unpack('<I',pe.get_data(r.rva,4))[0]-pe.OPTIONAL_HEADER.ImageBase
   if 0x4360<=t<0x4367:reloc_refs.append({'source_RVA':hex(r.rva),'target_RVA':hex(t)})
assert not literal_refs and not reloc_refs
assert pe.get_data(0x38ed,7)==bytes.fromhex('c745b80e430100')
assert pe.get_data(0x393a,6)==bytes.fromhex('ff153cab0100')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_SHA256':hashlib.sha256(raw).hexdigest(),
 'function_root':{'RVA':'0x430e','evidence':'native72byte callback-characteristics construction stores this address at offset0Ch and passes table to NdisMCmRegisterAddressFamily',
  'pointer_store_RVA':'0x38ed','pointer_fixup_RVA':'0x38f0','registration_call_RVA':'0x393a',
  'runtime_registration_and_dispatch_not_inferred':True},
 'function_CFG':sorted(seen.values(),key=lambda r:int(r['RVA'],16)),'direct_edges':edges,
 'exhaustive_byte_direct_transfer_overapprox':overapprox,'raw_32bit_RVA_or_VA_literals_into_window':literal_refs,
 'HIGHLOW_targets_into_window':reloc_refs,
 'false_positive':'7922 at433Dh is inside E8 CALL operand at433Ch on the rooted path; it is not a decoded JNS on that path',
 'global_indirect_or_mid_instruction_entry_closure':False,
 'remaining':['indirect/computed entries from other functions or modules','runtime code read/copy/self-modification observers',
  'external callback provider semantics and object lifetime','CPU profile initializer writer ownership and races'],
 'admitted':False,'Windows_or_ISO_modified':False}
(N/'NIC4360-entry-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'function_instructions':len(seen),'raw_direct_candidates':len(overapprox),'one_operand_false_positive':True,'literal_or_fixup_interior_refs':0,'global_closure':False}))
