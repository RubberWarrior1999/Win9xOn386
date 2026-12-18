"""Rooted LE audit, one module at a time. No linear-data admission or VM use."""
from pathlib import Path
import sys,json,hashlib,datetime,collections,struct,ctypes,os,traceback
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(E/'source')]
import capstone as C
from le_readonly import LE,modules
from resources import require
X=C.x86;MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
from ctypes import wintypes
ctypes.windll.kernel32.GetCurrentProcess.restype=wintypes.HANDLE
ctypes.windll.kernel32.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD]
ctypes.windll.kernel32.SetPriorityClass.restype=wintypes.BOOL
try:
 priority_lowered=bool(ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000))
except OSError:priority_lowered=False
OUT=N/'core-LE';OUT.mkdir(exist_ok=True)
closing=datetime.datetime.fromisoformat(json.loads((N/'SESSION.json').read_text())['closing_window_UTC'])
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def valid(le,key):
 o,a=key
 return 1<=o<=len(le.objects) and bool(le.objects[o-1]['flags']&4) and bool(le.objects[o-1]['flags']&0x2000) and 0<=a<len(le.buffers[o])
def audit(le):
 ddb=le.ddb_info();assert ddb
 seeds={}
 for name in ['control','V86_API','PM_API']:
  if ddb[name]:seeds[tuple(ddb[name])]='DDB '+name
 if ddb['service_table']:
  o,a=ddb['service_table'];assert ddb['service_count']<4096
  for k in range(ddb['service_count']):
   t=le.target(o,a+4*k)
   if t:seeds[tuple(t)]='normal DDB service '+hex(k)
 seen={};parents={};transfers=[];services=[];special=[];reads=[];budget=200000
 work=[(key,None,why) for key,why in seeds.items() if valid(le,key)]
 while work and len(seen)<budget:
  key,parent,why=work.pop();o,pc=key;b=le.buffers[o]
  while valid(le,(o,pc)) and (o,pc) not in seen and len(seen)<budget:
   key=(o,pc)
   if b[pc:pc+2]==b'\xcd\x20' and pc+6<=len(b):
    service=struct.unpack_from('<I',b,pc+2)[0];tail=bool(service&0x8000)
    rec={'size':6,'bytes':b[pc:pc+6].hex(),'asm':('VxDJmp ' if tail else 'VxDCall ')+hex(service&~0x8000)}
    seen[key]=rec;parents[key]=(parent,why)
    services.append({'object':o,'offset':hex(pc),'service_DWORD':hex(service),
     'device':service>>16,'ordinal':service&0x7fff,'tail_jump_bit15':tail,'inline_data_not_decoded':True})
    if tail:break
    parent=key;why='fallthrough after service DWORD';pc+=6;continue
   i=next(MD.disasm(b[pc:pc+15],pc),None)
   if i is None:break
   rec={'size':i.size,'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str}
   seen[key]=rec;parents[key]=(parent,why)
   if i.mnemonic in ['xadd','cmpxchg','cmpxchg8b','bswap','invlpg','pushfd','popfd','lahf','sahf'] or any(i.mnemonic.endswith(' '+s) for s in ['xadd','cmpxchg','cmpxchg8b']):
    special.append({'object':o,'offset':hex(pc),'instruction':rec['asm'],'bytes':rec['bytes']})
   refs=[le.fixups[o,a] for a in range(pc+1,pc+i.size) if (o,a) in le.fixups]
   for op in i.operands:
    if op.type==X.X86_OP_MEM and op.access&C.CS_AC_READ and i.mnemonic!='lea':
     for r in refs:
      if r['target'] and valid(le,tuple(r['target'])):
       reads.append({'object':o,'offset':hex(pc),'asm':rec['asm'],'target':r['target'],
        'width':op.size,'indexed_or_based':bool(op.mem.base or op.mem.index),
        'scope':'code-address memory operand; runtime segment/base/index and copy aliases remain obligations'})
   if i.group(C.CS_GRP_RET) or i.mnemonic in ['iret','iretd','int3','ud2','hlt']:break
   if i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL):
    targets=[];how='unresolved transfer'
    if i.mnemonic in ['ljmp','lcall']:
     if len(i.operands)==2 and all(op.type==X.X86_OP_IMM for op in i.operands):
      for r in refs:
       if r['target'] and r['source_type']==2:
        targets.append((r['target'][0],i.operands[1].imm));how='far immediate selector fixup plus instruction offset'
       elif r['target'] and r['source_type'] in [3,6]:targets.append(tuple(r['target']));how='far pointer fixup'
    elif i.operands and i.operands[0].type==X.X86_OP_IMM:
     rr=[r for r in refs if r['target'] and r['source_type'] in [7,8]]
     targets=[tuple(r['target']) for r in rr] if rr else [(o,i.operands[0].imm)]
     how='internal operand fixup' if rr else 'direct relative transfer'
    elif i.operands and i.operands[0].type==X.X86_OP_MEM:
     m=i.operands[0].mem
     if not m.base and not m.index:
      for r in refs:
       if r['target']:
        t=le.target(*r['target'])
        if t:targets.append(tuple(t));how='initial indirect cell value; runtime writer closure not inferred'
    transfers.append({'object':o,'offset':hex(pc),'asm':rec['asm'],'targets':targets,'evidence':how})
    for t in targets:
     if valid(le,t):work.append((t,key,how))
    if i.mnemonic in ['jmp','ljmp']:break
   parent=key;why='fallthrough';pc+=i.size
 for site in special:
  key=(site['object'],int(site['offset'],16));w=[]
  for _ in range(8):
   if key not in seen:break
   p,why=parents[key];w.append({'object':key[0],'offset':hex(key[1]),'asm':seen[key]['asm'],'via':why})
   if p is None:break
   key=p
  site['reverse_witness']=w;site['dynamically_executed_this_session']=False
 # Local pairs only. No call/jump/unknown stack correction is silently crossed.
 pairs=[]
 for (o,pc),rec in seen.items():
  if rec['asm'].strip()!='pushfd':continue
  depth=4;cur=pc+rec['size'];body=[];touch_ah=False;memory=False;saved_image_write=False
  for _ in range(32):
   r=seen.get((o,cur))
   if r is None or r['asm'].startswith(('VxDCall','VxDJmp')):break
   i=next(MD.disasm(le.buffers[o][cur:cur+15],cur),None)
   if i is None or i.group(C.CS_GRP_CALL) or i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_RET):break
   if i.mnemonic in ['int','iret','iretd','int3','hlt','ud2']:break
   if i.mnemonic=='popfd' and depth==4:
    pairs.append({'object':o,'push_offset':hex(pc),'pop_offset':hex(cur),'body':body,
     'AH_touched_by_body':touch_ah,'body_has_memory_operand':memory,
     'possible_saved_image_write':saved_image_write,'local_pair_only':True,
     'flag_liveness_memory_async_exception_contract_closed':False});break
   rr,ww=i.regs_access();regnames={i.reg_name(v) for v in list(rr)+list(ww)}
   if regnames&{'eax','ax','ah'}:touch_ah=True
   for op in i.operands:
    if op.type==X.X86_OP_MEM:
     memory=True
     if op.access&C.CS_AC_WRITE and (op.mem.base in [X.X86_REG_ESP,X.X86_REG_SP] or op.mem.index in [X.X86_REG_ESP,X.X86_REG_SP]):saved_image_write=True
   if i.mnemonic in ['push','pushfd']:depth+=4
   elif i.mnemonic in ['pop','popfd']:depth-=4
   elif i.mnemonic=='pushal':depth+=32
   elif i.mnemonic=='popal':depth-=32
   elif X.X86_REG_ESP in ww or X.X86_REG_SP in ww:break
   if depth<4:break
   body.append({'offset':hex(cur),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str});cur+=i.size
 return {'DDB':ddb,'objects':le.objects,'internal_fixup_sources':len(le.fixups),
  'equivalent_cross_page_duplicate_sources':sum('equivalent_page_record_offsets' in r for r in le.records),
  'rooted_instruction_count':len(seen),'budget_exhausted':len(seen)>=budget,
  'roots':[{'object':k[0],'offset':hex(k[1]),'why':v} for k,v in seeds.items()],
  'special_instructions':special,'inline_services':services,'indirect_and_direct_transfers':transfers,
  'code_read_operands':reads,'local_FLAGS_pairs':pairs,
  'Win32_service_table_scope':'DDB Win32 pointer is a runtime registration field; null on disk does not mean no Win32 services.',
  'unresolved_transfers':sum(not t['targets'] for t in transfers),
  'global_indirect_entry_closure':False,'normal_service_roots_are_not_runtime_frequencies':True}
