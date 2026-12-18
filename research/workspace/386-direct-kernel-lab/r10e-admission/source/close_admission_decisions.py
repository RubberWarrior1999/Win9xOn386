"""Evidence-linked decisions for exactly five existing pairs, not new patterns."""
from common import *
from resources import require,sample
import sys,struct,gzip,collections
sys.path.insert(0,str(B/'source'));from ne_fastload import audit
require('five-admission-and-stock-decisions',5_000_000)
proofs={r['id']:r for r in read('fresh-five-local-proofs.json')['rows']};bindings={r['id']:r for r in read('selected-copy-provenance.json')['candidates']}
decisions=[]
specific={
 'P1':('generator_origin_unbound','No completed REP source-copy record covers the changed store at the20 recorded sites. Equal literal bytes do not identify the actual emitter or its length accounting.'),
 'P2':('shared_template_and_cross_fragment_flags','Most sites copy shared recipe0 (6bytes), aliasing recipe1 (8bytes). The proof also consumes the following ADD ESI. Substituting bare recipe0 drops live ADD EDI flags in other recipe combinations; no new386-specific table/length/reference certificate exists.'),
 'P3':('multi_access_specialized_fragment','The candidate begins inside63/59byte fragments5:90D0/948E and has a subsequent DS read. A fault after the store requires composition through that read and the whole generated body, not only a one-store template certificate.'),
 'P4':('shared_fragment_length_and_second_access','The59byte source5:948E also supplies P3 contexts. Its copy length, subsequent DS read and incoming/patch references require a fragment-wide certificate before removing5bytes.'),
 'P5':('unconditional_word_store_fragment','The7byte source5:3376 is copied directly, without an identified42recipe descriptor. It cannot be replaced by a2byte STOSW while leaving a7byte copy count. Native CPU routing and DF0 at all legal entries are unproved.')}
for r in read('five-candidates.json')['selected']:
 p=proofs[r['id']];b=bindings[r['id']];assert p['preconditions']=='sat' and p['normal_exit']==p['operand_fault']=='unsat'
 decisions.append({'id':r['id'],'decision':'BLOCKED_FOR_WINDOWS_INTEGRATION','local_semantics':'CERTIFIED_CONDITIONAL_DF0_MODEL','old':r['old'],'new':r['new'],'completed_frequency_R10d_FE_A3':r['completed_starts'],'local_potential_bytes':r['bytes_saved_local'],'blocker_id':specific[r['id']][0],'demonstrated_integration_impediment':specific[r['id']][1],'source_templates':b['source_templates'],'closed':['fresh satisfiable domain','full modeled registers and flags at local exit','same ordered operand access shape','same modeled operand-fault state','installed FE VFLATD ownership and observed64K specialization separately bound'],'not_closed':['DF0 for every legal generated entry','all relevant byte readers and interior entries after compaction','exact generator lengths/patches and386-only selection','full Windows segmented Ring3/VRAM fault and retry composition','reentry/concurrency and actual A/A+A/B profitability'],'model_evidence':p,'integration_count':0})
write('five-admission-decisions.json',{'decisions':decisions,'locally_certified':5,'fully_admitted':0,'blocked':5,'semantically_rejected_of_selected':0,'new_prototypes':0,'catalogue_remains_195':True,'not_an_impossibility_proof':True,'policy':'The listed missing integration obligations block deployment. Local SMT equality is not a Windows-wide certificate.'})
# Fresh on-disk checks of all3 original files. Whole-file experimental selection
# is a separate decision from reclaiming any tail or promising full stability.
prior=json.loads((D/'stock-NE-constructor-audit.json').read_text());stock=[]
for r in prior['rows']:
 path=Path(r['source']);data=path.read_bytes();assert sha(path)==r['sha256'];a=audit(data);assert a['status']=='coherent' and not a['issues'];assert len(a['segments'])==21
 decision={'98fe':'ADMITTED_SCOPED_EXPERIMENTAL_STOCK_REFERENCE','98se':'STRUCTURAL_ONLY_RUNTIME_UNAVAILABLE','me':'ADMITTED_ONLY_FOR_VGA4BPP_REFERENCE_CIRRUS_PENDING'}[r['system']]
 stock.append({'system':r['system'],'decision':decision,'file':str(path),'sha256':r['sha256'],'fresh_NE_audit':a,'scope':{'98fe':'Frozen FE-A3 exact finite Cirrus8bpp pixels plus fresh FE-cursor-2 public cursor workload; not universal application/stability certification.','98se':'No installed disk. No installation recreated and no FE runtime claim transferred.','me':'Frozen Me-A1 finite VGA4bpp campaign only. Cirrus8bpp and generated observer remain conditional.'}[r['system']],'ISO_promotion':False,'whole_file_choice_only':True,'no_R3_tail_helpers_or_references_introduced':True,'original_file_not_relayouted':True})
