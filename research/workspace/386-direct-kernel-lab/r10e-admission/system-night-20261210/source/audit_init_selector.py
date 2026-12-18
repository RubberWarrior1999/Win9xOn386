"""Investigate existing one-time Interlocked selection; no DLL/disk is modified."""
from pathlib import Path
import sys,struct,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(D/'nt4-386-audit/tools/python'),str(P/'r10-performance-integration/tools/python')]
import pefile,capstone,z3
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
K=Ks(KS_ARCH_X86,KS_MODE_32);MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
def sha(b):return hashlib.sha256(b).hexdigest()
def ins(b,at):return [{'rva':hex(i.address),'bytes':bytes(i.bytes).hex(),'asm':i.mnemonic+' '+i.op_str} for i in MD.disasm(b,at)]
specs=[('98fe','WIN98_33',0x57f44,0x57039),('98se','WIN98_31',0x57f40,0x57039),('me','WIN_11',0x59f58,0x59031)]
rows=[];queries=[]
for system,cab,entry,caller in specs:
 path=P/'full-audit/stock'/system/cab/'kernel32.dll';raw=path.read_bytes();pe=pefile.PE(data=raw)
 base=pe.OPTIONAL_HEADER.ImageBase;old=pe.get_data(entry,51);dec=ins(old,entry)
 assert dec[0]['asm'].startswith('call ') and dec[-1]['asm'].strip()=='ret'
 assert old[5:10]==bytes.fromhex('83e0047528')
 ptrs=[]
 for j in range(4):
  at=10+10*j;assert old[at]==0xb8 and old[at+5]==0xa3
  native,pointer=struct.unpack_from('<I',old,at+1)[0],struct.unpack_from('<I',old,at+6)[0]
  initial=struct.unpack('<I',pe.get_data(pointer-base,4))[0]
  assert pointer%4==0 and (pointer&0xfff)<=0xffc
  ptrs.append({'pointer_VA':pointer,'pointer_RVA':pointer-base,'native_VA':native,
               'native_RVA':native-base,'initial_slow_VA':initial,'initial_slow_RVA':initial-base})
 # Keep the original GetWinFlags/thunk call, including its register and service effects.
 # An AC probe changes EAX/arith flags only; its stack use stays explicitly gated.
 first=ptrs[0]['pointer_VA']
 stores=[]
 for j,p in enumerate(ptrs):
  disp=p['pointer_VA']-first
  if j==1:
   b=b'\xc6\x80'+struct.pack('<i',disp)+bytes([p['native_RVA']&255])
  elif disp==0:b=b'\xc6\x00'+bytes([p['native_RVA']&255])
  else:b=b'\xc6\x40'+bytes([disp,p['native_RVA']&255])
  stores.extend(b)
 payload=bytes([0xb8])+struct.pack('<I',first)+bytes(stores)
 byte_directive='.byte '+','.join(str(x) for x in payload)
 cpu_call=dec[0]['asm']
 asm=(cpu_call+';pushfd;pushfd;xor dword ptr [esp],0x40000;popfd;pushfd;pop eax;'
      'xor eax,[esp];popfd;bt eax,18;jnc finish;'+byte_directive+';finish:ret')
 new=bytes(K.asm(asm,entry)[0]);assert len(new)==len(old)==51
 newdec=ins(new,entry);assert len(b''.join(bytes.fromhex(i['bytes']) for i in newdec))==51
 relocations=[{'rva':e.rva,'type':e.type} for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]) for e in block.entries if entry<=e.rva<entry+51 and e.type]
 # One new HIGHLOW field: immediate of MOV EAX,table. All old8 fields are removed.
 mov=new.find(b'\xb8'+struct.pack('<I',first));assert mov>=0
 newrel=[{'rva':entry+mov+1,'type':3}]
 matches=[]
 for section in pe.sections:
  b=section.get_data()
  for at in range(len(b)-4):
   if b[at]==0xe8 and section.VirtualAddress+at+5+struct.unpack_from('<i',b,at+1)[0]==entry:
    matches.append(section.VirtualAddress+at)
 assert caller in matches
 proofs=[]
 for p in ptrs:
  B=z3.BitVec('load_base',32);oldvalue=B+p['initial_slow_RVA'];expected=B+p['native_RVA']
  updated=(oldvalue & z3.BitVecVal(0xffffff00,32))|z3.BitVecVal(p['native_RVA']&255,32)
  s=z3.Solver();s.add((B&255)==0,updated!=expected)
  text=s.to_smt2();result=str(s.check());assert result=='unsat'
  name=f'{system}-{p["pointer_RVA"]:x}-byte-update.smt2';(N/name).write_text(text)
  s2=z3.Solver();s2.add(updated!=expected);counter=str(s2.check());assert counter=='sat'
  example=s2.model().eval(B,model_completion=True).as_long()
  s3=z3.Solver();again=(updated&z3.BitVecVal(0xffffff00,32))|z3.BitVecVal(p['native_RVA']&255,32)
  s3.add(again!=updated);idempotent=str(s3.check());assert idempotent=='unsat'
  proofs.append({'pointer_RVA':hex(p['pointer_RVA']),'aligned_relocation_equivalence':result,
   'query':name,'query_sha256':sha(text.encode()),'idempotence':idempotent,
   'without_alignment':counter,'negative_load_base':hex(example)})
 rows.append({'system':system,'source':str(path),'sha256':sha(raw),'entry_RVA':hex(entry),
  'original_hex':old.hex(),'candidate_hex':new.hex(),'bytes_before':51,'bytes_after':51,
  'original_disassembly':dec,'candidate_disassembly':newdec,'pointers':ptrs,
  'relocations_remove':relocations,'relocations_add':newrel,
  'raw_direct_call_matches':[hex(x) for x in matches],
  'one_recorded_caller_continuation':ins(pe.get_data(caller+5,35),caller+5),
  'proofs':proofs,'native_fast_path_bytes_to_preserve':'exact stock bodies, including XADD/CMPXCHG',
  'new_DLL_written':False,'integration_approved':False})
