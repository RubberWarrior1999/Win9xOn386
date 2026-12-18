"""Progressive, budgeted search in real Windows 9x priority modules."""
from pathlib import Path
import json,collections,types,time,hashlib,heapq,sys
import beam_superopt as B
import continuation_liveness
S=B.S;A=B.A;P=S.P;O=S.O/'superopt';NAMES=['vga.drv','dibeng.dll','msvcrt.dll','gdi32.dll','gdi.exe'];PROFILES=['386','dx2','dx4','am5x86','am5x86_160']
def reader_module():
 r=types.ModuleType('reader');exec((P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],r.__dict__);return r
def choose_modules(reader):
 selected={}
 for name in NAMES:
  for system in['98fe','98se','me']:
   choices=[]
   for sha,aliases in reader.groups.items():
    matching=[a for a in aliases if a['name'].lower()==name and a['system']==system]
    if matching:
     a=matching[0];cab=Path(a['source_cab']).name.upper();main=cab.startswith(('WIN98_','WIN_','BASE','PRECOPY'));choices.append((not main,len(a['path']),sha,aliases))
   if choices:
    _,_,sha,aliases=min(choices);selected[sha]=aliases
 return selected
def discover(reader,sha,aliases,budgets):
 row=aliases[0];data=Path(row['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==sha;priority_pe=B.L.pe_boundaries(row,data)if row['format']=='PE'else None;counts=collections.Counter();best={stage['name']:{}for stage in budgets['stages']};seen=set()
 for block in reader.blocks(row,data):
  buf=block['buffer'];base=block['base'];mode=block['mode'];seq=list(__import__('prefix_inventory').lite(block,row['format']));leaders={base}
  for a,n,m,op in seq:
   if m.startswith(('j','loop'))or m in['call','lcall']:
    try:leaders.add(int(op,0))
    except ValueError:pass
    leaders.add(a+n)
  history=[];fragment=[];fragment_from_leader=False;positions={a:j for j,(a,n,m,op)in enumerate(seq)}
  def submit(window,whole=False):
   length=len(window)
   stage=next((s for s in budgets['stages']if length in s['window_lengths']),None)
   if stage is None:
    if not whole or not 3<=length<=budgets['full_basic_block_limit']:return
    stage=budgets['stages'][-1]
   key=hashlib.sha256(bytes([mode])+b''.join(bytes.fromhex(i['bytes'])for i in window)+bytes(i['size']for i in window)).hexdigest()
   if key in seen:return
   seen.add(key);counts['discovered_'+stage['name']]+=1;evidence=block['strong']if block['strong']is not None else priority_pe
   if evidence is None or not all(i['address']in evidence for i in window):counts['unconfirmed_boundary']+=1;return
   counts['entry_direct_flow_windows']+=1;overlap=any(t in block['covered']for i in window for t in range(i['address'],i['address']+i['size']));prefixes=sum(sum(b in[0x66,0x67]for b in A.prefixes(bytes.fromhex(i['bytes']))[0])for i in window);multiplications=sum(i['mnemonic']in['mul','imul']for i in window);immediate_multiply=sum(i['mnemonic']=='imul'and','in i['instruction']and i['instruction'].count(',')==2 for i in window);written=set()
   for item in window:
    ii=next(A.MDS[mode].disasm(bytes.fromhex(item['bytes']),item['address']))
    written.update(B.Q.aliases[ii.reg_name(r)][0]for r in ii.regs_access()[1]if ii.reg_name(r)in B.Q.aliases)
   score=immediate_multiply*128+(multiplications-immediate_multiply)*16+prefixes*8+length*2+(64 if len(written)==1 else 0)
   if stage['name']!='small'and not(multiplications or prefixes>=2):counts['large_window_without_demonstrated_potential_retained']+=1;return
   following=[];pos=positions[window[-1]['address']]+1
   for a,n,m,op in seq[pos:pos+16]:
    if a in leaders:break
    following.append((a,buf[a-base:a-base+n]))
   observation=continuation_liveness.live(following,mode);rec={'key':key,'sha256':sha,'source':row['path'],'aliases':[{'system':a['system'],'name':a['name']}for a in aliases],'block':block['label'],'object':block.get('object'),'mode':mode,'parts':window,'stage':stage['name'],'whole_basic_block':whole,'relocation_overlap':overlap,'entry_evidence':'NE/LE declared entry/internal flow or priority PE EP/export/direct flow; indirect closure not implied','static_potential_score':score,'execution_frequency':None,'frequency_source':'not measured','certified_reusable_region':None,'continuation_liveness':observation}
   bucket=best[stage['name']];bucket[key]=rec;limit=stage['windows_per_module']
   if len(bucket)>limit:
    low=min(bucket,key=lambda x:(bucket[x]['static_potential_score'],-bucket[x]['parts'][0]['address'],x));bucket.pop(low)
  def end_fragment(control=False):
   if fragment_from_leader and control and 3<=len(fragment)<=budgets['full_basic_block_limit']:submit(fragment,True)
  for a,n,m,op in seq:
   if a in leaders:
    end_fragment(False);history=[];fragment=[];fragment_from_leader=True
   if m not in S.SUPPORTED or('['in op and m!='lea'):
    end_fragment(m.startswith(('j','loop'))or m in['ret','retf','iret','iretd']);history=[];fragment=[];fragment_from_leader=False;continue
   raw=buf[a-base:a-base+n];i=next(A.MDS[mode].disasm(raw,a),None)
   if i is None:history=[];fragment=[];fragment_from_leader=False;continue
   if any(o.type==S.C.X86_OP_REG and i.reg_name(o.reg)not in B.Q.aliases for o in i.operands):history=[];fragment=[];fragment_from_leader=False;counts['non_GPR_state_barriers']+=1;continue
   if any(o.type==S.C.X86_OP_MEM for o in i.operands)and m!='lea':history=[];fragment=[];fragment_from_leader=False;continue
   item={'address':a,'size':n,'mnemonic':m,'instruction':m+' '+op,'bytes':raw.hex()};history=(history+[item])[-16:]
   if len(fragment)<=budgets['full_basic_block_limit']:fragment.append(item)
   for stage in budgets['stages']:
    for length in stage['window_lengths']:
     if len(history)>=length:submit(history[-length:])
 return {'sha256':sha,'aliases':[{'system':a['system'],'name':a['name']}for a in aliases],'counts':dict(counts),'selected':{k:sorted(v.values(),key=lambda x:(-x['static_potential_score'],x['key']))for k,v in best.items()},'scope':'Representative main-media hash per module/system; every supported window length counted within these modules. Selected windows prioritized by explicit static potential; no execution-frequency claim.'}
def main():
 reader=reader_module();budgets=json.loads((O/'budgets.json').read_text());selected=choose_modules(reader);out=O/'modules-v3';out.mkdir(exist_ok=True);reports=[];discovery=[]
 print('Progressive superoptimizer modules',len(selected),'small 3–5; medium 6–8; large 9–16 conditional',flush=True)
 for index,(sha,aliases)in enumerate(selected.items(),1):
  fp=out/(sha+'.json')
  if fp.exists():reports.append(json.loads(fp.read_text()));continue
  started=time.monotonic();cached=O/'modules-v2'/(sha+'.discovery.json');d=json.loads(cached.read_text())if cached.exists()else discover(reader,sha,aliases,budgets);discovery.append(d);(out/(sha+'.discovery.json')).write_text(json.dumps(d,indent=2));stage_results=[];deadline=time.monotonic()+budgets['module_search_seconds'];local_passes=0
  for stage in budgets['stages']:
   if stage.get('requires_prior_local_equivalence')and not local_passes:
    stage_results.append({'stage':stage['name'],'status':'not_explored_without_small_window_equivalence','windows':[]});continue
   windows=[]
   for window in d['selected'][stage['name']]:
    if time.monotonic()>=deadline:break
    records=[];parts=[bytes.fromhex(i['bytes'])for i in window['parts']]
    # Two cost-guided searches feed a shared verified candidate catalogue. Every
    # target CPU gets its own Pareto ranking, never an assumed final selection.
    for guide in['386','dx2']:
     if time.monotonic()>=deadline:break
     conf={**stage,'beam_width':stage.get('beam_width',32),'seconds_per_window':min(stage['seconds_per_window'],max(0.1,deadline-time.monotonic()))}
     try:record=B.optimize(parts,window['mode'],guide,conf,window['continuation_liveness'])
     except Exception as exc:record={'profile':guide,'alternatives':[],'status':'unsupported-retained','error':repr(exc)}
     records.append(record);local_passes+=sum(a['proof'].get('equivalence')=='unsat'for a in record.get('alternatives',[]))
    candidates={tuple(a['parts']):a for r in records for a in r.get('alternatives',[])if a['proof'].get('equivalence')=='unsat'};fronts={}
    for cpu in PROFILES:
     rows=[]
     for parts_hex,a in candidates.items():rows.append({'parts':list(parts_hex),'bytes':a['bytes'],'estimated_cycles':sum(B.estimate(bytes.fromhex(p),window['mode'],cpu)for p in parts_hex),'measured_whole_sequence_cycles':None})
     baseline={'parts':[x.hex()for x in parts],'bytes':sum(map(len,parts)),'estimated_cycles':sum(B.estimate(x,window['mode'],cpu)for x in parts),'measured_whole_sequence_cycles':None};fronts[cpu]={'estimated':B.pareto(rows+[baseline]),'measured':[],'definitive_selection':None,'reason':'Whole sequence PIT, all indirect/shared entries, relocations and Windows validation remain mandatory.'}
    windows.append({'window':window,'searches':records,'CPU_Pareto_fronts':fronts,'integration_approved':False,'exception_gate':'Operand accesses are outside this window. Instruction fetch/handler recovery and all-entry validity require separate certification. No memory/atomicity rejection is overridden.'})
   stage_results.append({'stage':stage['name'],'windows':windows,'status':'module_budget_exhausted'if time.monotonic()>=deadline else'bounded_stage_finished'})
  report={'sha256':sha,'aliases':d['aliases'],'discovery_counts':d['counts'],'stages':stage_results,'local_functional_proofs':local_passes,'elapsed_seconds':time.monotonic()-started,'Windows_binary_changes':0,'promotion':'not_promoted'};fp.write_text(json.dumps(report,indent=2));reports.append(report);print('Superopt module',index,'/',len(selected),d['aliases'][0]['name'],'local proofs',local_passes,'seconds',round(report['elapsed_seconds'],1),flush=True)
 counts=collections.Counter()
 for r in reports:
  counts['local_functional_proofs']+=r['local_functional_proofs']
  for stage in r['stages']:
   counts['windows_'+stage['stage']]+=len(stage['windows']);counts[stage['status']]+=1
 summary={'analysis_revision':3,'modules':len(reports),'counts':dict(counts),'profiles':PROFILES,'search_guidance_profiles':['386','dx2'],'proofs_are_not_installation_approvals':True,'no_execution_frequency_measurement_available':True,'Windows_binary_changes':0,'promotion':'not_promoted'};(O/'module-summary-v3.json').write_text(json.dumps(summary,indent=2));print(summary,flush=True)
if __name__=='__main__':main()
