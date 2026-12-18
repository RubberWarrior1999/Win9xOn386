"""Inclusive Windows frequencies with explicit main-thread attribution limits."""
from pathlib import Path
import json,zlib,struct,collections,hashlib,datetime
S=Path(__file__).resolve().parents[1];E=S.parent;C=E/'windows/me-system-12'
api=json.loads(zlib.decompress((C/'API-first-boot.json.zlib').read_bytes()))
cert=json.loads((C/'API-first-boot-certificate.json').read_text())
assert cert['records']==len(api['records']) and api['metadata']['dropped']==0
binding=json.loads((C/'runtime-binding.json').read_text());parent=binding['parent']['accepted'];fs=parent['FS_self_pointer']
entry=[r for r in api['records'] if r['id']==31 and r['index']==2];assert len(entry)==1 and entry[0]['fs_base']==fs
labels={0:'K32 Increment public',1:'K32 Decrement public',2:'K32 Exchange public',3:'K32 CompareExchange public',5:'K32 ExchangeAdd public',
 8:'K32 Increment native entry',9:'K32 Decrement native entry',10:'K32 CompareExchange native entry',11:'K32 ExchangeAdd native entry',
 16:'K32 Increment stock slow',17:'K32 Decrement stock slow',18:'K32 CompareExchange stock slow',19:'K32 ExchangeAdd stock slow',
 24:'VWIN32 increment/decrement',25:'VWIN32 CompareExchange',26:'VWIN32 ExchangeAdd'}
sites={x['id']:x for x in json.loads((C/'instruction-counter-binding.json').read_text())['sites']}
rows=[];summed=collections.Counter();aborts=collections.Counter();main_public=collections.Counter()
for interval in api['intervals']:
 phase=interval['phase'];rs=[r for r in api['records'] if interval['first_entry_index']<=r['index']<interval['next_entry_index']]
 counts=json.loads((C/f'instruction-counts-phase{phase}.json').read_text())['counts'];assert counts['valid_no_capacity_loss'] and counts['all_buckets_flat_CS']
 stats=[]
 for ident,label in labels.items():
  selected=[r for r in rs if r['id']==ident]
  if not selected:continue
  same=[r for r in selected if r['fs_base']==fs and r['cr3']==parent['CR3']]
  stats.append(dict(id=ident,label=label,entries=len(selected),returned=sum(r['returned']!=0 for r in selected),
    unreadable=sum(r['unreadable']!=0 for r in selected),bound_main_thread_entries=len(same),
    other_or_unbound_context_entries=len(selected)-len(same),
    sum_inclusive_guest_ms=sum(r['return_ms']-r['entry_ms'] for r in selected if r['returned'] and r['return_ms']>=r['entry_ms'])))
  if ident in [0,1,2,3,5]:main_public[ident]+=len(same)
 instructions=[]
 for b in counts['buckets']:
  label=sites[b['id']]['label'];summed[label]+=b['retired_entries'];aborts[label]+=b['aborted_opcode_attempts']
  instructions.append(dict(label=label,CS=b['cs'],CR3=b['cr3'],retired=b['retired_entries'],aborted=b['aborted_opcode_attempts']))
 rows.append(dict(phase=phase,guest_interval_ms=counts['end_guest_ms']-counts['start_guest_ms'],native_cumulative_errors=interval['cumulative_native_errors'],
                  APIs=stats,instructions=instructions))
phase2=next(r for r in rows if r['phase']==2)
assert all(next(x for x in phase2['APIs'] if x['id']==i)['bound_main_thread_entries']==64 for i in [0,1,2,3,5])
assert summed['native-entry CompareExchange']==0
match=summed['matched target store'];compare=summed['VWIN32 0x5a']
assert match==summed['redundant match MOV']<=compare
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),UID=api['UID'],source_certificate=cert,main_thread_FS_base=fs,
 phases=rows,total_instruction_retirements=dict(summed),total_instruction_aborts=dict(aborts),
 main_thread_public_entries={labels[k]:v for k,v in main_public.items()},
 VWIN32_CompareExchange=dict(attempts=compare,matched=match,mismatched=compare-match,
  prior_Am386_PIT_estimate_cycles_saved_compact=2*match,
  estimate_scope='Conditional local estimate for the measured compact30 routine, not an integrated Windows result; branch/integration cost still open',
  admitted=False),
 caveats=['Intervals include other Windows processes and phase ready/journal overhead',
 'FS identifies bound main thread only; other FS contexts are not automatically background because workers belong to this workload too',
 'Kernel VWIN32 FS values cannot be assigned to a user process solely from shared CR3',
 'Inclusive durations overlap and have millisecond quantization; do not sum as exclusive CPU time',
 'No USER/GDI/DIBENG/x87 site frequency collected by these16 instruction counters',
 'Accessories absent in this first cohort; application phase not representative of Calculator or Paint',
 'Me11 installed K32 identity differs from ISO identity; these counts do not validate4KiB restoration'],
 whole_OS_speedup_measured=False,ISO_modified=False)
(S/'Me12-first-cohort-frequency-analysis.json').open('x').write(json.dumps(out,indent=2))
print(json.dumps(dict(main_public=out['main_thread_public_entries'],VWIN32_CompareExchange=out['VWIN32_CompareExchange'],retired=dict(summed),aborted=dict(aborts))))
