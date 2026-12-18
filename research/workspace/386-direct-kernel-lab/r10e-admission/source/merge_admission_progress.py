"""Update existing decisions with newly closed scoped obligations; no retesting."""
from common import *
cfg=read('selected-CFG-DF-certificates.json');decision=read('five-admission-decisions.json');byid={r['candidate']:r for r in cfg['candidates']}
for r in decision['decisions']:
 c=byid[r['id']];assert c['all_recorded_root_paths_DF0'] and c['all_consumed_interiors_have_no_outside_direct_edge']
 r['recorded_root_CFG_contract']={'sites':len(c['sites']),'DF0_all_paths':True,'no_external_direct_edges_into_consumed_interiors':True,'evidence':'selected-CFG-DF-certificates.json','not_a_global_external_entry_certificate':True}
 for text in ['DF0 on all conservative paths from each recorded root','no outside direct branch into consumed interiors in all110selected sites']:
  if text not in r['closed']:r['closed'].append(text)
 r['not_closed'][0]='DF0 and instruction-boundary validity on any additional legal external/indirect entry'
decision.update(recorded_root_sites_checked=sum(len(c['sites']) for c in cfg['candidates']),DF_and_direct_edge_scopes_closed=True,global_admission_unchanged=True);write('five-admission-decisions.json',decision)
arith=read('arithmetic-admission-decisions.json');timings=[]
for cpu in ['386','dx2','dx4','am5x86','am5x86_160']:
 for branch in ['taken','not-taken']:
  p=O/f'timing09C3-block-{branch}/{cpu}/results.json'
  if p.exists():
   r=json.loads(p.read_text());timings.extend({'CPU':cpu,'outcome':branch,**x} for x in r['summary'] if x['unroll']==16)
arith['09C3']['compact25_block']={'certificate':'09C3-compact-block-certificate.json','staging':'staging/compact-block-manifest.json','PIT_results':timings,'recovered_bytes':2,'reused_bytes':2,'new_free_persistent_bytes':0,'NOPs_added':0,'new_branches':0,'binary_file_growth':0,'Windows_installed':False,'Windows_throughput_saving_measured':False,'accepted_debug_difference':'One fewer arithmetic instruction, shifted interior boundaries; native debugging remains defined on the modified instruction stream. Legacy TF/#DB event sequence is not reproduced.','remaining':'Indirect/code-observer closure, applicable shifted-PC exception recovery, deployment profile, Windows A/A+A/B and stability.'};write('arithmetic-admission-decisions.json',arith)
update('five','scoped_CFG_closed_global_blocked','five-admission-decisions.json',closed='110selected sites have DF0 and no outside direct entry into consumed interiors on their conservative recorded-root CFGs.')
update('arith09c3','profitable_block_staged_not_admitted','arithmetic-admission-decisions.json',closed='25byte same-size candidate built for3systems,2deduplicated files; noNEheader/fixup/fastload growth; Am386 both branches about2cycles,DX2 taken about1cycle measured.')
checkpoint('scoped-admission-and-compact-block-progress');print('Merged110siteCFG certificates and current nativePIT evidence.',flush=True)