def main():
 require('central-LE-static-audit',40_000_000)
 names=['vwin32.vxd','vtd.vxd','vpicd.vxd','vfat.vxd','v86mmgr.vxd','ifsmgr.vxd','ios.vxd',
        'ntkern.vxd','dynapage.vxd','vcache.vxd','pageswap.vxd','vxdldr.vxd','vmcpd.vxd','parity.vxd']
 tasks=[]
 for system in ['98fe','98se','me']:
  for name in names:
   paths=list((P/'full-audit/stock'/system).glob('*/'+name))
   if paths:tasks.append((system,name,paths[0],None))
 sources=[('98fe',D/'386-cpu-identification-audit/98fe/VMM32-analysis-copy.VXD'),
  ('98se',D/'win98se-386-audit/cpu-detection/original/vmm32.vxd'),
  ('me',D/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch/VMM32-original-W3.VXD')]
 for system,path in sources:
  if path.exists():tasks.append((system,'VMM',path,'VMM'))
 summary=[]
 for number,(system,name,path,member) in enumerate(tasks,1):
  if datetime.datetime.now(datetime.timezone.utc)>=closing:break
  out=OUT/(system+'-'+name.replace('.','_')+'.json')
  if out.exists():summary.append(json.loads(out.read_text()));continue
  state={'UTC':now(),'PID':os.getpid(),'task':number,'total':len(tasks),'system':system,'module':name}
  (N/'core-LE-audit-state.json').write_text(json.dumps(state,indent=2),encoding='utf-8')
  raw=path.read_bytes();record={'UTC':now(),'system':system,'name':name,'source':str(path),'source_sha256':sha(raw)}
  try:
   h=dict(modules(raw))[member] if member else None
   le=LE(raw,h);record.update(audit(le));record['completed']=True
  except Exception as exc:record.update(completed=False,error=repr(exc),classification='static_reader_or_unsupported_format_not_Windows_failure')
  out.write_text(json.dumps(record,indent=2),encoding='utf-8');summary.append(record)
  print(number,'/',len(tasks),system,name,record.get('rooted_instruction_count',record.get('error')),flush=True)
 totals={'modules_attempted':len(summary),'modules_completed':sum(r.get('completed',False) for r in summary),
  'rooted_instructions':sum(r.get('rooted_instruction_count',0) for r in summary),
  'special_instructions':sum(len(r.get('special_instructions',[])) for r in summary),
  'local_FLAGS_pairs':sum(len(r.get('local_FLAGS_pairs',[])) for r in summary),
  'tail_services':sum(s['tail_jump_bit15'] for r in summary for s in r.get('inline_services',[])),
  'no_Windows_or_ISO_writes':True,'no_dynamic_frequency_or_new_binary_admission':True}
 (N/'core-LE-summary.json').write_text(json.dumps(totals,indent=2),encoding='utf-8')
 print(json.dumps(totals),flush=True)
if __name__=='__main__':main()
