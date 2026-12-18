"""Resolve only finite dataflow-proven indirect edges; keep opaque ones open."""
from pathlib import Path
import sys,json,collections,hashlib,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';D=O/'pe-resolved';D.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
C=capstone.x86;MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
parents=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];alias={p:p for p in parents}
for p in parents:alias[p[1:]]=p
for p,low,high in[('eax','al','ah'),('ebx','bl','bh'),('ecx','cl','ch'),('edx','dl','dh')]:alias[low]=alias[high]=p
def audit(report):
 raw=Path(report['source']).read_bytes();pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase;image=pe.get_memory_mapped_image();execs=[s for s in pe.sections if s.Characteristics&0x20000000];valid=lambda a:any(s.VirtualAddress<=a<s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData)for s in execs)
 imports={imp.address-base:{'dll':entry.dll.decode(),'name':imp.name.decode()if imp.name else'#'+str(imp.ordinal)}for entry in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[])for imp in entry.imports};roots=set(map(int,report['entry_roots']));seen={};pred=collections.defaultdict(list);todo=list(roots)
 while todo:
  a=todo.pop()
  if not valid(a)or a in seen:continue
  i=next(MD.disasm(image[a:a+15],a),None)
  if not i:continue
  seen[a]=i
  if i.group(capstone.CS_GRP_RET)or i.mnemonic in['iret','iretd','hlt','int3','ud2']:continue
  control=i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_JUMP)
  if control and i.operands and i.operands[0].type==C.X86_OP_IMM:
   t=i.operands[0].imm
   if valid(t):todo.append(t)
   if i.group(capstone.CS_GRP_JUMP):pred[t].append(a)
  if i.mnemonic not in['jmp','ljmp']:
   t=a+i.size;todo.append(t);pred[t].append(a)
 def ro(a,n):
  s=pe.get_section_by_rva(a);return bool(s and not s.Characteristics&0x80000000 and s.VirtualAddress<=a and a+n<=s.VirtualAddress+s.Misc_VirtualSize and a+n<=len(image))
 cache={};proofs=[]
 def combine(values):
  if not values or any(v is None for v in values):return None
  out=set().union(*values);return out if len(out)<=512 else None
 def operand(i,op,trail,epoch=0):
  if op.type==C.X86_OP_IMM:return {op.imm&0xffffffff}
  if op.type==C.X86_OP_REG:return value(i.address,i.reg_name(op.reg),trail,epoch)
  if op.type!=C.X86_OP_MEM:return None
  m=op.mem
  if i.reg_name(m.segment)in['fs','gs']:return None
  vals={m.disp&0xffffffff}
  for reg,scale in[(m.base,1),(m.index,m.scale)]:
   if not reg:continue
   v=value(i.address,i.reg_name(reg),trail,epoch)
   if v is None or any(not isinstance(x,int)for x in v):return None
   vals={((a+b*scale)&0xffffffff)for a in vals for b in v}
   if len(vals)>512:return None
  result=set()
  for address in vals:
   cell=address-base
   if cell in imports and op.size==4:result.add(('IAT',cell));continue
   if not ro(cell,op.size):return None
   result.add(int.from_bytes(image[cell:cell+op.size],'little'))
  return result
 def value(at,reg,trail=(),epoch=0):
  if reg not in alias:return None
  root=alias[reg];key=(at,reg)
  if key in cache:return cache[key]
  previous=[e for k,e in trail if k==key]
  if previous:return set()if previous[-1]==epoch else None
  if len(trail)>80 or at in roots:return None
  results=[]
  for p in pred.get(at,[]):
   i=seen[p];m=i.mnemonic;ops=i.operands
   if m in['ja','jae']and p not in roots and at==p+i.size and len(pred.get(p,[]))==1:
    prev=seen[pred[p][0]]
    if prev.mnemonic=='cmp'and len(prev.operands)==2 and prev.operands[0].type==C.X86_OP_REG and prev.operands[1].type==C.X86_OP_IMM and prev.reg_name(prev.operands[0].reg)==reg and prev.operands[0].size==4:
     bound=prev.operands[1].imm-(1 if m=='jae'else 0)
     if 0<=bound<=255:results.append(set(range(bound+1)));proofs.append({'at':at,'register':reg,'reason':'unsigned CMP/JA(E) fallthrough bound','range':[0,bound]});continue
   if i.group(capstone.CS_GRP_CALL)and root in['eax','ecx','edx']:
    results.append(None);continue
   written={alias.get(i.reg_name(r),i.reg_name(r))for r in i.regs_access()[1]}
   if root not in written:results.append(value(p,reg,trail+((key,epoch),),epoch));continue
   dst=i.reg_name(ops[0].reg)if ops and ops[0].type==C.X86_OP_REG else None
   if dst!=reg or ops[0].size!=4:results.append(None);continue
   if m=='mov'and len(ops)==2:results.append(operand(i,ops[1],trail+((key,epoch),),epoch+1));continue
   if m in['movzx','movsx']and len(ops)==2:
    v=operand(i,ops[1],trail+((key,epoch),),epoch+1)
    if v is not None and all(isinstance(x,int)for x in v):
     if m=='movsx':v={((x-(1<<(ops[1].size*8)))if x&(1<<(ops[1].size*8-1))else x)&0xffffffff for x in v}
     results.append(v);continue
   if m in['xor','sub']and len(ops)==2 and ops[1].type==C.X86_OP_REG and ops[0].reg==ops[1].reg:results.append({0});continue
   if m in['and','add','sub','shl','shr']and len(ops)==2 and ops[1].type==C.X86_OP_IMM:
    k=ops[1].imm;v=value(p,reg,trail+((key,epoch),),epoch+1)
    if m=='and'and v is None and 0<=k<=255:results.append({x for x in range(k+1)if x&~k==0});continue
    if v is not None and all(isinstance(x,int)for x in v):
     results.append({((x&k)if m=='and'else(x+k)if m=='add'else(x-k)if m=='sub'else(x<<(k&31))if m=='shl'else(x>>(k&31)))&0xffffffff for x in v});continue
   results.append(None)
  result=combine(results)
  if result or result is None:cache[key]=result
  return result
 edges=[]
 for old in report['indirect_transfers']:
  a=old['at'];i=seen.get(a)
  if old['kind']=='import IAT':edges.append({**old,'closed':True,'resolution':'Declared import ABI'});continue
  if not i:edges.append({**old,'closed':False});continue
  targets=operand(i,i.operands[0],())if i.operands else None
  if not targets:edges.append({**old,'closed':False,'resolution':'Finite all-predecessor value proof unavailable'});continue
  inside=[];outside=[];bad=[]
  for t in targets:
   if isinstance(t,tuple):outside.append(imports[t[1]])
   elif valid(t-base):inside.append(t-base)
   else:bad.append(t)
  closed=not bad and all(t in seen for t in inside)
  edges.append({**old,'closed':closed,'resolution':'All-predecessor finite register/table values with readonly table accesses and unsigned index guards','internal_targets':sorted(inside),'imports':outside,'unproved_values':bad,'all_internal_targets_decoded':all(t in seen for t in inside)})
 unknown=[e for e in edges if not e['closed']];sites=[]
 for s in report['sites']:
  interior=[e['at']for e in edges for t in e.get('internal_targets',[])if s['address']<t<s['end']]
  okay=not unknown and s['entry_reachability_confirmed']and not s['known_interior_direct_entries']and not s['interior_roots']and not s['interior_literal_references']and not s['fixup_overlap']and not interior
  sites.append({**s,'new_indirect_interior_entries':interior,'all_entry_precondition_proved':okay,'decision':'approved-closed-indirect-graph'if okay else'pending-or-rejected'})
 return {'resolver_revision':3,'sha256':report['sha256'],'source':report['source'],'aliases':report['aliases'],'sites':sites,'indirect_edges':edges,'unresolved_count':len(unknown),'range_proof_steps':proofs,'scope':'Only finite readonly-table/import/register proofs are closed; opaque callbacks and computed control flow remain open. Ordinary calling convention preserves EBX/ESI/EDI/EBP across calls; volatile registers are killed. Declared Win32 import ABI uses flat DS/ES/SS; explicit FS/GS table accesses are excluded. Cycles are ignored only along register-preserving edges; any transforming cycle remains unknown.'}
