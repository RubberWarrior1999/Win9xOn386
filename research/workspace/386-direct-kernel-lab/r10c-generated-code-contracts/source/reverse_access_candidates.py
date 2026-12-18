"""Expose pointer-bias candidates and reject unsafe byte-load widening at video bank boundaries."""
from pathlib import Path
import json,gzip,sys,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3
F=O/'proofs';x=[z3.BitVec('byte_'+str(j),8) for j in range(4)];eax=z3.BitVec('old_EAX',32)
al1=z3.Concat(z3.Extract(31,8,eax),x[2]);ah1=z3.Concat(z3.Extract(31,16,al1),x[3],z3.Extract(7,0,al1));shifted=ah1<<16;al2=z3.Concat(z3.Extract(31,8,shifted),x[0]);old=z3.Concat(z3.Extract(31,16,al2),x[1],z3.Extract(7,0,al2));wide=z3.Concat(*x[::-1])
q=z3.Solver();q.add(old!=wide);assert q.check()==z3.unsat;(F/'reverse-byte-assembly-value-only.smt2').write_text(q.to_smt2())
case=O/'windows/original-am386';objects=json.loads((case/'generated-objects.json').read_text())['objects'];sys.path.insert(0,str(B/'source'));from graphics_template_inventory import decode_graph,C
reverse=[]
for b in objects:
    if not b['first_entry'][7]&0x400:continue
    raw=(case/'objects'/f"object-{b['index']:04}.bin").read_bytes();graph,scope=decode_graph(raw,C.CS_MODE_32,0,[b['entry']]);ins=list(sorted(graph.values(),key=lambda i:i.address));stores=[]
    for j,i in enumerate(ins[:-1]):
        n=ins[j+1]
        if i.mnemonic=='mov' and i.op_str=='dword ptr es:[edi - 3], eax' and n.mnemonic=='sub' and n.op_str=='edi, 4':stores.append({'offset':i.address,'old_bytes':(i.bytes+n.bytes).hex(),'pointer_bias_needed':-3,'DF':1,'candidate':'LEA EDI,[EDI-3] once at entry; update all EDI-relative references; STOSD in loop; restore EDI with LEA at exit.','approval':'Deferred: requires whole-CFG live-register relation, first-entry versus loop-entry remapping, and exception-handler compatibility; do not substitute STOSD in place.'})
    reverse.append({'object':b['index'],'phase':b['phase'],'entry':b['entry'],'biased_store_sites':stores,'code_listing':[{'offset':i.address,'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in ins]})
result={'DF1_generated_objects':len(reverse),'objects_with_biased_store_candidates':sum(bool(r['biased_store_sites']) for r in reverse),'biased_store_sites':sum(len(r['biased_store_sites']) for r in reverse),'byte_assembly_value_equivalence_Z3':'unsat','byte_load_widening_approval':False,'bank_boundary_counterexample':{'ESI':65536,'original_byte_read_order':[65535,65536,65533,65534],'proposed_dword_read_start':65533,'dword_spans_distinct_64K_banks':True,'why_not_equivalent':'Original byte reads can switch banks individually. A dword spanning two mutually exclusive banks can repeatedly fault; access width/order also differ for MMIO.'},'pointer_bias_does_not_authorize_unaligned_load_widening':True,'per_operation_DF_selector_or_CLD_added':False,'Windows_or_ISO_changed':False,'rows':reverse}
(O/'reverse-direction-candidates.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print({k:v for k,v in result.items() if k!='rows'},flush=True)
