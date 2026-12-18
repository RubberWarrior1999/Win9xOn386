"""Use retained evidence to decide the next two admission steps; no new catalogue."""
from pathlib import Path
import sys,json,collections,struct,gzip
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);sg=ne['segments'][4];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];mode=CAP.CS_MODE_32 if sg['flags']&0x2000 else CAP.CS_MODE_16
g,scope=decode_graph(body,mode,0,ne_roots(raw,ne).get(5,[]));refs=[]
copies=[json.loads(l)for l in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt')]
captured=[c['context']for c in copies if c['context'][1]==2149060608];assert captured and all(s[4]&0x40 for s in captured)
mode=CAP.CS_MODE_32
observed_roots={0xe5}|{c['context'][5]for c in copies if c['context'][1]==2149060608}
g,scope=decode_graph(body,mode,0,set(ne_roots(raw,ne).get(5,[]))|observed_roots)
for pc,i in sorted(g.items()):
 if any(o.type==CAP.x86.X86_OP_IMM and o.imm==0x3376 for o in i.operands):refs.append(pc)
contexts=[]
for a,b in [(0xfc0,0x1030),(0x3320,0x33d0)]+[(max(0,p-48),p+64)for p in refs]:
 contexts.extend({'pc':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'rooted':True}for pc,i in sorted(g.items())if a<=pc<b)
p5=next(r for r in read('selected-copy-provenance.json')['candidates']if r['id']=='P5');chosen=next(r for r in p5['bindings']if r['object']==298 and r['offset']=='0x979')
metadata=json.loads((D/'windows/fe-A3/generated-objects.json').read_text());obj=next(o for o in metadata['objects']if o['index']==298)
copies=[json.loads(l)for l in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt')]
match=[c for c in copies[obj['first_copy']:obj['last_copy']+1]if c['completed']and c['bytes_match']and c['destination_base']==obj['base']and c['destination_offset']<=0x979<c['destination_offset']+c['length']]
out={'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'segment5_mode':32 if mode==CAP.CS_MODE_32 else 16,'rooted_scope':scope,'source_bytes_3376':body[0x3376:0x337d].hex(),'rooted_immediate_references_3376':list(map(hex,refs)),'contexts':contexts,'chosen_binding':chosen,'chosen_object':obj,'exact_copy_events':match,'not_an_admission':True}
p=R/'P5-emitter-analysis.json';old=R/'P5-emitter-analysis.invalid-NE-default-mode.json'
if p.exists()and not old.exists()and json.loads(p.read_text())['segment5_mode']==16:old.write_bytes(p.read_bytes())
out['mode_evidence']='All retained copy contexts for this CS base have cached descriptor D/B bit 0x40. NE header default does not describe this live USE32 alias.'
write('integration-round2/P5-emitter-analysis.json',out)
for c in contexts:print(c['pc'],c['instruction'])
print('Copy events:',json.dumps(match),flush=True)
windows=read('windows/fe-r10e-A0/window-observer-windows.json');freq=collections.Counter((r['path'],r['exit'])for r in windows)
rom=[]
for path in ['taken','not-taken']:
 rr=read(f'timing09C3-positive-{path}/386/results.json')
 rom.extend({'path':path,**s}for s in rr['summary'])
# Explicit conditional bounds using the retained u4/u16 costs; not measured Windows A/B.
negative=sum(n for (p,x),n in freq.items()if p==1);positive_not=freq[2,0x9dc]
projections=[]
for s in rom:
 if s['path']=='not-taken'and not s['case'].startswith('AA'):
  projections.append({'unroll':s['unroll'],'assumed_negative_saving':2,'ROM_bypass_cost_per_operation':s['cycles_saved_per_operation'],'conditional_total_cycles':negative*2+positive_not*s['cycles_saved_per_operation']})
write('integration-round2/DIBENG-net-cost-ledger.json',{'UTC':now(),'FE_original_frequency':[{'path':p,'exit':hex(x),'count':n}for(p,x),n in sorted(freq.items())],'AA_original_local_equal':105,'negative_entries':negative,'positive_not_taken':positive_not,'ROM_bypass_results':rom,'conditional_projections_not_Windows_measurement':projections,'cause_of_outer_loop_regression':'not yet established; retain u4/u16 negative results','Windows_AB_gain':None,'admission':False})
print('FE counts:',dict(freq),'conditional projections:',projections,flush=True)
