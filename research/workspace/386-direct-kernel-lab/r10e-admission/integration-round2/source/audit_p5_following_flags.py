"""P5 shared template: forward flag liveness in retained rooted bodies only."""
from pathlib import Path
import sys,json,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import C as CAP,decode_graph
ALL=0x8d5
def testmask(m):
 if m in['loope','loopne','loopz','loopnz']:return 0x40
 if m in['adc','sbb','rcl','rcr','cmc']:return 1
 if m in['lahf','pushf','pushfd','iret','iretd']:return ALL
 if m=='into':return 0x800
 cc=m[1:]if m.startswith('j')else''
 return {'a':0x41,'ae':1,'b':1,'be':0x41,'c':1,'e':0x40,'z':0x40,'ne':0x40,'nz':0x40,'nc':1,'na':0x41,'nae':1,'nb':1,'nbe':0x41,'g':0x8c0,'ge':0x880,'l':0x880,'le':0x8c0,'ng':0x8c0,'nge':0x880,'nl':0x880,'nle':0x8c0,'o':0x800,'no':0x800,'s':0x80,'ns':0x80,'p':4,'np':4,'pe':4,'po':4,'loope':0x40,'loopne':0x40}.get(cc,0)
def readmask(i):
 result=testmask(i.mnemonic)
 for name,mask in [('CF',1),('PF',4),('AF',0x10),('ZF',0x40),('SF',0x80),('OF',0x800)]:
  if i.eflags&getattr(CAP.x86,'X86_EFLAGS_TEST_'+name,0):result|=mask
 return result
def kill(i):
 m=i.mnemonic
 if m in['add','sub','cmp','neg','adc','sbb','and','or','xor','test']:return ALL
 if m in['inc','dec']:return ALL&~1
 if m in['clc','stc']:return 1
 if m in['shl','sal','shr','sar','rol','ror']and len(i.operands)>1 and i.operands[1].type==CAP.x86.X86_OP_IMM:
  count=i.operands[1].imm&31
  if m in['rol','ror']:count%=8*i.operands[0].size
  if count:return (1|0x800)if m in['rol','ror']else ALL
 return 0
meta=json.loads((D/'windows/fe-A3/generated-objects.json').read_text())['objects'];uses=read('integration-round2/P5-all-observed-emitter-uses.json')['uses'];reader=DContent();cache={};out=[];seen=set()
try:
 for use in uses:
  for owner in use['owners']:
   key=(owner['object'],owner['offset'])
   if key in seen or not owner['copy_bytes_still_present']:continue
   seen.add(key);idx=owner['object'];at=int(owner['offset'],16)
   if idx not in cache:
    data=reader.get(idx);obj=next(o for o in meta if o['index']==idx);g,scope=decode_graph(data,CAP.CS_MODE_32,0,[obj['entry']]);cache[idx]=(g,scope)
   g,scope=cache[idx];todo=[(at+7,ALL)];visited=set();reads=[];escaped=[];faults=[];killed_paths=0
   while todo:
    pc,mask=todo.pop()
    if not mask:killed_paths+=1;continue
    if(pc,mask)in visited:continue
    visited.add((pc,mask));i=g.get(pc)
    if i is None:escaped.append({'PC':hex(pc),'mask':hex(mask),'reason':'not in recorded-root CFG'});continue
    used=mask&readmask(i)
    if used:reads.append({'PC':hex(pc),'mask':hex(used),'instruction':i.mnemonic+' '+i.op_str});continue
    if any(o.type==CAP.x86.X86_OP_MEM for o in i.operands)or i.group(CAP.CS_GRP_CALL)or i.group(CAP.CS_GRP_RET):faults.append({'PC':hex(pc),'live_difference':hex(mask),'instruction':i.mnemonic+' '+i.op_str})
    mask&=~kill(i)
    if not mask:killed_paths+=1;continue
    if i.group(CAP.CS_GRP_CALL)or i.group(CAP.CS_GRP_RET)or i.mnemonic in['ljmp','lcall','iret','iretd']:escaped.append({'PC':hex(pc),'mask':hex(mask),'reason':'uncomposed call/exit'});continue
    if i.group(CAP.CS_GRP_JUMP):
     if i.operands and i.operands[0].type==CAP.x86.X86_OP_IMM:todo.append((i.operands[0].imm,mask))
     else:escaped.append({'PC':hex(pc),'mask':hex(mask),'reason':'indirect transfer'})
    if i.mnemonic!='jmp':todo.append((pc+i.size,mask))
   out.append({'object':idx,'store_PC':hex(at),'reads_of_removed_ADD_flags':reads,'uncomposed_paths':escaped,'possible_memory_faults_before_flags_die':faults,'normal_flags_dead_in_scoped_CFG':not(reads or escaped),'memory_exception_contract_closed':not faults,'killed_paths':killed_paths,'scope':scope})
finally:reader.close()
write('integration-round2/P5-shared-template-flag-liveness.json',{'UTC':now(),'sites':out,'normal_scoped_pass':sum(r['normal_flags_dead_in_scoped_CFG']for r in out),'all_site_count':len(out),'fault_contexts_still_need_composition':sum(bool(r['possible_memory_faults_before_flags_die'])for r in out),'not_a_universal_generated_code_contract':True,'Windows_integration':False})
print('P5 shared uses',len(out),'normal flag pass',sum(r['normal_flags_dead_in_scoped_CFG']for r in out),'with memory contexts pending',sum(bool(r['possible_memory_faults_before_flags_die'])for r in out),flush=True)
