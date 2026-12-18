"""Immutable descriptive component snapshots, including host-interference qualifications."""
from pathlib import Path
import sys,json,hashlib,statistics as S,math,re,datetime
N=Path(__file__).resolve().parents[1]
assert len(sys.argv)==2 and re.fullmatch('[0-9]{2}',sys.argv[1]);stem='component-PIT-analysis-snapshot-'+sys.argv[1]
assert not (N/(stem+'.json')).exists()
folders=['timing-Win32-Pareto-r2','timing-Win32-Pareto-r3','timing-CPU-guard-r1','timing-IOS-FLAGS-r1','timing-NIC4360-R4-r1']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def quantile(v,q):
 v=sorted(v);j=(len(v)-1)*q;lo=int(math.floor(j));hi=int(math.ceil(j));return v[lo]+(v[hi]-v[lo])*(j-lo)
def stats(v):
 m=S.median(v);return dict(n=len(v),min=min(v),max=max(v),median=m,MAD=S.median(abs(x-m) for x in v),
  IQR=quantile(v,.75)-quantile(v,.25),p05=quantile(v,.05),p95=quantile(v,.95))
profiles=[];ledger=[];not_closed=[]
for folder in folders:
 for p in sorted((N/folder).glob('*/results.json')):
  case=p.parent;r=json.loads(p.read_text());protocol=json.loads((case/'protocol.json').read_text())
  qualification=case/('host-exclusivity-qualification.json' if folder.endswith('r2') else 'host-exit-qualification.json')
  if not qualification.exists():not_closed.append(str(case));continue
  q=json.loads(qualification.read_text())
  if 'results_SHA256' in q:assert q['results_SHA256']==sha(p)
  assert r['run_id']==protocol['run_id'] and r['body_mode']==32 and r['model_only']
  assert r['same_caller_and_body'] and r['captures_outside_timer'] and not r['host_window_visible']
  pairs={name:(old,new,alignment) for name,old,new,alignment in protocol['pairs']}
  assert len(r['rows'])==len(pairs)*48 and len(r['untimed_native_full_state_controls'])==len(pairs)
  hz=r['info']['cpu_hz'];assert hz>0
  for name,(old,new,alignment) in pairs.items():
   for unroll in [1,4,16]:
    rows=[x for x in r['rows'] if x['case']==name and x['unroll']==unroll]
    assert len(rows)==16 and [x['variant'] for x in rows]==[0,1,1,0,1,0,0,1]*2
    assert all(0<x['PIT_ticks']<65535 and x['mode']==32 for x in rows)
    assert len({x['body_address'] for x in rows})==len({x['caller_address'] for x in rows})==len({x['caller_sha256'] for x in rows})==1
    a=[x['PIT_ticks'] for x in rows if x['variant']==0];b=[x['PIT_ticks'] for x in rows if x['variant']==1]
    factor=hz/1193182/protocol['iterations']/unroll;paired=[]
    for k in range(0,16,4):
     group=rows[k:k+4];paired.append((S.mean(x['PIT_ticks'] for x in group if x['variant']==0)-S.mean(x['PIT_ticks'] for x in group if x['variant']==1))*factor)
    ledger.append(dict(bank=folder,cpu=r['cpu'],run_id=r['run_id'],case=name,unroll=unroll,
     old_body_bytes=len(bytes.fromhex(old)),new_body_bytes=len(bytes.fromhex(new)),alignment=alignment,
     old_ticks=stats(a),new_ticks=stats(b),old_minus_new_model_cycles=(S.median(a)-S.median(b))*factor,
     paired_cycle_savings=stats(paired),paired_raw_cycle_savings=paired,
     one_tick_model_cycles_per_operation=factor,empirical_extreme_cycle_difference=[(min(a)-max(b))*factor,(max(a)-min(b))*factor],
     empirical_range_is_not_confidence_interval=True,A_A_control=name.startswith('AA')))
  profiles.append(dict(bank=folder,cpu=r['cpu'],run_id=r['run_id'],source=str(p),results_SHA256=sha(p),
   protocol_SHA256=sha(case/'protocol.json'),micro_image_SHA256=sha(case/'micro.img'),qualification_SHA256=sha(qualification),
   native_controls=len(pairs),raw_samples=len(r['rows']),host_qualification=q,all_samples_retained=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),profiles=profiles,ledger=ledger,not_closed_cases=not_closed,
 statistics='Linear interpolation quantiles, unscaled MAD, ABBA/BAAB 4-slot mean differences. All outliers retained.',
 no_new_statistical_acceptance_threshold=True,CPU_costs_are_emulator_model_not_physical_hardware=True,
 no_whole_API_or_Windows_speedup_measured=True,no_dynamic_Windows_invocation_frequencies=True,
 compact30_two_bytes_are_not_certified_free_space_or_file_shrink=True,new_binary_admissions=0,ISO_disks_modified=False)
(N/(stem+'.json')).write_text(json.dumps(out,indent=2))
for language in ['ES','EN']:
 text=('# Componentes: mediciones descriptivas de 86Box\n\n' if language=='ES' else '# Components: descriptive 86Box measurements\n\n')
 text+=('Valores positivos indican ciclos del modelo ahorrados por operación. No son mediciones de hardware ni rendimiento de Windows. El JSON conserva distribuciones, todos los despliegues, controles A/A, hashes y cualificaciones del anfitrión. La tabla usa despliegue16.\n\n' if language=='ES' else 'Positive values indicate model cycles saved per operation. These are neither physical-hardware nor Windows-throughput measurements. JSON retains distributions, all unroll factors, A/A controls, hashes and host qualifications. Table shows unroll16.\n\n')
 text+='|Bank|CPU|Case|Old-new cycles|\n|---|---|---|---:|\n'
 for x in ledger:
  if x['unroll']==16:text+=f"|{x['bank']}|{x['cpu']}|{x['case']}|{x['old_minus_new_model_cycles']:.4f}|\n"
 text+=('\nLas filas r2 del Am386 tienen solapamiento observado de una VM ajena y son provisionales. Las comprobaciones del anfitrión al inicio y final tampoco certifican por sí solas exclusividad durante todo el intervalo. Se conservan datos y controles, sin convertir el incidente del coordinador en fallo de Windows.\n\nLa variante compacta de30B todavía requiere demostrar entradas y recuperación con sus PC cambiados; sus2bytes no se consideran espacio libre certificado ni reducción del archivo. Sin frecuencia Windows no se calcula beneficio acumulado. Ninguna variante se integra por esta tabla.\n' if language=='ES' else '\nAm386 r2 rows have observed overlap with a foreign VM and remain provisional. Start/end host checks alone do not certify exclusivity over an entire interval. Data and controls are preserved; the coordinator incident is not a Windows failure.\n\nThe compact30 variant still needs entry and changed-PC recovery contracts; its two bytes are neither certified free space nor a file-size reduction. Without Windows invocation counts no accumulated gain is computed. This table admits no binary.\n')
 (N/(stem+'-'+language+'.md')).write_text(text,encoding='utf-8')
print(json.dumps(dict(profiles=len(profiles),samples=sum(x['raw_samples'] for x in profiles),ledger_rows=len(ledger),not_closed=len(not_closed),admissions=0)))
