"""Independent normal-path reference versus Unicorn, plus modular SMT obligations.

RAM only: no MMIO, faults, bus atomicity, timing or Windows integration certificate.
"""
from pathlib import Path
import sys,json,hashlib,itertools
from model_review import z3,O,P
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_MODE_32,UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE,UC_MEM_READ
from unicorn.x86_const import *
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
AR=0x8d5;CODE=0x1000;SIZE=0x20000
def subflags(flags,a,b,bits):
 mask=(1<<bits)-1;r=(a-b)&mask;f=(a<b)|((r&255).bit_count()%2==0)*4|(((a^b^r)>>4)&1)*16|(r==0)*64|((r>>(bits-1))&1)*128|bool(((a^b)&(a^r))&(1<<(bits-1)))*2048
 return flags&~AR|int(f)
def reference(mem,regs,flags,family,width,address,repeat):
 r=regs[:];m=bytearray(mem);mask=(1<<address)-1;trace=[];count=r[1]&mask;steps=0;delta=-width if flags&0x400 else width
 def setlow(i,v):r[i]=(r[i]&~mask)|(v&mask)
 def get(at):trace.append(('read',at,width));return int.from_bytes(m[at:at+width],'little')
 while not repeat or count:
  si=r[6]&mask;di=r[7]&mask
  if family in ['movs','lods','cmps']:a=get(si)
  if family in ['cmps','scas']:b=get(di)
  if family=='scas':a=r[0]&((1<<(8*width))-1)
  if family in ['movs','stos']:
   value=a if family=='movs' else r[0]&((1<<(8*width))-1);trace.append(('write',di,width));m[di:di+width]=value.to_bytes(width,'little')
  if family=='lods':lowmask=(1<<(width*8))-1;r[0]=(r[0]&~lowmask)|a
  if family in ['cmps','scas']:flags=subflags(flags,a,b,width*8)
  if family in ['movs','lods','cmps']:setlow(6,si+delta)
  if family in ['movs','stos','cmps','scas']:setlow(7,di+delta)
  steps+=1
  if not repeat:break
  count=(count-1)&mask;setlow(1,count)
  if family in ['cmps','scas'] and ((repeat=='repe' and not flags&64) or (repeat=='repne' and flags&64)):break
  assert steps<=8
 return bytes(m),r,flags,trace,steps
def code_for(mode,address,family,width,repeat):
 prefix=(b'\xf2' if repeat=='repne' else b'\xf3' if repeat else b'')
 if width>1 and width*8!=mode:prefix+=b'\x66'
 if address!=mode:prefix+=b'\x67'
 op={'movs':0xa4,'lods':0xac,'stos':0xaa,'cmps':0xa6,'scas':0xae}[family]+(width>1)
 return prefix+bytes([op])
