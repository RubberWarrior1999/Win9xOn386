"""Search the NT4-inspired same-boundary MOVZX technique in Win9x only."""
from bswap_checkpoints import *
import re
PATTERN=re.compile(rb'[\x31\x33\x29\x2b][\xc0\xc9\xd2\xdb\xe4\xed\xf6\xff]\x66[\x89\x8b][\xc0-\xff]')
DEST=OUT/'movzx-boundaries';DEST.mkdir(exist_ok=True)
def main():
 counts=collections.Counter();reports=[];started=time.monotonic()
 for number,(sha,aliases)in enumerate(reader.groups.items(),1):
  data=Path(aliases[0]['path']).read_bytes();counts['source_modules']+=1
  if not PATTERN.search(data):continue
  assert hashlib.sha256(data).hexdigest()==sha;sites=[]
  for block in reader.blocks(aliases[0],data):
   if block['mode']!=32:continue
   matches=list(PATTERN.finditer(block['buffer']))
   if not matches:continue
   incoming=set();linear_boundaries=set()
   for a,size,m,op in reader.mds[32].disasm_lite(block['buffer'],block['base']):
    linear_boundaries.add(a)
    if m.startswith(('j','loop'))or m in['call','lcall']:
     try:incoming.add(int(op,0))
     except ValueError:pass
   for match in matches:
    raw=match.group();a=block['base']+match.start();seq=list(reader.details[32].disasm(raw,a))
    if len(seq)!=2 or seq[0].size!=2 or seq[1].size!=3:continue
    z,m=seq
    if z.mnemonic not in['xor','sub']or m.mnemonic!='mov':continue
    d=z.reg_name(z.operands[0].reg);d2=m.reg_name(m.operands[0].reg);s=m.reg_name(m.operands[1].reg)
    if d not in reader.aliases or d2 not in reader.aliases or s not in reader.aliases:continue
    if z.operands[0].size!=4 or z.operands[1].size!=4 or z.operands[0].reg!=z.operands[1].reg:continue
    if m.operands[0].size!=2 or m.operands[1].size!=2 or reader.aliases[d2][0]!=d:continue
    # Exact opcode replacement: 66 89 /r encodes reverse ModR/M roles.
    modrm=raw[4]
    if raw[3]==0x89:modrm=0xc0|((modrm&7)<<3)|((modrm>>3)&7)
    newraw=raw[:2]+bytes([0x0f,0xb7,modrm]);decoded=list(reader.details[32].disasm(newraw,a));assert len(decoded)==2 and decoded[1].mnemonic=='movzx'and decoded[1].op_str==d+', '+s
    # The complete two-instruction window is symbolically checked for GPRs.
    old=State();new=State()
    for i in seq:old.step(i)
    for i in decoded:new.step(i)
    solver=z3.Solver();solver.add(z3.Or(*[old.regs[r]!=new.regs[r]for r in REGS]));assert solver.check()==z3.unsat;query=solver.to_smt2();h=hashlib.sha256(query.encode()).hexdigest();(OUT/'proofs'/(h+'.smt2')).write_text(query)
    interior=sorted(t for t in incoming if a<t<a+5);overlap=any(t in block['covered']for t in range(a,a+5));follow=list(reader.details[32].disasm(block['buffer'][match.end():match.end()+16],a+5));third=rec(follow[0])if follow else None
    sites.append({'block':block['label'],'address':a,'end':a+5,'original_bytes':raw.hex(),'replacement_bytes':newraw.hex(),'original_instructions':'; '.join(i.mnemonic+' '+i.op_str for i in seq),'replacement_instructions':'; '.join(i.mnemonic+' '+i.op_str for i in decoded),'unchanged_next_instruction':third,'original_instruction_boundaries':[a,a+2,a+5],'new_instruction_boundaries':[a,a+2,a+5],'data_query':{'result':'unsat','query_sha256':h},'flag_proof':'The first zeroing instruction is byte-identical. MOV r16,r16 and MOVZX r32,r16 both preserve all EFLAGS, including the actual undefined AF value left by the identical XOR. No new flag producer or mask is introduced.','invariant':'Destination upper 16 bits are zero after the identical preceding XOR/SUB. The MOVZX source is the same low-16 register slice.','strong_boundary':block['strong']is not None and a in block['strong'],'linear_boundary':a in linear_boundaries,'known_interior_entries':interior,'fixup_overlap':overlap,'same_byte_length':True,'same_memory_accesses':'Both changed instructions are register-only; same fetch length, same start/end EIP. Segments/stack unchanged apart from any explicit identical-value destination register.','transparent_debug_and_fetch_contexts':'Pointwise identical at all original instruction boundaries under the entry invariant and transparent resume. Does not support debugger/handler edits that invalidate the upper-zero invariant.','binary_change_applied':False,'integration_status':'blocked_known_entry_or_fixup'if interior or overlap else'candidate_needs_complete_entry_invariant_CPU_selection_and_timing','timing_status':'No speed claim; MOV r16,r16 and MOVZX have different documented execution and prefix/decode costs; 86Box measurement required.'})
   
  if sites:
   report={'sha256':sha,'source':aliases[0]['path'],'aliases':aliases,'sites':sites};(DEST/(sha+'.json')).write_text(json.dumps(report,indent=2));reports.append(report)
   counts['candidate_windows']+=len(sites);counts['strong_boundaries']+=sum(s['strong_boundary']for s in sites);counts['known_entry_or_fixup_blocked']+=sum(bool(s['known_interior_entries'])or s['fixup_overlap']for s in sites)
  if number%250==0:print('MOVZX source modules',number,'sites',counts['candidate_windows'],'seconds',round(time.monotonic()-started),flush=True)
 summary={'counts':dict(counts),'method':'Keep the zeroing instruction and replace a three-byte operand-size-prefixed MOV r16,r16 with three-byte MOVZX r32,r16. Any third instruction is retained byte-for-byte at its original address.','native_486_paths_changed':False,'binary_changes_applied':0,'same_boundaries_alone_not_sufficient':True,'limitations':['Only adjacent XOR/SUB-full-register-zero + register MOV16, in USE32 code. Not an exhaustive nonadjacent constant-propagation pass or a memory-source MOVZX audit.','Source strong/linear boundary evidence is separated; raw matches can be data.','All incoming edges must establish upper-zero invariant; indirect/shared entries remain pending.','Transparent fault/debug resume only. Arbitrary debugger/handler edits to the saved registers can invalidate the invariant.','No NT4 binary or output is changed, and NT4 timing is not claimed as Win9x timing.','No 386/486 speedup or Windows integration is asserted.']};(OUT/'movzx-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
