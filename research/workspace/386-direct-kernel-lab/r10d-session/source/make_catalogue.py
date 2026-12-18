"""Compact evidence catalogue: CPU costs, scopes, NE offsets and open dependencies."""
from pathlib import Path
import json,hashlib,csv,sys,collections
from resources import P,O
from model_review import R
C=P/'r10c-generated-code-contracts'
CPUS=['386','dx2','dx4','am5x86','am5x86_160']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def make():
 costs=[]
 for cpu in CPUS:
  p=O/'timing-common-caller-r2'/cpu/'results.json';r=json.loads(p.read_text());assert r['same_caller_and_body'] and r['captures_outside_timer']
  for row in r['summary']:costs.append({'cpu':cpu,**row,'evidence':str(p),'scope':'86Box interpreter, exact stated body/caller alignment, seed and unroll; not Windows throughput'})
 (O/'cost-catalogue.json').write_text(json.dumps({'protocol':'Same body and caller addresses, untimed native GPR/flags controls, A/A, ABBA/BAAB, unroll1/4/16, all outliers retained','rows':costs,'hardware_measurements':False,'Windows_throughput_gain_measured':False,'source_v64_not_located':'Protocol implemented from requested controls and available NT4v49 reference; no claim that private v64 source was read.'},indent=2))
 with (O/'cost-catalogue.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(costs[0]));w.writeheader();w.writerows(costs)
 sites=[]
 for system in ['98fe','98se','me']:
  path=C/'constructor-candidates'/system/'DIBENG.DLL';raw=path.read_bytes();ne=R.parse(raw)
  for segment,offset,size in [(1,0x9c3,7),(3,0x2194,17)]:
   body=ne['segments'][segment-1];at=body['file_start']+offset;fixups=R.fixup_sites(raw,ne,segment);overlaps=[x for x in fixups if offset<x['end'] and x['start']<offset+size]
   assert not overlaps;expected='f7d86bc00603f0' if segment==1 else '668bf06681e6000000e06681fe000000c0';assert raw[at:at+size].hex()==expected
   sites.append({'system':system,'module':'DIBENG.DLL','source':str(path),'source_sha256':sha(path),'NE_segment':segment,'offset_hex':hex(offset),'stock_file_offset_hex':hex(at),'old_hex':expected,'fixup_overlaps':overlaps,'original_preserved':True,'integration_approved':False})
 (O/'arithmetic-sites-three-systems.json').write_text(json.dumps({'sites':sites,'file_offsets_are_valid_only_for_the_listed_stock_SHA256':True},indent=2))
 frequency=[]
 for tag in ['fe-A2','fe-A3','me-A1']:
  a=json.loads((O/'windows'/tag/'phase-frequencies.json').read_text());sums=collections.Counter()
  for r in a:
   for s in r['sites']:sums[(s['module'],s['segment'],s['offset'])]+=s['qualified_entries']
  frequency +=[{'case':tag,'module':name,'segment':seg,'offset':hex(off),'qualified_entries':n} for (name,seg,off),n in sums.items() if n]
 (O/'qualified-site-frequencies.json').write_text(json.dumps({'rows':frequency,'zero_missing_bucket_is_not_a_proof_of_module_absence':True,'no_unqualified_counts_used_as_performance_weights':True},indent=2))
 nodes=[
  ('model_domain','proved_local',[],'SAT feasibility, partial registers, explicit16/32 decode and prefix/segment veto controls.','model-domain-review.json'),
  ('finite_FE_pixels','proved_finite',[],'Exact655360 BGR pixels and native comparator controls;49 legacy hash rows remain hash regressions.','windows/fe-A3/graphics-analysis.json'),
  ('original_FE_restarts','proved_finite',[],'Full25897 original generated#PF events; GPR/DF/ARflags restored, segment bases may legitimately change.','windows/fe-A3/full-PF-analysis.json'),
  ('bank_relation','proved_conditional',[],'64KB-aligned segment, bounded offset and no linear overflow; not all VFLATD constructors.','banked-restart-contract.json'),
  ('bank_events','proved_finite',['bank_relation'],'25875 bank-update arms satisfy the selector relation;22 range-rejected entries chain out. Mutable handler immediate is protected.','bank-event-certificate.json'),
  ('reset_epoch','proved_finite',['model_domain'],'Observed same-base/same-CR3 reset boundaries; later dataflow and aliases remain open.','windows/fe-A3/zero-coverage-review.json'),
  ('prototype_local','proved_conditional',['model_domain'],'195 local compact prototypes over expanded FE; not195 installed patches.','expanded-superopt/generated-block-analysis.json'),
  ('native_RAM_fault_fixture','proved_fixture',[],'Both32pixel kernels, four page boundaries, eight Ring0 faults perCPU, Am386 andDX2; not Ring3/MMIO/COW.','fault-boundary-r3/386/results.json'),
  ('CPU_cost','measured_model',[],'Five independent CPU profiles, same caller/body, A/A and all samples retained.','cost-catalogue.json'),
  ('analysis_cache','measured_tool',[],'4.04x median speedup, exact full qualification equality over573 objects; no solver obligation removed.','tool-cache-benchmark.json'),
  ('stock_NE_structure','proved_structural',[],'Three stock constructors retain21 coherent NE segments, headers, entries and fixup chains; SE runtime remains unavailable.','stock-NE-constructor-audit.json'),
  ('all_code_observers','open',['all_buffer_consumers'],'All reads/copies and aliases, beyond recorded reset boundaries.','bank-contract/VFLATD-template-candidate.json'),
  ('all_buffer_consumers','open',['all_indirect_entries'],'Allocation/free/reentrancy/other driver consumers require global closure.','windows/fe-A3/runtime-buffer-contract-analysis.json'),
  ('all_indirect_entries','open',['all_code_observers'],'Complete incoming-reference and remapping proof, not only observed575 entries.','acceptance-157.json'),
  ('variant_handler_concurrency','open',['original_FE_restarts','native_RAM_fault_fixture','bank_events'],'Original-handler observations plus Ring0 fixture are not a full transformed Ring3/concurrency certificate.','acceptance-157.json'),
  ('CPU_native_selection','open',[],'Original486+ media preserved; new generation-time selector and installed variant untested.','queue.json'),
  ('Windows_variant_stability','not_executed',['all_code_observers','all_buffer_consumers','all_indirect_entries','variant_handler_concurrency','CPU_native_selection','CPU_cost'],'No new optimization installed in Windows; no promotion or throughput claim.','queue.json')]
 byid={x[0]:x for x in nodes};index={};low={};stack=[];on=set();scc=[]
 def visit(v):
  index[v]=low[v]=len(index);stack.append(v);on.add(v)
  for w in byid[v][2]:
   if w not in index:visit(w);low[v]=min(low[v],low[w])
   elif w in on:low[v]=min(low[v],index[w])
  if low[v]==index[v]:
   component=[]
   while True:
    w=stack.pop();on.remove(w);component.append(w)
    if w==v:break
   scc.append(component)
 for v in byid:
  if v not in index:visit(v)
 graph={'contracts':[{'id':i,'status':s,'depends_on':d,'scope':scope,'evidence':e} for i,s,d,scope,e in nodes],'SCCs':scc,'SCC_membership_does_not_close_any_obligation':True,'persistent_bytes_certified':0,'helper_assignment':[],'helper_priority':['XADD','CMPXCHG','BSWAP'],'why_no_helper_assignment':'Recovered bytes belong to changing generated instances, with no persistent ownership certificate. No cross-module transfer into KS.SYS/NIC1394.SYS is allowed.'}
 (O/'contract-library.json').write_text(json.dumps(graph,indent=2));print('Catalogued',len(costs),'cost rows,',len(sites),'stock NE sites,',len(nodes),'scoped contracts',flush=True)
if __name__=='__main__':make()