def main():
 files=list((O/'pe-entries').glob('*.json'));priority=['tpro.sys','rtl8129.sys','netflx3.sys','ibmeimp.sys','smc8020m.sys','olesvr32.dll','wmsdmod.dll'];files.sort(key=lambda p:not any(n in p.read_text()for n in priority));reports=[]
 for p in files:
  if(D/p.name).exists():
   saved=json.loads((D/p.name).read_text())
   if saved.get('resolver_revision')==3:reports.append(saved);continue
  r=json.loads(p.read_text())
  if r.get('analysis_revision')!=2:continue
  try:result=audit(r)
  except Exception as e:result={'sha256':r['sha256'],'source':r['source'],'error':repr(e),'sites':[]}
  (D/p.name).write_text(json.dumps(result,indent=2));reports.append(result)
  approved=[s for s in result['sites']if s['all_entry_precondition_proved']]
  if approved:print('CLOSED',[(a['system'],a['name'])for a in result['aliases']],[s['address']for s in approved],flush=True)
 summary={'modules':len(reports),'errors':sum('error'in r for r in reports),'approved':[{'sha256':r['sha256'],'aliases':r['aliases'],'sites':[s for s in r['sites']if s['all_entry_precondition_proved']]}for r in reports if any(s['all_entry_precondition_proved']for s in r['sites'])]};(O/'PE-resolved-summary.json').write_text(json.dumps(summary,indent=2));print('Finite indirect pass modules',len(reports),'closed',len(summary['approved']),flush=True)
if __name__=='__main__':main()