write('stock-constructor-decisions.json',{'rows':stock,'tail_bytes_category':1580,'fastload_file_bytes_category':58784,'total_file_delta_category':251072,'RAM_savings_claimed':False,'not_space_available_for_helpers':True})
cases=read('windows/fe-cursor-2/cursor-cases.json');sites=read('windows/fe-cursor-2/qualified-sites.json');site=next(s for s in sites if s['id']==10)
assert all(x['class_atom'] and x['window_handle'] and x['moves_succeeded']==72 and x['moves_failed']==0 for x in cases);assert site['qualified_entries']==48
timing=[]
for cpu in ['386','dx2']:
 t=read(f'timing09C3-exact7/{cpu}/results.json');assert all(x['full_GPR_flags_pair_match'] for x in t['untimed_native_full_state_controls'])
 timing.extend({'CPU':cpu,**x} for x in t['summary'] if x['unroll']==16)
write('arithmetic-admission-decisions.json',{'09C3':{'legitimate_workload':'FE-cursor-2,3 native cursor cases,216successful SetCursorPos calls and216messages','qualified_completed_entries':48,'byte_identity_checked':96,'new_exact7_results':timing,'new_exact7_decision':'REJECT_AS_PERFORMANCE_OPTIMIZATIONS_ON_TESTED_AM386_AND_DX2','compact5':'RETAIN_PARETO; blocked by certified compaction/reference mapping','fast10':'RETAIN_PARETO; blocked by legitimate expansion/relayout and full incoming-reference closure','old_bytes':'f7d86bc00603f0','compact_bytes':'6bc0fa03f0','whole_function_unresolved_transfers':read('arithmetic-function09C3.json')['rooted_CFG_scope'],'conditional_only_386_projection':{'compact_if_2_cycles_each':96,'fast_if_6_to8_cycles_each':[288,384],'projection_not_Windows_measurement':True}},'2194':{'C7_decision':'REJECT_PERFORMANCE; retained prior approximately2cycle Am386 regression','compact_decision':'SIZE_ONLY;1potential byte, no reproducible cycle win','timing_repeated':False,'observed_entries_prior_FE_A3':523,'observed_entries_prior_FE_A2':527,'observed_entries_prior_Me_VGA':285},'new_Windows_optimization_integrated':False})
update('five','decisions_recorded','five-admission-decisions.json',closed='Five fresh local certificates and five evidence-linked integration blocks; no catalogue expansion.')
update('stock','scoped_decisions_recorded','stock-constructor-decisions.json',closed='Fresh21segment/fixup/fastload checks for all3; perOS runtime qualification remains distinct.')
update('arith09c3','decision_recorded','arithmetic-admission-decisions.json',closed='48qualified real cursor executions;2exact7 variants rejected for performance on measured386/DX2;5/10byte variants retained.')
update('arith2194','decision_recorded','arithmetic-admission-decisions.json',closed='C7 relegated and compact size-only; no redundant timing campaign.')
checkpoint('five-local-certificates-and-explicit-admission-blocks');sample('admission-decisions',True);print('Recorded5blocked integration decisions,3scoped stock choices and2arithmetic decisions.',flush=True)
