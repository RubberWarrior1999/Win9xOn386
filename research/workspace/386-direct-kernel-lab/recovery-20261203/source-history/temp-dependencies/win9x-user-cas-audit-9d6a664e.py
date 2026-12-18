from pathlib import Path
import collections,hashlib,importlib.util,json,re,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'user-cas-review';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());pattern=re.compile(rb'\x0f[\xb0\xb1]')
REG=lambda i,r:i.reg_name(r)
def decoded(p,start,size):return list(MD.disasm(p.get_data(start,size),start))
def view(ins):return [{'rva':hex(i.address),'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str}for i in ins]
def loop_for(p,at,size,call=False):
 after=decoded(p,at+size,100);back=None;last=None
 for i in after[:16]:
  if i.group(capstone.CS_GRP_RET)or i.mnemonic in ['int3','ud2']:break
  if i.group(capstone.CS_GRP_JUMP)and i.operands and i.operands[0].type==capstone.x86.X86_OP_IMM:
   dest=i.operands[0].imm
   if at-512<=dest<=at:back=dest;last=i;break
  if i.group(capstone.CS_GRP_CALL):break
 if back is None:return None
 body=decoded(p,back,at-back)
 if sum(i.size for i in body)!=at-back:return {'kind':'unresolved-loop-boundary','start':hex(back)}
 if any(i.group(capstone.CS_GRP_RET)or i.mnemonic in ['int3','ud2']for i in body):return {'kind':'crosses-function-boundary: not accepted as a retry loop','start':hex(back)}
 branches=[i for i in body if i.group(capstone.CS_GRP_JUMP)]
 calls=[i for i in body if i.group(capstone.CS_GRP_CALL)]
 external=[]
 for i in body:
  if i.operands and i.operands[0].type==capstone.x86.X86_OP_MEM and i.operands[0].access&capstone.CS_AC_WRITE:
   if REG(i,i.operands[0].mem.base)not in ['ebp','esp']:external.append(i)
 if branches:kind='conditional-or-waiting-loop: preserve algorithm checks'
 elif calls:kind='loop-with-extra-calls: needs callee effects'
 elif external:kind='publication-or-external-write: ordering must be retained'
 elif not body:kind='fixed-value-retry-candidate'
 else:kind='straight-register-and-local-stack-loop: needs dataflow proof'
 return {'kind':kind,'start':hex(back),'end':hex(last.address+last.size),'body':view(body),
         'after_CAS':view([i for i in after if i.address<=last.address]),'external_writes':view(external)}

out=[];helpers=[];callers=[];checked=0
for row in rows:
 if row.get('format')!='PE'or Path(row['name']).suffix.lower()in ['.sys','.vxd','.pdr','.mpd']:continue
 b=Path(row['path']).read_bytes();p=pefile.PE(data=b,fast_load=True)
 # Subsystem=NATIVE is not a privilege test for a DLL loaded in a user process.
 if not any(s.Characteristics&0x20000000 and pattern.search(s.get_data())for s in p.sections):continue
 p.parse_data_directories();checked+=1
 rels={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
 dirs=[(d.VirtualAddress,d.VirtualAddress+d.Size,k)for k,d in enumerate(p.OPTIONAL_HEADER.DATA_DIRECTORY)if k in [0,1,2,5,6,10,11,12]and d.VirtualAddress and d.Size]
 ss=[];hs={}
 for section in p.sections:
  if not section.Characteristics&0x20000000:continue
  code=section.get_data()[:section.Misc_VirtualSize]
  for match in pattern.finditer(code):
   opcode=section.VirtualAddress+match.start();start=opcode
   # Record a genuine preceding LOCK/operand/segment prefix where present.
   while start>section.VirtualAddress and opcode-start<3 and p.get_data(start-1,1)[0]in [0xf0,0x66,0x64,0x65,0x2e,0x36,0x3e,0x26]:start-=1
   try:i=next(MD.disasm(p.get_data(start,16),start))
   except StopIteration:continue
   if 'cmpxchg'not in i.mnemonic:continue
   record={'rva':hex(start),'opcode_rva':hex(opcode),'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str,'classification':'unconfirmed-code-boundary'}
   overlap=next((r for r in rels if r<=opcode+1 and opcode<r+4),None)
   meta=next((k for a,z,k in dirs if a<=opcode<z),None)
   if overlap is not None:record.update(classification='relocation-field-overlaps-opcode: not a standalone instruction',relocation_rva=hex(overlap))
   elif meta is not None:record.update(classification='declared-PE-metadata: not accepted as executable',directory=meta)
   else:
    lp=loop_for(p,start,i.size)
    if lp:record['loop']=lp;record['classification']=lp['kind']
    tail=decoded(p,start+i.size,16)
    # Exact stdcall CAS helper used by several MS libraries and KERNEL32.
    for prefix in ['8b4c24048b5424088b44240c','558bec568b75088b45108b4d0c','558bec8b4d088b550c8b4510']:
     pre=bytes.fromhex(prefix);head=start-len(pre)
     if p.get_data(head,len(pre))==pre and any(x.mnemonic=='ret'for x in tail[:4]):
      ret=next(x for x in tail[:4]if x.mnemonic=='ret');cleanup=int(ret.op_str,0)if ret.op_str else 0
      hs[head]={'entry':hex(head),'CAS_rva':hex(start),'prototype':'pointer, desired, expected','calling_convention':'stdcall'if cleanup==12 else'cdecl'if cleanup==0 else'other cleanup','callee_stack_cleanup':cleanup,'bytes':p.get_data(head,ret.address+ret.size-head).hex()}
      record['classification']='real-CAS-helper: condition required';break
   record['context_before_hex']=p.get_data(max(section.VirtualAddress,start-24),min(24,start-section.VirtualAddress)).hex()
   record['following']=view(decoded(p,start+i.size,40)[:8]);ss.append(record)
 # Imported CAS and local thunks/calls must also be inspected at caller level.
 imports={imp.address:imp.name.decode()for dll in getattr(p,'DIRECTORY_ENTRY_IMPORT',[])for imp in dll.imports if imp.name and b'InterlockedCompareExchange'in imp.name}
 for section in p.sections:
  if not section.Characteristics&0x20000000:continue
  code=section.get_data()[:section.Misc_VirtualSize];base=section.VirtualAddress
  for m in re.finditer(rb'\xff\x25',code):
   at=m.start()
   if at+6<=len(code)and struct.unpack_from('<I',code,at+2)[0]in imports:hs[base+at]={'entry':hex(base+at),'prototype':'import thunk','import':imports[struct.unpack_from('<I',code,at+2)[0]]}
  for match in re.finditer(rb'\xe8|\xff\x15',code):
   pos=match.start()
   at=base+pos;target=None;length=0
   if code[pos]==0xe8 and pos+5<=len(code):
    dest=at+5+struct.unpack_from('<i',code,pos+1)[0]
    if dest in hs:target=hs[dest];length=5
   elif code[pos:pos+2]==b'\xff\x15'and pos+6<=len(code):
    ptr=struct.unpack_from('<I',code,pos+2)[0]
    if ptr in imports:target={'import':imports[ptr]};length=6
   if target:
    callers.append({'system':row['system'],'file':row['name'],'source_sha256':row['sha256'],'call_rva':hex(at),'target':target,
                    'loop':loop_for(p,at,length,True),'before':view(decoded(p,max(section.VirtualAddress,at-64),64)),'after':view(decoded(p,at+length,48)[:12])})
 for h in hs.values():helpers.append({'system':row['system'],'file':row['name'],**h})
 if ss:out.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],
                    'subsystem':p.OPTIONAL_HEADER.Subsystem,'user_mode_policy':'DLL/EXE/AX/etc; no CLI regardless of subsystem header','sites':ss})
 if checked%10==0:print('User PE modules scanned',checked,flush=True)

# Consumers importing CAS but containing no opcode also require caller review.
inventory=json.loads((P/'r3/kernel32-interlocked-audit.json').read_text())['Interlocked_import_consumers']
for impmod in inventory:
 if Path(impmod['file']).suffix.lower()in ['.sys','.vxd','.pdr','.mpd']:continue
 if not any('CompareExchange'in x['name']for x in impmod['imports']):continue
 if any(x['system']==impmod['system']and x['file']==impmod['file']for x in out):continue
 row=next(x for x in rows if x['system']==impmod['system']and x['sha256']==impmod['sha256']);p=pefile.PE(row['path'])
 imports={i.address:i.name.decode()for dll in getattr(p,'DIRECTORY_ENTRY_IMPORT',[])for i in dll.imports if i.name and b'InterlockedCompareExchange'in i.name}
 thunks={}
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  code=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\xff\x25',code):
   k=m.start()
   if k+6<=len(code)and (ptr:=struct.unpack_from('<I',code,k+2)[0])in imports:thunks[sec.VirtualAddress+k]={'entry':hex(sec.VirtualAddress+k),'prototype':'import thunk','import':imports[ptr]}
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  code=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\xff\x15|\xe8',code):
   k=m.start();at=sec.VirtualAddress+k;target=None;length=0
   if code[k]==0xe8 and k+5<=len(code):
    dest=at+5+struct.unpack_from('<i',code,k+1)[0]
    if dest in thunks:target=thunks[dest];length=5
   elif k+6<=len(code):
    ptr=struct.unpack_from('<I',code,k+2)[0]
    if ptr in imports:target={'import':imports[ptr]};length=6
   if target:callers.append({'system':row['system'],'file':row['name'],'source_sha256':row['sha256'],'call_rva':hex(at),'target':target,'loop':loop_for(p,at,length,True),
     'before':view(decoded(p,max(sec.VirtualAddress,at-64),64)),'after':view(decoded(p,at+length,48)[:12])})
(O/'raw-user-CMPXCHG.json').write_text(json.dumps(out,indent=2));(O/'CAS-helpers.json').write_text(json.dumps(helpers,indent=2));(O/'CAS-callers.json').write_text(json.dumps(callers,indent=2))
summary={'user_PE_modules_with_raw_opcode':len(out),'raw_sites':sum(len(x['sites'])for x in out),
         'classifications':dict(collections.Counter(s['classification']for r in out for s in r['sites'])),
         'CAS_helper_or_import_calls':len(callers),'caller_loops':sum(x['loop']is not None for x in callers),
         'scope':'Raw executable-section scan, exact helper patterns and CAS calls with bounded branch analysis. Raw matches are not assumed to be actual instructions; indirect/dynamic calls remain explicitly unproved.'}
(O/'audit-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