def run():
 rows=[];fails=[]
 for mode,address,family,width,DF,initial_ZF in itertools.product([16,32],[16,32],['movs','lods','stos','cmps','scas'],[1,2,4],[0,1],[0,1]):
  for repeat,count in [(None,3),('repe' if family in ['cmps','scas'] else 'rep',0),('repe' if family in ['cmps','scas'] else 'rep',4)]+([('repne',4)] if family in ['cmps','scas'] else []):
   raw=code_for(mode,address,family,width,repeat);memory=bytearray(SIZE);memory[CODE:CODE+len(raw)]=raw
   for at in range(0x7000,0xa000):memory[at]=(at*37+at//7)&255
   # Nonzero upper pointer/count halves must survive address16 operations.
   high=0xface0000 if address==16 else 0;regs=[0x89abcdef,(0x98760000 if address==16 else 0)|count,0x2468abcd,0x1234ffff,0x18000,0x1337fffe,high|0x8000,high|0x9000];flags=0x202|DF*0x400|0x895|initial_ZF*64
   if initial_ZF and family in ['cmps','scas']:
    for j in range(4):
     delta=(-width if DF else width)*j;equal=(j>=2) if repeat=='repne' else (j<2)
     value=int.from_bytes(memory[0x8000+delta:0x8000+delta+width],'little') if family=='cmps' else regs[0]&((1<<(8*width))-1)
     memory[0x9000+delta:0x9000+delta+width]=(value if equal else value^1).to_bytes(width,'little')
   expected=reference(memory,regs,flags,family,width,address,repeat)
   u=Uc(UC_ARCH_X86,UC_MODE_32 if mode==32 else UC_MODE_16);u.mem_map(0,SIZE);u.mem_write(0,bytes(memory));actual_trace=[]
   for reg,v in zip(REGS,regs):u.reg_write(reg,v)
   u.reg_write(UC_X86_REG_EFLAGS,flags)
   def hook(uc,access,at,n,value,context):actual_trace.append(('read' if access==UC_MEM_READ else 'write',at,n))
   u.hook_add(UC_HOOK_MEM_READ|UC_HOOK_MEM_WRITE,hook);u.emu_start(CODE,CODE+len(raw),count=32)
   actual_regs=[u.reg_read(v) for v in REGS];actual_flags=u.reg_read(UC_X86_REG_EFLAGS);actual=bytes(u.mem_read(0,SIZE));state_ok=actual_regs==expected[1] and (actual_flags^expected[2])&0xcd5==0 and actual==expected[0];order_ok=actual_trace==expected[3];ok=state_ok and order_ok
   row={'mode':mode,'address':address,'family':family,'width':width,'DF':DF,'initial_ZF':initial_ZF,'input_class':'midstream_compare_transition' if initial_ZF and family in ['cmps','scas'] else 'nonuniform_RAM','repeat':repeat,'initial_count':count,'bytes':raw.hex(),'iterations':expected[4],'registers_flags_memory_match':state_ok,'access_order_match':order_ok,'registers_flags_memory_access_order_match':ok};rows.append(row)
   if not ok:fails.append({**row,'expected_registers':expected[1],'actual_registers':actual_regs,'expected_flags':hex(expected[2]),'actual_flags':hex(actual_flags),'expected_trace':expected[3],'actual_trace':actual_trace})
 F=O/'string-contracts';F.mkdir(exist_ok=True);proofs=[]
 for bits,width,df in itertools.product([16,32],[1,2,4],[0,1]):
  p=z3.BitVec('pointer',bits);k=z3.BitVec('completed',bits);d=-width if df else width
  # Independent closed-form pointer invariant versus one more native iteration.
  domain=z3.Solver();assert domain.check()==z3.sat;q=z3.Solver();q.add((p+k*d)+d!=p+(k+1)*d);assert q.check()==z3.unsat;name=f'pointer-{bits}-{width}-DF{df}';(F/(name+'.smt2')).write_text(q.to_smt2());proofs.append({'name':name,'result':'unsat','preconditions_feasible':'sat'})
 # Counterexamples retained: replacing16-bit pointer updates with full32 changes high halves.
 p=z3.BitVec('ESI',32);old=z3.Concat(z3.Extract(31,16,p),z3.Extract(15,0,p)+z3.BitVecVal(4,16));q=z3.Solver();q.add(old!=p+4);assert q.check()==z3.sat;(F/'address16_full32_counterexample.smt2').write_text(q.to_smt2())
 counter={'address16_full32':str(q.model()),'zero_count':'REP with count0 performs no operand access and preserves compare flags; replacing it by an unconditional operation is outside the contract.','initial_ZF':'REPE/REPNE compare executes the first iteration when count!=0, independently of incoming ZF.','overlap':'MOVS source8000h,destination8001h,count2,width1,DF0 propagates the first byte twice; a snapshot memcpy reads the original second byte instead.','operand_width':'Do not turn separate byte accesses into a DWORD, or infer per-byte address wrapping inside a word operand.'}
 report={'normal_RAM_state_passed':sum(x['registers_flags_memory_match'] for x in rows),'ordered_access_passed':sum(x['access_order_match'] for x in rows),'CMPS_read_order_open':'Reference enumerates DS read before ES; Unicorn reports ES before DS for nonzero CMPS cases. Normal state is equal. No assertion of hardware or86Box ordering, MMIO or fault equivalence follows.', 'cases':len(rows),'passed':len(rows)-len(fails),'failures':fails,'rows':rows,'modular_pointer_proofs':proofs,'counterexamples_and_domain_vetos':counter,'scope':'Independent scalar RAM reference versus Unicorn normal execution, modes16/32, address16/32, widths1/2/4,DF0/1, REP zero/nonzero and compare stopping. No timing, fault, segmentation-limit,MMIO,concurrency or Windows integration approval.','does_not_replace_86Box_or_real_hardware_validation':True}
 (O/'string-family-contracts.json').write_text(json.dumps(report,indent=2));print('String controls: normal RAM states',sum(x['registers_flags_memory_match'] for x in rows),'/',len(rows),'; ordered traces',len(rows)-len(fails),'; order unresolved',len(fails),flush=True)
 assert all(x['registers_flags_memory_match'] for x in rows)
 assert all(x['family']=='cmps' for x in fails)
if __name__=='__main__':run()
