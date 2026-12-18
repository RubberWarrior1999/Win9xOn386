"""Region-specific admission ledger. Never promote a negative scan to proof."""
from pathlib import Path
import sys,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);roots=ne_roots(raw,ne)
seg=ne['segments'][0];body=raw[seg['file_start']:seg['file_start']+seg['file_body_size']]
rs=set(roots.get(1,[]))|{0xa13,0xa2c,0xa54,0xa70,0xa9e,0xabe,0xaf1,0xb10}
g,scope=decode_graph(body,CAP.CS_MODE_16,0,rs)
csreads=[];slotrefs=[];copies=[]
for pc,i in sorted(g.items()):
 row={'offset':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}
 if any(o.type==CAP.x86.X86_OP_MEM and o.mem.segment==CAP.x86.X86_REG_CS for o in i.operands):csreads.append(row)
 if any(o.type==CAP.x86.X86_OP_MEM and o.mem.base==0 and o.mem.index==0 and o.mem.disp in[0x57,0x59,0x5d] for o in i.operands):slotrefs.append(row)
 if i.mnemonic.startswith(('rep movs','movs')):copies.append(row)
runtime=read('windows/fe-r10e-A0/window-observer-windows.json');stats=read('windows/fe-r10e-A0/window-observer-stats.json')
observed=[]
for r in runtime:
 b=r['before'];dsbase,dslen=b[13],b[14];bx,bp=b[25]&65535,b[27]&65535
 ea1,ea2=(bx+0x6e)&65535,(bp+0x68)&65535
 observed.append({'step':r['step'],'path':r['path'],'exit':hex(r['exit']),'DS':hex(b[12]),'DSbase':hex(dsbase),'DSlimit':dslen,'BX':bx,'BP':bp,'EA_words':[hex(ea1),hex(ea2)],'within_DSlimit':ea1+1<=dslen and ea2+1<=dslen,'same_DS_4K_page':((dsbase+ea1)>>12)==((dsbase+ea2+1)>>12),'same_CS_fetch_page':((b[1]+0x9a7)>>12)==((b[1]+0x9ed+3)>>12),'CSextent_sufficient':b[2]>=0x9f0})
assert all(r['within_DSlimit']and r['same_DS_4K_page']and r['same_CS_fetch_page']and r['CSextent_sufficient']for r in observed)
out={'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'candidate':'DIBENG1:09C1..09DB','module_layout_unchanged':True,'existing_proofs_reused_not_rerun':['09C3-compact-block-certificate.json','09C3-block-entry-audit.json','09C3-cursor-dispatch-provenance.json','09C3-resolved-dispatch-CFG.json'],'rooted_scope':scope,'literal_CS_reads':csreads,'dispatch_absolute_references':slotrefs,'rooted_segment1_string_copies':copies,
 'copy_consumer_specific_findings':[
 {'pc':'0x6e6','source':'ES:SI','provenance':'LES SI,[BX+78h] at692; cursor backing surface','scope':'Not a CS source syntactically; external selector alias/lifetime contract still required'},
 {'pc':'0x932','source':'FS:ESI','provenance':'Cursor/surface pointer; no CS override','scope':'Does not close every alias globally'},
 {'pc':'0xd4b','source':'FS:SI','provenance':'Cursor mask bitmap selected atcaller; CS:D09 lookup atD36 is a different read','scope':'Bitmap-selector origin must be bounded before excluding every alias'},
 {'pc':'0xd36','source':'CS:[BX+D09h]','provenance':'MOV BL,BH;XOR BH,BH atD1B,D1D;SHR BX,1 atD34','all_register_inputs_bound':'BX in0..127 after shift; CS readD09..D89 inclusive; cannot read09C1..09DB','closed_region_exclusion':True}],
 'positive_entry_relation':{'retarget':'09C1 EB07→EB05','old_suffix':'09CA..09DB','new_suffix':'09C8..09DB','identical_common_instructions_except_JL_width':True,'same_JL_condition_and_two_successor_PCs':True,'operand_fault_PC_map':{'09CD':'09CB','09D1':'09CF'},'no_new_stack_or_memory_access':True},
 'runtime_scope':{'case':'fe-r10e-A0','window_count':len(runtime),'negative':sum(r['path']==1 for r in runtime),'skip_multiply':sum(r['path']==2 for r in runtime),'stats':stats,'guards_hold_for_all_observed_windows':True,'records':observed,'not_a_universal_recovery_or_indirect_entry_certificate':True},
 'correction_to_historical_certificate':{'field':'same_code_page_and_effective_segment_extent','historical_true_was_unqualified':True,'replacement':'Established for105observed FE windows from captured cached CS descriptor/base. Loader-wide invariance not proved.'},
 'mandatory_remaining':[
 'Exclude all legal code aliases/read-copy consumers overlapping the modified region, beyond rooted syntactic CS scans',
 'Close dispatch-slot value provenance through legal aliases and callbacks, not just direct stores',
 'Establish Windows fault-handler applicability for relocated fault PCs; zero observed window faults cannot prove this',
 'Verify A/A model costs and, only after admission, A/B Windows results'],
 'admission':'NOT_ADMITTED','Windows_module_optimizations_installed':0,'next_independent_work':'Me-specific loader observer binding and native Explorer/DirectX private trials can proceed without claiming DIBENG admitted'}
write('integration-round1/DIBENG-admission-obligations.json',out)
print('Region-specific CS-table exclusion closed;105runtime descriptor guards pass. Admission remains blocked by3explicit semantic contracts.',flush=True)
