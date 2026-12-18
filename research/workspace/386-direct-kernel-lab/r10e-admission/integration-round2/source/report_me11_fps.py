"""Publish only after committed combat-counter samples and verified native closure."""
from pathlib import Path
import sys,json,hashlib,datetime,zlib,csv,io
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-11'
sys.path.insert(0,str(E/'source'));from resources import require
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):
    if p.exists():
        b=p.read_bytes();h=hashlib.sha256(b).hexdigest();d=R/'document-history'/(p.name+'.'+h+'.zlib')
        if not d.exists():d.open('xb').write(zlib.compress(b,9))
        assert zlib.decompress(d.read_bytes())==b
    p.write_text(obj if isinstance(obj,str) else json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf-8')
a=read(R/'Me11-FPS-analysis-current.json');j=read(R/'Me11-final-native-journal.json');result=read(C/'results.json')
assert a['target_five_stable_publications_obtained'] and a['native_trial_closed']
assert a['UID']==j['UID']==result['UID']=='b6c909e32ffb44c78c293b3b318f5d7a'
assert j['errors']==0 and j['game_exit_code']==0 and result['native_shutdown_verified'] and result['failure'] is None
assert read(R/'Me11-reference-preservation-after.json')['passed']
scene=read(C/'native-FPS-combat-confirmed.json');assert scene['combat_visually_confirmed']
for tag in ['me-apps-11','fe-appdata-8']:
    q=read(E/'windows'/tag/'disk-checkpoint-closed.json');assert q['reconstruction_byte_for_byte_verified'] and q['native_guest_shutdown']
res=require('Me11-FPS-final-report',1_000_000);stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
samples=[json.loads(s)for s in(E/'resource-samples.jsonl').read_text().splitlines()if s.strip()]
start=next(n for n,s in enumerate(samples)if s['label']=='Me11-FPS-preparation');scoped=samples[start:]
storage={'UTC':stamp,'initial_SSD_free_bytes':scoped[0]['SSD_free_bytes'],'final_SSD_free_bytes':res['SSD_free_bytes'],
 'minimum_sampled_SSD_free_bytes':min(s['SSD_free_bytes']for s in scoped),
 'initial_project_allocated_bytes':scoped[0]['session_allocated_bytes'],'final_project_allocated_bytes':res['session_allocated_bytes'],
 'peak_sampled_project_allocated_bytes':max(s['session_allocated_bytes']for s in scoped if 'session_allocated_bytes'in s),
 'Me11_project_net_growth_bytes':res['session_allocated_bytes']-scoped[0]['session_allocated_bytes'],
 'cumulative_R10e_growth_bytes':res['growth_bytes'],'largest_current_files':res['largest_new_files'],
 'no_new_full_RAW_pair':True,'shared_SSD_changes_not_attributed_to_project':True}
put(R/'Me11-storage-final.json',storage)
data=a['stable_combat_samples_after_transition'];native=sorted(set(a['native_integer_FPS_values']))
mean=a['same_internal_counter_weighted_rate'];lo=a['same_internal_counter_fractional_min'];hi=a['same_internal_counter_fractional_max']
texttable='| # | Counter | Count | Window (ms) | Count/s |\n|---|---:|---:|---:|---:|\n'
texttable+=''.join(f"| {n} | {v['native_FPS_integer']} | {v['internal_dispatch_count']} | {v['elapsed_ms']} | {v['same_counter_fractional_rate']:.6f} |\n"for n,v in enumerate(data,1))
table=io.StringIO(newline='');w=csv.writer(table);w.writerow(['producer_index','clock_start_ms','clock_end_ms','dispatches','interval_ms','native_integer_FPS','same_counter_unrounded_rate'])
for v in data:w.writerow([v['producer_index'],v['clock_start_ms'],v['clock_end_ms'],v['internal_dispatch_count'],v['elapsed_ms'],v['native_FPS_integer'],v['same_counter_fractional_rate']])
put(R/'Me11-FPS-windows.csv',table.getvalue())
old=read(R/'Me10-retrospective-counter-windows.json')
es=f'''# FPS de Street Chaves en Am386 DX-40

UTC: {stamp}

El campo entero original que alimenta «FPS=» registró {native}. La tasa sin redondear del mismo contador fue **{mean:.6f} por segundo**, con un intervalo observado de {lo:.6f} a {hi:.6f}. Se aceptaron {len(data)} ventanas de combate posteriores a la transición: {a['total_internal_dispatches']} llamadas y {a['total_native_interval_ms']} ms del reloj nativo. El promedio pondera por la duración de cada ventana.

Configuración: 86Box7.0, Am386 DX-40, coprocesador387,32MB, Cirrus GD5422 ISA, escritorio640×480×8 y juego en ventana400×300. Chaves.exe conserva su hash original. El contador mide despachos de TDXTimer por winmm.timeGetTime; no es una medición independiente de fotogramas presentados. Los tiempos de espera del controlador y la velocidad real del anfitrión no se convierten en FPS del invitado. Quake no se probó.

Se leyó el campo TDXTimer+28h después de demostrar que +40h coincidía con el tick del productor. El código original en446B06 conserva EAX=recuento×1000, EBP=intervalo, EBX=tick y ESI=temporizador;446B1B publica el resultado de x87 FISTP. Se verificaron bytes originales, contexto Ring3/USE32, identidad FS/CR3, Sender, VMT, base DS y accesos originales completados, permisos PDE/PTE, actualización terminada y ausencia de registros descartados. Las lecturas con PDE no presente quedaron pendientes, sin reparar páginas ni convertirlas en fallos de Windows; se conserva FPS-read-pending.json. Las lecturas fueron físicas y de sólo lectura bajo el CR3 capturado, sin llamadas al invitado, trampas de depuración, reparaciones de páginas ni modificaciones del juego. Se descartó la primera publicación después de entrar en combate y se exigieron ventanas consecutivas.

{texttable}
Como suplemento separado, los registros cerrados de Me10 permitieron reconstruir {old['window_count']} ventanas antiguas: {old['weighted_unrounded_internal_rate']:.6f}/s. El campo entero no había sido capturado en ese caso. No se mezclan esas muestras con las nuevas ni se presenta la comparación como un A/B de imágenes iniciales idénticas.

El controlador inicial emitió la orden no admitida ml off a0ms; la siguiente versión omitía la puerta w9f_enabled. Se preservan ambos defectos y sus períodos sin observación, que no son fallos de Windows ni pruebas de ausencia de ejecución. Se conservó la misma VM21536; sólo se sustituyó el controlador y se verificó el auxiliar con UID nuevo y las fases nativas ya completadas. No se reinició Windows ni se volvió a lanzar el juego para esas recuperaciones.

Esc cerró el juego con código0; el auxiliar registró cero errores y Windows completó el apagado nativo. La única VM y su controlador quedaron cerrados. Los dos discos privados tienen certificados de delta y reconstrucción completa byte a byte, sin nuevas copias RAW. Las ISO, las referencias Strict y los discos maestros pasaron la auditoría final. Cero optimizaciones nuevas de Windows se integraron.

SSD libre inicial {storage['initial_SSD_free_bytes']} bytes; final {storage['final_SSD_free_bytes']}; mínimo muestreado {storage['minimum_sampled_SSD_free_bytes']}. Crecimiento neto de Me11 {storage['Me11_project_net_growth_bytes']} bytes; máximo total del proyecto muestreado {storage['peak_sampled_project_allocated_bytes']}. Los archivos mayores y sus rutas están en Me11-storage-final.json; el par RAW es reutilizado. Los cambios del almacenamiento compartido de otros proyectos no se atribuyen a esta prueba.

Evidencia: Me11-FPS-analysis-final.json, Me11-FPS-windows.csv, Me11-counter-static-contract.json, Me11-final-native-journal.json y Me11-checkpoint-05-final.json. Los datos sin redondear y las capturas originales quedan separados de las estimaciones teóricas de ciclos del proyecto. Las ISO no se reconstruyeron y las pruebas fueron sin ventanas visibles.
'''
en=f'''# Street Chaves FPS on Am386 DX-40

UTC: {stamp}

The original integer field feeding FPS= recorded {native}. The same counter's unrounded rate was **{mean:.6f} per second**, ranging from {lo:.6f} to {hi:.6f}. {len(data)} post-transition combat windows were accepted: {a['total_internal_dispatches']} dispatches in {a['total_native_interval_ms']} native clock milliseconds. The aggregate is duration-weighted.

Configuration: 86Box7.0, Am386 DX-40,387coprocessor,32MB,Cirrus GD5422 ISA,640×480×8 desktop and400×300 game window. Chaves.exe retains its original hash. TDXTimer measures dispatches against winmm.timeGetTime, not independently verified presented frames. Controller holds and host wall-clock throughput are not guest FPS. Quake was not tested.

TDXTimer+28h was read only after +40h matched the producer tick. Original446B06 retains EAX=count×1000,EBP=interval,EBX=tick,ESI=timer;446B1B publishes the x87 FISTP result. Original code, Ring3/USE32,FS/CR3,Sender,VMT,DS base/completed original accesses,PDE/PTE permissions, committed publication and uncensored records were checked. Nonpresent-PDE reads remained pending, without page repair or Windows-failure classification; FPS-read-pending.json is preserved. Physical reads used the captured CR3 without guest calls, debugger traps, page repair or game changes. The first post-combat publication was excluded; consecutive windows were required.

{texttable}
As a separate supplement, closed Me10 records reconstruct {old['window_count']} older windows at {old['weighted_unrounded_internal_rate']:.6f}/s; its integer field had not been captured. Those data are not pooled with this run or treated as an identical-initial-image A/B.

The initial controller used unsupported ml off at0ms; its successor omitted the w9f_enabled observer gate. Both defects and uncaptured intervals are retained as instrumentation results, not Windows failures or execution negatives. The same VM21536 was preserved; only the controller was replaced, and the fresh signed helper/completed native phases were revalidated. Those recoveries did not reboot Windows or relaunch the game.

Original Esc exited0; the helper recorded zero errors, native Windows shutdown was verified and the sole VM/controller closed. Both private disks have exact deltas with full byte-by-byte reconstruction checks; no additional RAW pair was created. ISOs,Strict references and master disks passed the final audit. No new Windows optimizations were integrated.

Initial SSD free {storage['initial_SSD_free_bytes']} bytes; final {storage['final_SSD_free_bytes']}; sampled minimum {storage['minimum_sampled_SSD_free_bytes']}. Me11 net growth {storage['Me11_project_net_growth_bytes']} bytes; peak sampled whole-project allocated bytes {storage['peak_sampled_project_allocated_bytes']}. Largest files/paths are in Me11-storage-final.json; the RAW pair was reused. Other projects' shared-storage changes are not attributed to this trial.

Evidence: Me11-FPS-analysis-final.json,Me11-FPS-windows.csv,Me11-counter-static-contract.json,Me11-final-native-journal.json andMe11-checkpoint-05-final.json. Native data and captures remain separate from theoretical cycle estimates. No ISOs were rebuilt; all tests ran without visible windows.
'''
assert not(R/'Me11-FPS-analysis-final.json').exists()
(R/'Me11-FPS-analysis-final.json').open('x').write(json.dumps(a,indent=2))
for language,body in [('ES',es),('EN',en)]:put(R/f'Me11-FPS-{language}.md',body)
state=read(R/'CURRENT-STATE.json');state.update(UTC=stamp,active_VM=None,controller_closed=True,latest_checkpoint='Me11-checkpoint-05-final.json',latest_closed_trial='me-apps-11',new_native_FPS_integer_values=native,new_internal_counter_unrounded_rate=mean,controller_session=None,next_action='User-requested native FPS measurement complete. Preserve current Me11/data8 exact checkpoints; broader R10e contracts remain open.',resources=storage)
put(R/'CURRENT-STATE.json',state)
queue=read(R/'RESEARCH-QUEUE.json');queue.update(UTC=stamp,active_VM=None,active_controller=None,latest_closed_trial='me-apps-11')
for task in queue['tasks']:
    if task['id']=='me11-native-FPS':task.update(state='native-counter-measured-and-native-shutdown-verified',next='Preserve original counter/raw-window data; no Quake or independent presentation-rate claim.')
put(R/'RESEARCH-QUEUE.json',queue)
with(E/'CURRENT-STATE.md').open('a',encoding='utf-8')as f:f.write(f'\n\n## {stamp} — Me11 FPS complete\nNative integer counter{native}; unrounded same-counter rate{mean:.6f}/s over{len(data)} committed combat windows. Original Esc exit0/helpererrors0/native OS shutdown verified. OneVM/controller closed, exact disk checkpoints retained, protected references/ISOs pass. See integration-round2/Me11-FPS-ES.md. R10e optimization contracts remain open.\n')
pins=[R/'Me11-FPS-analysis-final.json',R/'Me11-FPS-windows.csv',R/'Me11-FPS-ES.md',R/'Me11-FPS-EN.md',R/'Me11-counter-static-contract.json',R/'Me11-final-native-journal.json',R/'Me11-final-native-journal.zlib',R/'Me11-reference-preservation-after.json',R/'Me11-storage-final.json',R/'Me10-retrospective-counter-windows.json',Path(__file__),R/'source/analyze_me11_fps.py',R/'source/analyze_me11_fps_r2.py',R/'Me11-counter-segment-analysis-revision.json',R/'source/run_application_r7_fps_r3.py',C/'FPS-timer-states.jsonl',C/'API-final.json',C/'results.json',C/'final.png',C/'native-FPS-combat-confirmed.json']
pins+=[E/'windows'/t/'disk-checkpoint-closed.json'for t in ['me-apps-11','fe-appdata-8']]
pins += [R/'Me11-checkpoint-04-combat-counter.json',R/'Me11-checkpoint-04-resolution.json',R/'Me11-checkpoint-completion-recovery.json',R/'source/complete_me11_data_checkpoint.py',R/'source/checkpoint_me11_native_shutdown.py',C/'native-Esc-exit-request.json']
pins += [C/'API-entry-events.jsonl',C/'counter-armed.json',C/'FPS-read-pending.json',
 C/'native-FPS-combat-before-measurement.png',C/'native-FPS-combat-after-measurement.png',
 C/'native-FPS-desktop-after-Esc.png',C/'native-Esc-desktop-observed.json',C/'86box.cfg',
 R/'Me11-FPS-analysis-combat-certificate.json',R/'Me11-controller-recovery-01.json',R/'Me11-controller-recovery-02.json',R/'guest-apps-r7/build.json']

dest=R/'Me11-checkpoint-05-final.json';assert not dest.exists();dest.open('x').write(json.dumps({'UTC':stamp,'UID':a['UID'],'native_integer_values':native,'same_counter_unrounded_rate':mean,'native_shutdown_verified':True,'ISO_modified':False,'R10e_complete':False,'files':{str(p.relative_to(E)):sha(p)for p in pins}},indent=2))
print(json.dumps({'native_counter_values':native,'same_counter_unrounded_rate':mean,'samples':len(data),'reports_ES_EN':True,'native_shutdown':True,'ISO_unchanged':True}))