fatns={'__name__':'readonly_FAT16'}
exec(compile((P/'r6/source/win9x-r6-fat.py').read_text(),'<preserved FAT16>','exec'),fatns)
disk=E/'windows/me-apps-11/disk.img';fat=fatns['Fat16'](disk)
try:private=fat.read('WINDOWS/SYSTEM/KERNEL32.DLL');assert private
finally:fat.close()
stock=(P/'full-audit/stock/me/WIN_11/kernel32.dll').read_bytes()
pp=pefile.PE(data=private);sp=pefile.PE(data=stock)
private_diff={'private_disk':str(disk),'private_module_sha256':sha(private),
 'stock_module_sha256':sha(stock),'same_length':len(private)==len(stock),
 'different_byte_count':sum(a!=b for a,b in zip(private,stock)),
 'init_51_bytes_identical':pp.get_data(0x59f58,51)==sp.get_data(0x59f58,51),
 'exports_identical':[(s.name,s.address) for s in pp.DIRECTORY_ENTRY_EXPORT.symbols]==[(s.name,s.address) for s in sp.DIRECTORY_ENTRY_EXPORT.symbols]}
assert private_diff['same_length'] and private_diff['different_byte_count']==8 and private_diff['init_51_bytes_identical']
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'private_disk_contrast':private_diff,
 'proposal':'Keep original thunk call, replace its CPU-family decision with one-time AC capability probe; write only the differing low byte of each already-relocated slow-path pointer on486+. Restore original fast-body bytes where historically overwritten. No per-operation selector.',
 'closed_local_contracts':['51-byte complete instruction decoding in all3 independently hashed stocks',
  '12 modular32-bit relocation proofs UNSAT for load_base%256=0',
  '12 idempotence proofs UNSAT; SUB-based update explicitly not used',
  'original service/thunk call retained, including ECX/EDX and service effects',
  'pointer stores do not add a target-memory read; all pointers DWORD aligned and wholly within page'],
 'remaining_gates':['actual loader load-base alignment and initialization ownership',
  'all direct/indirect/interior entries and code observers, not just raw direct-call matches',
  'EAX/arithmetic-flags liveness through the sole recorded caller, including fault recovery',
  'DWORD-aligned resident writable stack during AC probe; AC/AM, TF/RF/interrupt behavior',
  'ordinary RAM/non-MMIO pointer storage, fault recovery, relocation rebuild',
  'actual Am386/486 CPU-model AC behavior and per-profile PIT',
  'resident table selection and Windows non-game regressions'],
 'rejected_shortcuts':['Repeated SUB on pointer table is not idempotent.',
  'Unaligned relocation bases invalidate low-byte replacement.',
  'Static initial pointer contents do not establish live dispatch choices.',
  'Do not execute linear suffix bytes skipped by historical short JMP patches.'],
 'Windows_binary_or_ISO_modified':False,'integration_approved':False}
(N/'Interlocked-init-selector-contract.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'modules':len(rows),'modular_proofs':12,'idempotence_proofs':12,'bytes_each':51,'Windows_writes':0}))
