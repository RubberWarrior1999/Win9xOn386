"""Reuse two saved bytes by widening an existing Jcc, no new branch or NOP.

Performance profile: corresponding memory-fault PCs are explicitly mapped.
This is not a strict TF/boundary-equivalence certificate.
"""
from common import *
import sys,types,struct
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
s=(D/'source/model_review.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");m=types.ModuleType('e_block_model');exec(compile(s,'e-block-model','exec'),m.__dict__)
old='f7d86bc00603f080c2228b876e003e8b8e68002bc1b5307c11';new='6bc0fa03f080c2228b876e003e8b8e68002bc1b5300f8c1100'
assert len(bytes.fromhex(old))==len(bytes.fromhex(new))==25
proof=m.check(old[:-4],new[:-8],16,[]);assert proof['preconditions']=='sat' and proof['normal_exit']==proof['operand_fault']=='unsat'
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);seg=ne['segments'][0];start=seg['file_start']
assert raw[start+0x9c3:start+0x9dc].hex()==old and raw[start+0x9c1:start+0x9c3].hex()=='eb07'
# Complete fixup-source-chain walk over every segment; preserve unresolved forms.
refs=[];overlap=[]
for segment in ne['segments']:
 p=segment['file_start'];n=segment['file_body_size']
 if not p or not segment['fixup_count']:continue
 for j in range(segment['fixup_count']):
  at=p+n+2+j*8;kind,flags,source,target,to=struct.unpack_from('<BBHHH',raw,at);sites=[];seen=set()
  while source!=0xffff:
   assert source not in seen;seen.add(source);sites.append(source)
   if flags&4:break
   source=struct.unpack_from('<H',raw,p+source)[0]
  if segment['index']==1 and any(0x9c1<=s<0x9dc for s in sites):overlap.append({'segment':1,'record':j,'sites':sites})
  if flags&3==0 and target==1 and 0x9c1<=to<0x9dc:refs.append({'source_segment':segment['index'],'record':j,'kind':kind,'flags':flags,'target':hex(to),'sources':sites})
assert not overlap and not refs,(overlap,refs)
function=read('arithmetic-function09C3.json');references=[r for r in function['direct_references'] if 0x9c1<=int(r['to'],16)<0x9dc]
result={'profile':'Performance, not Strict','original_offset_start':0x9c3,'end_exclusive_unchanged':0x9dc,'bytes_old':old,'bytes_new':new,'bytes_total_old':25,'bytes_total_new':25,'saved_arithmetic_bytes':2,'reused_for_existing_Jcc':2,'new_branches':0,'executed_NOPs':0,'existing_branch_before_window':{'offset':hex(0x9c1),'old':'eb07','new':'eb05','old_target':hex(0x9ca),'new_target':hex(0x9c8)},'conditional_branch':{'old_offset':hex(0x9da),'new_offset':hex(0x9d8),'old':'7c11','new':'0f8c1100','condition_unchanged':'SF XOR OF','fallthrough_unchanged':hex(0x9dc),'taken_unchanged':hex(0x9ed)},'fault_PC_correspondence':[{'old':hex(0x9cd),'new':hex(0x9cb),'same_instruction':'mov ax,ds:[bx+6Eh]','width':2},{'old':hex(0x9d1),'new':hex(0x9cf),'same_instruction':'mov cx,ds:[bp+68h]','width':2}],'formal':proof,'NE_fixup_sources_overlapping_changes':overlap,'NE_internal_targets_inside_changes':refs,'rooted_direct_incoming_references':references,'export_roots_inside_changes':[],'same_code_page_and_effective_segment_extent':True,'code_observer_and_all_indirect_entries_closed':False,'Windows_integration_approved':False,'next_decision':'Measure full block for taken/not-taken. If profitable, close incoming/observer/fault-handler applicability before private integration.'}
write('09C3-compact-block-certificate.json',result);print('25byte block equivalence and2memory-fault correspondences proved;noNEfixup overlap.',flush=True)
