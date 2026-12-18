"""Read-only consolidation of existing evidence; never a new binary approval."""
from pathlib import Path
import collections, datetime, hashlib, json
N=Path(__file__).resolve().parents[1]
E=N.parent; P=E.parent
def read(rel): return json.loads((P/rel).read_text(encoding='utf-8-sig'))
def pin(rel):
 p=P/rel
 return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
catalog=read('r9-maximum-performance/catalog/candidates.json')
priority=read('r10-performance-integration/priority-catalogue.json')
priority_ids={x['id'] for x in priority['selected_records']}
rows=[]
for c in catalog['candidates']:
 proof=c['proof']; site=c['site']; profiles=c.get('CPU_profiles',{})
 rows.append({'id':c['id'],'family':'arithmetic/boolean/LEA',
  'aliases':c['aliases'],'module_sha256':c['source_module_sha256'],
  'site':{'block':site['block'],'object':site.get('object'),'mode':site['mode'],
          'start':site['parts'][0]['address'],'bytes_original':''.join(c['original_parts']),
          'bytes_alternative':''.join(c['alternative_parts'])},
  'mathematics':{'result':proof.get('equivalence'),'scope':'local endpoint and declared observation masks only',
                 'preconditions':c.get('preconditions'),'observations':c.get('observations')},
  'registers_and_flags':{'live_GPR_masks':proof.get('live_GPR_masks',proof.get('live_register_masks')),
                       'live_flags':proof.get('live_flags'),
                       'undefined_effects':proof.get('undefined_effects_requiring_liveness')},
  'memory':{'access_equivalence':'not globally certified by local endpoint proof',
            'fault_recovery':site.get('continuation_liveness',{}).get('exception_precondition')},
  'atomicity_interrupts':'not inferred from arithmetic equivalence; requires actual instruction and caller contract',
  'debugging':'Performance permits changed TF boundaries; debugger operation and functional exceptions remain mandatory',
  'entries':{'evidence':site.get('entry_evidence'),'all_indirect_closed':False},
  'relocations':{'overlap_in_recorded_site':site.get('relocation_overlap'),'global_references_closed':False},
  'measurements':profiles,'frequency':site.get('execution_frequency'),
  'priority_22':c['id'] in priority_ids,'remaining_gates':c.get('remaining_gates',[]),
  'integration_approved':False,'new_approval_claimed':False})
families=[
 ('DIBENG-09C3','25-byte fast variant; retain compact IMUL -6 and ADD+LEA on Pareto front',
  'r10e-admission/integration-round2/DIBENG-obligation-decision.json',
  ['FS code-reader/copy alias exclusion','slot57/59/5D callback-lifetime and writer invariant','actual FE fault-handler recovery for changed read PCs']),
 ('P5','shared generated-code templates and format/header provenance',
  'r10e-admission/integration-round2/P5-header-copy-alias-proof.json',
  ['actual caller segment and copy aliases','all descriptor initializers and format paths','fault/MMIO/lifetime/publication contracts','486 regression excluded from native profile']),
 ('P3','conditional second-read proof, not universal restart contract',
  'r10e-admission/integration-round2/source/prove_p3_second_read.py',
  ['actual FE fault recovery','banked-memory restart','DF=1 negative remains rejected']),
 ('P1','74-byte source with only64 bytes of copy-time capture',
  'r10e-admission/integration-round2/OBSERVER-COVERAGE-NEXT.json',
  ['last10 bytes lack copy-time evidence','observer-validity revision and full generated-block coverage']),
 ('DIBENG-2194','17-to16-byte arithmetic alternative',
  'r10-performance-integration/DIBENG-2194-integration-audit.json',
  ['all live entries/references/NE fixups','fetch/fault recovery and safe byte reuse','private Windows A/B after full contract'])]
family_rows=[]
for ident,scope,rel,gates in families:
 family_rows.append({'id':ident,'scope':scope,'evidence':pin(rel),
                     'remaining_gates':gates,'integration_approved':False})
kernel=read('r10b-sign-hybrid-audit/kernel-contracts.json')
for s in kernel['sites']:
 family_rows.append({'id':s['site'],'family':'kernel CAS reintegration',
  'source_module':s['source_module'],'source_sha256':s['source_sha256'],
  'original_hex':s['original_loop_hex'],'alternative_hex':s['inline_hex'],
  'normal_tests':s['normal_all_GPR_flags_live_stack_memory_pairs'],
  'generic_NMI_counterexample_count':len(s.get('NMI_counterexamples',[])),
  'actual_stock_Me_NMI_writer_proven':False,
  'remaining_gates':['reachable installed NMI/private-hook/debugger/alias writer exclusion',
   'initialization, memory and fault recovery','shared load-time CPU selection and reference closure',
   'full-dispatch timing and actual caller frequency'],
  'integration_approved':False})
out={'created_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'scope':{'98fe':'stock and private evidence available','98se':'stock available; installed test disk absent',
          'me':'stock and current closed Me11 private disk available','95':'no project media identified; no compatibility claim'},
 'sources':[pin(x) for x in ['r9-maximum-performance/catalog/candidates.json',
  'r10-performance-integration/priority-catalogue.json','r10b-sign-hybrid-audit/kernel-contracts.json',
  'r10b-sign-hybrid-audit/NMI-reachability.json']],
 'counts':{'catalogue_variants':len(rows),'priority_22':sum(r['priority_22'] for r in rows),
  'local_equivalence_results':dict(collections.Counter(r['mathematics']['result'] for r in rows)),
  'additional_family_records':len(family_rows),'new_integrations_approved':0},
 'ranking_policy':'Prioritize existing22 measured/local-proved alternatives and smallest unresolved obligations; no unknown coefficient is zero or fabricated.',
 'catalogue':rows,'families':family_rows}
(N/'consolidated-contract-inventory.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
(N/'CONTRACT-INVENTORY-ES.md').write_text('# Inventario consolidado\n\n'
 +json.dumps(out['counts'],ensure_ascii=False,indent=2)+'\n\n'
 +'Los resultados SMT son locales, con sus máscaras y precondiciones. No certifican por sí solos entradas indirectas, recuperación de fallos, concurrencia ni integración. Las 22 alternativas prioritarias se conservan como tales; no se fabrican frecuencias.\n\n'
 +'Me y FE conservan evidencia privada; SE carece de disco instalado. No se identificó material de Windows95. Las seis reintegraciones CAS tienen controles normales positivos y contraejemplos NMI genéricos, sin escritor NMI real de Me demostrado.\n\n'
 +'## Familias y próxima obligación\n\n'
 +'\n'.join('- **'+f['id']+'**: '+'; '.join(f['remaining_gates']) for f in family_rows)+'\n',encoding='utf-8')
print(json.dumps(out['counts']))
