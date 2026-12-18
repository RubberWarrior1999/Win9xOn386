from pathlib import Path
import json,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r6');rows=[];groups=[];counter=collections.Counter();core={'mov','movzx','movsx','lea','and','or','xor','not','neg','add','adc','sub','sbb','cmp','test','inc','dec','shl','sal','shr','sar','rol','ror','rcl','rcr','shld','shrd','xchg','imul','mul','bt','bts','btr','btc','clc','stc','cmc','cld','std','lahf','sahf','cwde','cbw','cdq','cwd','nop'}
for path in (P/'bswap-pairs').glob('*.json'):
 if len(path.stem)!=64:continue
 r=json.loads(path.read_text());names=sorted({a['name']for a in r['aliases']})
 for s in r['pairs']:
  extra=[i for i in s['sequence'][1:-1]if i['instruction'].split()[0]not in core and not i['potential_exception_checkpoint']]
  if extra:rows.append({'sha256':r['sha256'],'modules':names,'block':s['block'],'address':s['address'],'additional_possible_faults_or_386_unsupported_instructions':extra,'decision':'Rejected/unresolved: original unsupported ISA emulation, #UD/#NM/#MF/privilege/debug contexts require proof, not only memory faults.'})
  if len(s['all_BSWAPs_in_bounded_straight_line'])>=3:groups.append({'sha256':r['sha256'],'modules':names,'block':s['block'],'window_start':s['address'],'BSWAP_addresses':s['all_BSWAPs_in_bounded_straight_line'],'boundary_confirmed':s['boundary_confirmed'],'decision':'Not fused; overlapping bounded group window, not an independent approved site.'})
  counter['same_register_confirmed_pairs']+=bool(s['same_register']and s['boundary_confirmed'])
  counter['adjacent_pairs_confirmed']+=bool(s['kind']=='adjacent cancellation'and s['boundary_confirmed'])
report={'three_or_more_BSWAP_group_windows':len(groups),'groups':groups,'additional_unknown_or_unsupported_instruction_windows':len(rows),'exception_review':rows,**counter,'new_pair_fusions_integrated':0,'all_operation_helpers_retained':True,'scope':'Second conservative review supplements the memory-fault scan. Group windows overlap and raw linear decoding is not executable reachability. SIMD/x87/other unsupported instructions cannot be treated as nonfaulting register arithmetic on a 386.'}
(P/'BSWAP-pair-review-final.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k not in ['groups','exception_review']}),flush=True)
