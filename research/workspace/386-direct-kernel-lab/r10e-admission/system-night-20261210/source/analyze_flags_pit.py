"""Descriptive immutable snapshots. No retrospective significance/admission rule.
PIT model cycles are not hardware measurements or Windows throughput.
"""
from pathlib import Path
import sys,json,math,statistics as S,hashlib,datetime,re
N=Path(__file__).resolve().parents[1]
assert len(sys.argv)==2 and re.fullmatch('[0-9]{2}',sys.argv[1])
stem='FLAGS-PIT-analysis-snapshot-'+sys.argv[1];assert not(N/(stem+'.json')).exists()
manifest=json.loads((N/'FLAGS-PIT-preparation.json').read_text());contracts={r['name']:r for r in json.loads((N/'FLAGS-contract-matrix.json').read_text())['machine_tests']}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def percentile(v,q):
 a=sorted(v);i=(len(a)-1)*q;lo=int(math.floor(i));hi=int(math.ceil(i));return a[lo]+(a[hi]-a[lo])*(i-lo)
def stats(v):
 m=S.median(v);return {'n':len(v),'min':min(v),'max':max(v),'median':m,
  'MAD':S.median(abs(x-m) for x in v),'IQR':percentile(v,.75)-percentile(v,.25),
  'p05':percentile(v,.05),'p25':percentile(v,.25),'p75':percentile(v,.75),'p95':percentile(v,.95)}
profiles=[];ledger=[];pending=[]
for cpu in manifest['profiles']:
 case=N/'timing-FLAGS-r1'/cpu;path=case/'results.json'
 if not path.exists():pending.append(cpu);continue
 r=json.loads(path.read_text());protocol=json.loads((case/'protocol.json').read_text())
 assert r['run_id']==protocol['run_id'] and r['pinned_emulator_sha256']==manifest['pinned_exe_sha256']
 assert r['body_mode']==32 and r['same_caller_and_body'] and r['captures_outside_timer']
 assert len(r['rows'])==240 and len(r['untimed_native_full_state_controls'])==5
 assert r['info']['cpu_hz']==manifest['profiles'][cpu][1]
 for control in r['untimed_native_full_state_controls']:
  name=control['case'];a,b=control['snapshots'];amask=0xffffffff if name=='AA_SAVE32' else int(contracts[name]['EAX_live_mask'],16)
  fmask=0xcd5 if name=='AA_SAVE32' else int(contracts[name]['arithmetic_flags_live_mask'],16)
  assert a[:7]==b[:7] and ((a[7]^b[7])&amask)==0 and ((a[8]^b[8])&(fmask|0x600))==0
 hz=manifest['profiles'][cpu][1]
 for name,old,new,alignment in manifest['pairs']:
  for unroll in [1,4,16]:
   rows=[v for v in r['rows'] if v['case']==name and v['unroll']==unroll]
   assert len(rows)==16 and [v['variant'] for v in rows]==[0,1,1,0,1,0,0,1]*2
   assert all(0<v['PIT_ticks']<65535 and v['mode']==32 for v in rows)
   assert len({v['body_address'] for v in rows})==1 and len({v['caller_address'] for v in rows})==1 and len({v['caller_sha256'] for v in rows})==1
   a=[v['PIT_ticks'] for v in rows if v['variant']==0];b=[v['PIT_ticks'] for v in rows if v['variant']==1]
   factor=hz/1193182/protocol['iterations']/unroll
   paired=[]
   for k in range(0,16,4):
    group=rows[k:k+4];aa=[v['PIT_ticks'] for v in group if v['variant']==0];bb=[v['PIT_ticks'] for v in group if v['variant']==1]
    paired.append((S.mean(aa)-S.mean(bb))*factor)
   ledger.append({'cpu':cpu,'case':name,'unroll':unroll,'old_bytes':len(bytes.fromhex(old)),
    'new_bytes':len(bytes.fromhex(new)),'old_ticks':stats(a),'new_ticks':stats(b),
    'old_minus_new_model_cycles':(S.median(a)-S.median(b))*factor,
    'paired_ABBA_BAAB_cycle_savings':stats(paired),'paired_raw_cycle_savings':paired,
    'empirical_extreme_cycle_difference':[(min(a)-max(b))*factor,(max(a)-min(b))*factor],
    'empirical_range_is_not_a_confidence_interval':True,'one_PIT_tick_in_cycles_per_operation':factor})
 profiles.append({'cpu':cpu,'run_id':r['run_id'],'source_results':str(path),'results_SHA256':sha(path),
  'protocol_SHA256':sha(case/'protocol.json'),'micro_image_SHA256':sha(case/'micro.img'),
  'native_controls':5,'samples':240,'all_samples_retained':True,
  'A_A_absolute_paired_median_cycles_by_unroll':{str(u):abs(next(v for v in ledger if v['cpu']==cpu and v['case']=='AA_SAVE32' and v['unroll']==u)['paired_ABBA_BAAB_cycle_savings']['median']) for u in [1,4,16]}})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'profiles':profiles,'pending_profiles':pending,
 'ledger':ledger,'statistics':'Linear interpolation quantiles; unscaled MAD; ABBA/BAAB mean differences per4-slot group, median of4 groups.',
 'admission_policy':'Descriptive snapshot. No new statistical acceptance threshold was declared after seeing these data. Module contracts and Windows regressions remain separate mandatory gates.',
 'documented_80386_save_pair_theory':{'PUSHFD':4,'POPFD':5,'LAHF':2,'SAHF':3,'unwrapped_LAHF_SAHF_nominal_saving':4},
 'model_vs_manual_discrepancy':'Am386 bank measures about3 cycles for unwrapped LAHF/SAHF, versus4 from the cited instruction-table sum; opcode model/prefetch costs must be distinguished, not silently equated.',
 'full_service_dispatch_or_Windows_throughput_measured':False,'physical_hardware_measured':False,
 'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/(stem+'.json')).write_text(json.dumps(out,indent=2),encoding='utf-8')
