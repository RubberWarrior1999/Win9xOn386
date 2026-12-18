"""Conservative synchronous-exception gate; never writes an OS binary."""
from pathlib import Path
import sys,json,types,hashlib,collections,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';OLD=P/'r6';OUT=P/'r7-exception-audit'
sys.path[:0]=[str(R/'xp486-cpuid/tools/python')]
import capstone
C=capstone.x86
reader=types.ModuleType('reader')
exec((OLD/'source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
live=types.ModuleType('live');exec((OLD/'source/win9x-status-liveness.py').read_text(),live.__dict__)
FLAGS={'cf':1,'pf':2,'af':4,'zf':8,'sf':16,'of':32}
def rec(i):return {'address':i.address,'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str}
def hazard(i,profile=386):
 m=i.mnemonic
 if m=='lea':return None
 if any(o.type==C.X86_OP_MEM for o in i.operands):return 'operand-memory (#PF/#GP/#SS; possible volatile/MMIO)'
 if m.startswith(('push','pop','ins','outs','movs','stos','lods','scas','cmps'))or m in ['enter','leave','call','lcall','ret','retf','iret','iretd']:return 'implicit-memory/control/stack'
 if m in ['div','idiv','bound','aam','int','int3','into','ud2']:return 'explicit/arithmetic exception'
 if m in ['cli','sti','hlt','in','out','lgdt','lidt','lldt','ltr','clts','invlpg']:return 'privilege or unsupported instruction'
 if m=='bswap'and profile==386:return 'native BSWAP #UD on 386 (requires existing fallback)'
 if m=='mov'and any(i.reg_name(o.reg)not in reader.aliases for o in i.operands if o.type==C.X86_OP_REG):return 'segment/control/debug register access'
 safe=['mov','lea','movzx','movsx','xchg','not','neg','add','sub','adc','sbb','cmp','and','or','xor','test','inc','dec','imul','mul','shl','sal','shr','sar','rol','ror','rcl','rcr','shld','shrd','bt','bts','btr','btc','nop','clc','stc','cmc','lahf','sahf','cbw','cwde','cwd','cdq','cld','std']
 if m=='bswap'and profile>=486:return None
 if m.startswith(('j','loop','set')):return None
 if m not in safe:return 'unknown/unsupported instruction; possible #UD/#NM/#MF'
 return None
def tail_gate(block,end,mask,first):
 """Retain addresses, stop before any hazard/flag observer; never cross branch."""
 if not mask:return {'status':'equal_at_window_end','remaining_mask':0,'join':end,'trace':[]}
 current=mask;trace=[];buf=block['buffer'];base=block['base'];limit=min(len(buf),end-base+512)
 for i in reader.details[block['mode']].disasm(buf[end-base:limit],end):
  if len(trace)>=48:break
  # Present first code page and a valid unchanged code segment are explicit assumptions.
  if i.address//4096!=first//4096 or(i.address+i.size-1)//4096!=first//4096:
   return {'status':'fetch_page_before_flag_join','remaining_mask':current,'checkpoint':rec(i),'trace':trace}
  why=hazard(i)
  if why:return {'status':'fault_before_flag_join','remaining_mask':current,'checkpoint':rec(i),'reason':why,'trace':trace}
  read,kill,known=live.model(i.mnemonic,i.op_str)
  if read&current:return {'status':'flags_observed_before_join','remaining_mask':current,'checkpoint':rec(i),'observed_mask':read&current,'trace':trace}
  if not known:return {'status':'unknown_before_join','remaining_mask':current,'checkpoint':rec(i),'trace':trace}
  before=current;current&=~kill;trace.append({**rec(i),'mask_before':before,'mask_after':current})
  if not current:return {'status':'flags_join_before_synchronous_fault','remaining_mask':0,'join':i.address+i.size,'trace':trace}
  if i.mnemonic.startswith(('j','loop')):return {'status':'control_flow_before_join','remaining_mask':current,'checkpoint':rec(i),'trace':trace}
 return {'status':'bounded_tail_unresolved','remaining_mask':current,'trace':trace}

def run_boolean():
 dest=OUT/'boolean';dest.mkdir(parents=True,exist_ok=True);tot=collections.Counter();per=collections.defaultdict(collections.Counter);examples=[];started=time.monotonic();modules=0
 def account(output,alias,sha):
  for item in output:
   status=item['synchronous_status'];passed=status=='conditional_synchronous_state_gate_passed';tot[status]+=1;tot['alternatives']+=1
   if passed:
    tot['conditional_gate_with_exact_size_encoding']+=bool(item['exact_size_encoding_count']);tot['conditional_gate_with_strong_boundary']+=item['strong_boundary'];tot['conditional_gate_without_known_entry_or_fixup']+=not item['known_interior_entries']and not item['fixup_overlap']
   for system in{q['system']for q in alias}:per[system][status]+=1;per[system]['alternatives']+=1
   if len(examples)<60 and(passed or item['gate']['status']=='fault_before_flag_join'):examples.append({'names':sorted({q['name']for q in alias}),'sha256':sha,**item})
 # Combine both existing inventories by unique source hash, so source data is read once.
 paths={}
 for kind in ['boolean-v2','boolean-crossregister']:
  for p in(OLD/kind).glob('*.json'):
   if len(p.stem)==64:paths.setdefault(p.stem,{})[kind]=p
 for sha,by_kind in paths.items():
  cache=dest/(sha+'.json')
  if cache.exists():
   saved=json.loads(cache.read_text());account(saved['alternatives'],saved['aliases'],sha);modules+=1;continue
  reports={kind:json.loads(p.read_text())for kind,p in by_kind.items()};main=next(iter(reports.values()));sites=sum(len(r.get('sites',[]))for r in reports.values())
  if not sites:continue
  data=Path(main['source']).read_bytes();assert hashlib.sha256(data).hexdigest()==sha
  alias=main.get('aliases')or next(r['aliases']for r in reports.values()if'aliases'in r)
  blocks=list(reader.blocks(alias[0],data));output=[]
  for kind,r in reports.items():
   for index,s in enumerate(r.get('sites',[])):
    a=s['address'];end=s['end'];raw=bytes.fromhex(s['original_bytes']);matches=[b for b in blocks if b['label']==s['block']and b['base']<=a and b['buffer'][a-b['base']:end-b['base']]==raw];assert matches,(sha,s['block'],a);b=matches[0]
    instructions=list(reader.details[s['mode']].disasm(raw,a));assert sum(i.size for i in instructions)==len(raw)
    variants=s['alternatives']if kind=='boolean-v2'else[{'bytes':s['replacement_bytes'],'instructions':s['replacement_instructions'],'proof':{'changed_or_undefined_status_mask':s['changed_or_unproved_flag_mask']},'exact_size_encodings':[]}]
    window_hazards=[{**rec(i),'reason':hazard(i)}for i in instructions if hazard(i)]
    for vindex,v in enumerate(variants):
     mask=v['proof']['changed_or_undefined_status_mask'];gate=tail_gate(b,end,mask,a)
     code=bytes.fromhex(v['bytes']);new=list(reader.details[s['mode']].disasm(code,a));assert sum(i.size for i in new)==len(code)
     newhaz=[{**rec(i),'reason':hazard(i)}for i in new if hazard(i)]
     samepage=a//4096==(end-1)//4096
     passed=not window_hazards and not newhaz and samepage and gate['remaining_mask']==0
     status='conditional_synchronous_state_gate_passed'if passed else('window_386_unsupported_or_faulting'if window_hazards or newhaz else'window_fetch_page_split'if not samepage else gate['status'])
     entries=s.get('known_interior_entries',s.get('known_interior_targets',[]));exact=v.get('exact_size_encodings',[])
     item={'inventory':kind,'site_index':index,'alternative_index':vindex,'block':s['block'],'address':a,'end':end,'mode':s['mode'],'original_bytes':raw.hex(),'replacement_bytes':code.hex(),'original_instructions':s['original_instructions'],'replacement_instructions':v['instructions'],'input_changed_or_undefined_flag_mask':mask,'gate':gate,'window_hazards':window_hazards,'replacement_hazards':newhaz,'original_window_one_code_page':samepage,'synchronous_status':status,'known_interior_entries':entries,'fixup_overlap':s['fixup_overlap'],'strong_boundary':s['strong_boundary'],'exact_size_encoding_count':len(exact),'strict_all_exception_status':'not_equivalent_without_debug/async_context_mapping','strict_reason':'Fewer instruction retirement boundaries; TF/#DB and asynchronous observation are not hidden by a synchronous gate. No reconstruction handler exists.','remaining_integration_requirements':['prove every direct/indirect/shared entry','select exact layout or prove compaction/fetch/relocations','certify CPU-load policy','reconstruct debug/async contexts if strict equivalence is required'],'binary_change_applied':False}
     item['source_block_base']=b['base'];item['matching_source_blocks']=len(matches);output.append(item)
  account(output,alias,sha);cache.write_text(json.dumps({'sha256':sha,'source':main['source'],'aliases':alias,'alternatives':output},indent=2));modules+=1
  if modules%100==0:print('Boolean exception modules',modules,'alternatives',tot['alternatives'],'seconds',round(time.monotonic()-started),flush=True)
 summary={'modules_with_candidates':modules,'counts':dict(tot),'per_system_unique_hash_alias_counts':{k:dict(v)for k,v in per.items()},'binary_changes_applied':0,'gate_is_not_integration_approval':True,'assumptions':['Source SHA and original bytes verified','Prior final data-equivalence certificates used; the new gate examines conservative changed/undefined status bits','No faults in supported register instructions except instruction fetch/debug/asynchronous events','Code starts on present page, normal unchanged segment covers the window and tail through the join','Window and join remain on the same 4K code page','386 native BSWAP is not treated as executable; such windows need an independently certified fallback','All six arithmetic flags equal only after a defined overwrite of any previously unproved/undefined bits','No code mutation, debug/TF/interrupt/NMI handler observation within conditional region'],'limits':['Indirect entries and relocated/compacted layouts are not certified','A synchronous gate is deliberately distinct from all-exception equivalence','Overlapping candidates/alternatives cannot be summed as implemented savings']}
 summary.update({'loaded_linear_fetch_pages_verified':False,'page_coordinate_scope':'Page tests use source RVAs/segment offsets. NE/LE loaded segment/object bases are not obtained from a running guest; a 4KiB-aligned base or a separate loaded linear-page/residency check is an explicit prerequisite. Conditional counts are not physical fetch certification.'})
 (OUT/'boolean-summary.json').write_text(json.dumps(summary,indent=2));(OUT/'boolean-examples.json').write_text(json.dumps(examples,indent=2));print(json.dumps(summary),flush=True)
if __name__=='__main__':run_boolean()