labels={'386':'Am386 DX40','dx2':'Intel486DX2','dx4':'IntelDX4','am5x86':'Am5x86/133','am5x86_160':'Am5x86/160'}
text='# FLAGS: mediciones descriptivas del modelo86Box\n\n'
text+='Los valores positivos son ciclos ahorrados por operación; los negativos son regresiones. USE32, intérprete, mismo cuerpo y llamador por variante,256iteraciones y despliegues1/4/16. La tabla muestra despliegue16; todos los casos,distribuciones y controlesA/A permanecen en el JSON y en los resultados crudos.\n\n'
text+='|Caso|'+ '|'.join(labels[p['cpu']] for p in profiles)+'|\n|---|'+ '|'.join('---:' for p in profiles)+'|\n'
for name,_,_,_ in manifest['pairs']:
 values=[next(v['old_minus_new_model_cycles'] for v in ledger if v['cpu']==p['cpu'] and v['case']==name and v['unroll']==16) for p in profiles]
 text+='|'+name+'|'+'|'.join(f'{x:.3f}' for x in values)+'|\n'
text+='\nEnAm386, ahorrar el guardado exige demostrar AH/OF muertos según el caso. Conservar EAX mediantePUSH/POP elimina el beneficio y produce una regresión en este banco. La secuenciaSETO de conservación aritmética también resulta más lenta. El mismo supuesto no se transfiere a486:los costes medidos cambian por perfil.\n\n'
text+='El ahorro deLAHF/SAHF sin conservarEAX es de≈3ciclos del modelo,frente a4ciclos por la suma de las tablas del [manual80386 LAHF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/LAHF.htm),[SAHF](https://www.ardent-tool.com/CPU/docs/Intel/386/manuals/prref386/SAHF.htm),[PUSHF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/PUSHF.htm) y[POPF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/POPF.htm). Se investigará la diferencia del modelo; no se presenta como dato de hardware.\n\n'
text+='No es una mejora medida deWindows. La vivacidad,las condiciones de pila/memoria y las excepciones siguen pendientes para cada sitio real. No se aplicó ningún binario ni se modificó unaISO. Pendientes:'+(','.join(pending) if pending else 'ninguno en este banco')+'.\n'
(N/(stem+'-ES.md')).write_text(text,encoding='utf-8')
print(json.dumps({'profiles':len(profiles),'samples':sum(p['samples'] for p in profiles),'ledger_rows':len(ledger),'pending':pending,'admissions':0}))
