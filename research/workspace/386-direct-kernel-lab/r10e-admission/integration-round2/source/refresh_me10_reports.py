"""Publish the closed Am386 trial, preserving older reports and evidence."""
from pathlib import Path
import json, hashlib, zlib, datetime, sys, re
E = Path(__file__).resolve().parents[2]
R = E/'integration-round2'; C = E/'windows/me-apps-10'
sys.path.insert(0, str(E/'source'))
from resources import require
stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
UID = '422b1d819165bca5d22f0be982f1cd73'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def preserve(p):
    if not p.exists(): return None
    b=p.read_bytes(); h=hashlib.sha256(b).hexdigest()
    d=R/'document-history'/(p.name+'.'+h+'.zlib')
    if not d.exists(): d.open('xb').write(zlib.compress(b,9))
    assert zlib.decompress(d.read_bytes())==b
    return str(d.relative_to(E))
def put(p, obj):
    preserve(p)
    p.write_text(obj if isinstance(obj,str) else json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf-8')
def new(p,obj):
    with p.open('x',encoding='utf-8') as f:
        f.write(obj if isinstance(obj,str) else json.dumps(obj,indent=2,ensure_ascii=False))

assert not (R/'Me10-validation-checkpoint-08-final.json').exists()
result=read(C/'results.json'); native=read(R/'Me10-final-native-journal.json')
game=read(C/'native-Am386-gameplay-observed.json')
scope=read(R/'Me10-instrument-scope-reconciliation.json')
protected=read(R/'Me10-reference-preservation-after.json')
coin=read(R/'Me10-native-coin-PCM-1s.json'); music=read(R/'Me10-native-battle-music-PCM-1s.json')
assert result['UID']==native['UID']==game['UID']==UID
assert result['native_shutdown_verified'] and result['failure'] is None
assert native['game_exit_code']==0 and native['errors']==0 and native['no_observed_exit_error_with_uncensored_API']
assert game['user_control_positive'] and protected['passed']
assert scope['qualified_retained_objects']==2048 and not scope['failed_accounting_objects']
closed={tag:read(E/'windows'/tag/'disk-checkpoint-closed.json') for tag in ['me-apps-10','fe-appdata-7']}
assert all(x['reconstruction_byte_for_byte_verified'] and x['native_guest_shutdown'] for x in closed.values())
archive=C/'API-HISTORY-ARCHIVE.json'
assert read(archive)['last_full_verification_UTC']
new(R/'Me10-API-HISTORY-ARCHIVE-final.json',read(archive))
resources=require('Me10-final-reports-and-closed-checkpoint',1_000_000)
samples=[json.loads(x) for x in (E/'resource-samples.jsonl').read_text().splitlines() if x.strip()]
baseline=read(E/'resource-baseline.json'); allocated=[x['session_allocated_bytes'] for x in samples if 'session_allocated_bytes' in x]
storage={'UTC':stamp,'scope':'Cumulative R10e; shared SSD changes are not attributed to this project.',
 'initial_SSD_free_bytes':baseline['SSD_free_bytes'],'current_SSD_free_bytes':resources['SSD_free_bytes'],
 'minimum_sampled_SSD_free_bytes':min(x['SSD_free_bytes'] for x in samples),
 'initial_project_allocated_bytes':baseline['initial_session_allocated_bytes'],
 'current_project_allocated_bytes':resources['session_allocated_bytes'],'current_growth_bytes':resources['growth_bytes'],
 'peak_sampled_project_allocated_bytes':max(allocated),
 'peak_sampled_growth_bytes':max(allocated)-baseline['initial_session_allocated_bytes'],
 'largest_current_files':resources['largest_new_files'],'no_new_full_RAW_pairs':True,
 'Me10_closed_measurement':True,'whole_R10e_research_complete':False}
put(R/'STORAGE-CURRENT.json',storage)

first=read(C/'profile-snapshot-59a937944f8cd3a9.json')
last=read(C/'profile-snapshot-35575fe4f9130346.json')
assert first['UID']==last['UID']==UID and first['stats']['overflow']==last['stats']['overflow']==0
def keyed(x): return {(s['module'],s['segment'],s['offset']):s['qualified_entries'] for s in x['sites']}
aa,bb=keyed(first),keyed(last)
frequency={'UID':UID,'UTC':stamp,'from_ms':first['stats']['ms'],'to_ms':last['stats']['ms'],
 'scope':'Interval includes menu interaction, loading, selection and early combat; not gameplay-only or FPS.',
 'no_counter_reset':True,'profiler_overflow':0,
 'rows':[{'module':k[0],'segment':k[1],'offset':hex(k[2]),'from_qualified_entries':aa[k],
          'to_qualified_entries':bb[k],'difference':bb[k]-aa[k]} for k in aa if bb[k]!=aa[k]],
 'no_all_calls_or_whole_function_completion_claim':True,'Windows_cycle_savings_measured':None}
new(R/'Me10-qualified-driver-interval.json',frequency)
summary={'UTC':stamp,'UID':UID,'CPU':'Am386DX40','video':'Cirrus GD5422 ISA',
 'native_display_before_and_after_game':[640,480,8,1],'display_query_during_combat':False,
 'menu_selector_live_combat_and_player_jump_confirmed':True,
 'unambiguous_player_attack_certified':False,'full_round_completed':False,
 'native_coin_and_battle_music_PCM_positive':True,'physical_speaker_output_claimed':False,
 'native_Esc_game_exit_code':0,'native_helper_errors':0,'observed_close_dialogs':[],
 'native_Windows_shutdown_verified':True,'controller_closed':True,'active_VM':None,
 'game_and_Windows_binaries_preserved':True,'protected_reference_audit_passed':True,
 'new_Windows_optimizations':0,'ISO_modified':False,'FPS_measured':None,'Quake_comparison_measured':False,
 'performance_AB_with_identical_initial_disks':False,'whole_R10e_complete':False,
 'remaining_contracts':['P5 full flags/alias/publication/lifetime/fault guarantees',
   'DIBENG09C3 external readers/copy aliases, writer/callback coverage and actual fault recovery',
   'P1 final ten copy-time source bytes and observer validity evidence',
   'P3 actual FE handler recovery and banked-memory behavior'],
 'reproduction':'Use immutable disk-checkpoint-closed.json and verified deltas with their exact frozen bases. Do not regenerate deleted historical images or installation media.'}
new(R/'Me10-functional-validation-scope.json',summary)

es=f'''# Chaves en Windows Me sobre Am386: validación cerrada

UTC: {stamp}

La ventana blanca/negra inicial fue transitoria en esta ejecución. El juego original terminó su inicialización y conversión de imágenes, presentó el menú y respondió a los controles sin modificar Chaves.exe. FormCreate retornó a 699896 ms emulados; la primera entrada observada al temporizador fue a 1130771 ms y el menú se capturó a 1133701 ms. Estos tiempos pertenecen a esta ejecución instrumentada, no son un benchmark de arranque ni una prueba de que toda espera tenga la misma causa.

Se confirmaron menú de vídeo, introducción, selector completo de Chaves y combate real contra Quico con escenario, HUD, colisiones y temporizador 90→87. Up después de VEM produjo un salto visible. Se enviaron V y C, pero no se certifica una animación inequívoca de ataque del jugador. No se terminó una ronda ni una partida completa.

Configuración: Am386 DX-40, 32 MB, ASUS ISA-386C, Cirrus GD5422 ISA y SB16 PnP. GetDeviceCaps confirmó 640×480, 8 bits por píxel y un plano antes y después del juego; no es una consulta tomada durante el combate. El juego utilizó una ventana de 400×300. Helper y juego obtuvieron su IID real de IDirectDraw4 con S_OK y puntero no nulo, con proveedor y llamador calificados.

Audio nativo confirmado: PCM estéreo de 48 kHz de la ficha y de la música de combate, 48000 fotogramas por captura, con 14436 y 94550 muestras no nulas. RMS −41,62 y −29,75 dBFS respectivamente; Play y el bucle de música devolvieron S_OK con huellas verificadas. La captura es anterior a la ganancia silenciada del anfitrión, sin síntesis ni normalización. No se afirma salida por altavoces físicos.

Esc devolvió el escritorio a 1722895 ms emulados. GetExitCodeProcess informó 0 y el helper nativo registró cero errores. No hubo MessageBox observado en el cierre y el registro API no descartó entradas. El observador instalado antes de Esc no registró FormClose, mientras registró 99 entradas al getter de la lista de sonidos. El error original «List index out of bounds (1)» observado con Alt+F4 en Me9/Cx486DLC se conserva; Esc es una ruta original diferente, coherente con el análisis estático, y no constituye una corrección universal del juego. Windows completó el apagado nativo y el controlador y la VM quedaron cerrados normalmente, sin End Task, reinicios ni terminación forzada.

No se midieron FPS de Chaves ni se probó Quake en esta configuración. El contador frames de 86Box y las entradas al temporizador no son fotogramas completos del juego. El ejecutable contiene una referencia FPS= que lee DXTimer1+28h, pero no se capturó el valor ni se certificó su productor. No se estima un número a partir del reloj del combate. Véase Me10-FPS-evidence-scope.json.

El intervalo calificado entre menú y combate temprano registró 659 entradas adicionales a CIRRUS 1:048E, 661 a CIRRUS 1:0023 y 12835 a DIBENG 3:2194. Incluye selección y carga; no son frecuencias exclusivas del combate, fotogramas ni invocaciones completas demostradas. El análisis de 2048 objetos retenidos reconcilia 47036049 instrucciones retiradas y 1107 abortadas; los 1107 fallos de página retenidos mostraron retorno y reintento. Hubo 503 objetos descartados. La familia P5 existente aparece en 585 sitios, con 701 inicios de store retirados; no son candidatos nuevos ni una optimización admitida. Las frecuencias de generación y ejecución y los límites de retención permanecen separados.

Me9 y Me10 constituyen una comparación funcional: el estado del disco avanzó y R6 añade telemetría. No hay un A/B con imágenes iniciales idénticas ni una mejora de rendimiento de Windows medida. Cero optimizaciones nuevas de Windows y cero cambios de ISO en esta ronda. La auditoría final verificó los 15 archivos protegidos, dos streams Strict y dos discos congelados. Los contratos completos de P5, P1, P3 y DIBENG siguen abiertos.

Los dos discos privados actuales se conservaron con deltas de 64 KiB y reconstrucción completa comprobada byte a byte: Me10 {closed['me-apps-10']['target_sha256']} y datos7 {closed['fe-appdata-7']['target_sha256']}. El segundo volumen se usó como datos dentro de Me, no valida un arranque de FE. Los certificados cerrados indican las bases exactas y los hashes de los packs. No se creó otro par RAW ni se regeneraron ISO o discos históricos. Los 14 exports API históricos ocupan 2563233 bytes comprimidos frente a 74140290 originales, verificados sin pérdida; el índice final y la receta permiten restaurar una evidencia individual.

Almacenamiento acumulado R10e: SSD inicial {storage['initial_SSD_free_bytes']} bytes, final muestreado {storage['current_SSD_free_bytes']}, mínimo muestreado {storage['minimum_sampled_SSD_free_bytes']}. Crecimiento actual {storage['current_growth_bytes']} bytes; máximo crecimiento muestreado {storage['peak_sampled_growth_bytes']}. Los archivos mayores son el par RAW reutilizado, seguido de los ejecutables del observador; sus tamaños y rutas constan en STORAGE-CURRENT.json. Los cambios del espacio compartido de otros proyectos no se atribuyen a esta investigación.

Evidencia: Me10-validation-checkpoint-08-final.json, Me10-functional-validation-scope.json, Me10-final-native-journal.json, Me10-qualified-driver-interval.json y los informes PCM. Las revisiones anteriores permanecen por hash en document-history/*.zlib; los certificados Me9 cerrados permanecen intactos. Todas las pruebas fueron sin ventanas visibles. Las instrucciones globales y de proyecto actualizadas se leyeron sin duplicar experimentos.
'''
en=f'''# Chaves on Windows Me and Am386: closed validation

UTC: {stamp}

The initial white/black window was transient in this run. The unchanged original game completed initialization and image conversion, displayed its menu and responded to controls. Original FormCreate returned at 699896 emulated ms; the first observed timer entry was at 1130771 ms and the menu was captured at 1133701 ms. These are instrumented-run timestamps, not a startup benchmark or proof that every delay has the same cause.

Video menu, introduction, full Chaves character selector and actual Chaves/Quico combat were confirmed, including stage, HUD, collisions and timer progression 90→87. Up after VEM produced a visible player jump. V and C were sent, but no unambiguous player attack animation is certified. No full round or match was completed.

Hardware: Am386 DX-40, 32 MB, ASUS ISA-386C, Cirrus GD5422 ISA and SB16 PnP. Native GetDeviceCaps reported 640×480, 8 bits per pixel and one plane before and after the game; this was not sampled during combat. The game used a 400×300 window. Helper and game obtained their actual IDirectDraw4 IID with S_OK and nonnull pointers, with qualified provider and caller fingerprints.

Native game audio is confirmed: unmodified 48 kHz stereo PCM for coin and battle music, 48000 frames each, with 14436 and 94550 nonzero samples. RMS was −41.62 and −29.75 dBFS respectively. Qualified Play and loop-music calls returned S_OK. Capture precedes the muted host gain, without synthesis or normalization. Physical speaker output is not claimed.

Original Esc returned to the desktop by 1722895 emulated ms. Native GetExitCodeProcess reported 0; the helper recorded zero errors. No close-time MessageBox was observed and the API ledger dropped no records. The watch armed before Esc observed no FormClose entries and 99 sound-list getter entries. The original Me9/Cx486DLC Alt+F4 List index out of bounds (1) error remains preserved. Esc follows a different original path, consistent with static analysis; this is not a universal game fix. Native Windows shutdown was verified, then the sole controller and VM closed normally, without End Task, reset or forced termination.

Game FPS was not measured; Quake was not tested on the same setup. 86Box frames and timer callbacks are not completed game frames. Original code contains an FPS= display reading DXTimer1+28h, but its runtime value and producer semantics were not captured. No FPS is inferred from the combat clock. See Me10-FPS-evidence-scope.json.

The qualified interval from menu to early combat added 659 CIRRUS 1:048E entries, 661 CIRRUS 1:0023 entries and 12835 DIBENG 3:2194 entries. It includes selection/loading and is not gameplay-only, FPS or proof of whole-function completion. All 2048 retained generated objects reconcile 47036049 retired instructions and 1107 aborted instructions; all 1107 retained page-fault records show return and retry. 503 objects were dropped. The existing P5 family has 585 sites and 701 retired store starts; these are not new candidates or admitted optimizations. Generation/execution frequency and coverage limits remain separate.

Me9 and Me10 are functional comparisons: disk state advanced and R6 adds telemetry. This is not an identical-initial-image performance A/B, and no Windows speedup is measured. Zero new Windows optimizations or ISO changes were integrated. The final read-only audit verified 15 protected files, two Strict streams and two frozen disks. Complete P5/P1/P3/DIBENG contracts remain open.

The current private disks have 64 KiB exact deltas with full byte-by-byte reconstruction verification: Me10 {closed['me-apps-10']['target_sha256']} and data7 {closed['fe-appdata-7']['target_sha256']}. The second disk was a data volume inside Me, not an FE boot validation. Closed certificates pin exact bases and pack hashes. No additional full RAW pair or historical ISO/disk was regenerated. Fourteen historical API exports occupy 2563233 compressed bytes versus 74140290 original bytes, losslessly verified; the final index and recipe restore individual evidence.

Cumulative R10e storage: initial SSD free {storage['initial_SSD_free_bytes']} bytes, final sampled {storage['current_SSD_free_bytes']}, minimum sampled {storage['minimum_sampled_SSD_free_bytes']}. Current project growth {storage['current_growth_bytes']} bytes; peak sampled growth {storage['peak_sampled_growth_bytes']}. Largest files are the reused RAW pair followed by observer executables; paths/sizes are in STORAGE-CURRENT.json. Shared free-space changes from other projects are not attributed to this research.

Evidence: Me10-validation-checkpoint-08-final.json, Me10-functional-validation-scope.json, Me10-final-native-journal.json, Me10-qualified-driver-interval.json and the PCM reports. Prior documents remain hash-addressed in document-history/*.zlib; closed Me9 certificates are unchanged. All tests ran without visible windows. Updated global/project instructions were read without duplicate experiments.
'''
for lang,body in [('ES',es),('EN',en)]:
    new(R/f'Me10-CONTROL-VALIDATION-{lang}.md',body)
    put(R/f'Me10-PROGRESS-{lang}.md',body)
    put(R/f'CHAVES-VALIDATION-{lang}.md',body)

updates={
7:('Me10/Am386 confirmó PCM nativo de ficha y música de combate, sin síntesis ni salida física del anfitrión; Play S_OK con proveedor/llamador calificados. RMS −41,62/−29,75 dBFS.','Me10/Am386 confirms native coin and battle-music PCM without synthesis or physical host playback; qualified Play S_OK, RMS −41.62/−29.75 dBFS.'),
8:('El helper y Chaves original obtuvieron el IID real IDirectDraw4 con S_OK y puntero no nulo; se conservan las huellas y el payload original.','Helper and original Chaves obtained their actual IDirectDraw4 IID with S_OK/non-null pointers; fingerprints and unchanged payload are retained.'),
9:(es.split('\n\n')[2]+' '+es.split('\n\n')[3]+' '+es.split('\n\n')[6],en.split('\n\n')[2]+' '+en.split('\n\n')[3]+' '+en.split('\n\n')[6]),
11:('Menú, combate, salto, PCM, salida Esc código0 y apagado nativo confirmados en Am386. No se completó una ronda ni se midieron FPS. 2048 objetos retenidos/503 descartados; frecuencias y límites en Me10-instrument-scope-reconciliation.json. No hay optimización nueva admitida.','Am386 menu, combat, jump, PCM, Esc exit0 and native shutdown confirmed. No full round or FPS measurement. 2048 retained/503 dropped objects; scoped counts in Me10-instrument-scope-reconciliation.json. No newly admitted optimization.'),
12:('Cero optimizaciones nuevas de Windows, reintegraciones o cambios de ISO. Ejecutable original preservado; auditoría final de15 archivos protegidos,2 streams Strict y2 discos congelados aprobada.','Zero new Windows optimizations, reintegrations or ISO changes. Original game preserved; final15-file/2-Strict-stream/2-frozen-disk audit passed.'),
13:(es.split('\n\n')[-2],en.split('\n\n')[-2])}
answers=read(R/'13-answers-current.json')
answers.update(UTC=stamp,round_complete=False,active_native_trial=None,latest_closed_trial='me-apps-10',CPU_scope='Am386DX40 functional validation; Cx486DLC40 control retained',native_shutdown_verified=True)
for a in answers['answers']:
    if a['id'] in updates:a['answer_ES'],a['answer_EN']=updates[a['id']]
put(R/'13-answers-current.json',answers)
for lang in ['ES','EN']:
    p=R/f'ROUND-REPORT-{lang}.md';text=p.read_text(encoding='utf-8')
    for ident,pair in updates.items():
        pattern=rf'(## {ident}\. [^\n]+\n).*?(?=\n## |\Z)'
        text,n=re.subn(pattern,lambda m:m[1]+'\n'+pair[lang=='EN']+'\n',text,flags=re.S)
        assert n==1,(lang,ident)
    text=re.sub(r'UTC: [^\n]+','UTC: '+stamp,text,count=1)
    put(p,text)

queue=read(R/'RESEARCH-QUEUE.json')
queue.update(UTC=stamp,active_VM=None,active_controller=None,latest_closed_trial='me-apps-10',R10e_complete=False)
for task in queue['tasks']:
    if task['id'] in ['me9-white-window-validation','native-audio','street-chaves']:
        task.update(state='Am386-functional-validation-closed-native-Esc-exit0-and-shutdown',active_VM=None,controller=None,tool_session=None,
                    next='Preserve Me10 evidence. No replay to inflate counts. Full round, player attack and FPS were not certified; future performance measurements require a justified separate workload.')
queue['completed_decisions'].append('Me10 Am386 menu/selector/jump/live combat/native PCM; original Esc exit0/no observed error; native shutdown and exact disk checkpoints verified.')
put(R/'RESEARCH-QUEUE.json',queue)
previous=preserve(R/'CURRENT-STATE.json')
state={'UTC':stamp,'round':2,'R10e_complete':False,'active_VM':None,'controller_closed':True,
 'latest_checkpoint':'Me10-validation-checkpoint-08-final.json','latest_closed_trial':'me-apps-10',
 'UID':UID,'last_controller_session':26623,'CPU':'Am386DX40','window_visible':False,
 'latest_raw_images':['windows/me-apps-10/disk.img','windows/fe-appdata-7/disk.img'],
 'second_image_role':'Data volume inside Me, not an FE boot.',
 'summary':summary,'retained_scope':'Me10-instrument-scope-reconciliation.json',
 'Me9_control':'Immutable Me9-validation-checkpoint-09-final.json and Me9-analysis-supplement-01.json.',
 'next_action':'Continue scoped static/SMT contracts and observer-coverage design from RESEARCH-QUEUE.json. No accepted-test replay, no new VM or downloads just to continue.',
 'observer_next_design':'OBSERVER-COVERAGE-NEXT.json; design only, not built or launched.',
 'resource_limits':'Approx5GB net R10e growth; stop large operations below35GB, only low-growth work below25GB; minimum10GB reserve. No new media/full RAW pairs.',
 'resources':storage,'previous_full_state_compressed':previous,
 'instructions_read_checkpoint':'Me10-validation-checkpoint-07.json',
 'negative_results_preserved':['Me9 original Alt+F4 range error','Me10 initial vtable read in VMM context rejected; corrected native context passed','Me6 instrument failure; Me7 forced DDHelp closure; Me8 interruption unknown','P5 overlapping-copy counterexample and486 cost regression','No reliable FPS or Quake comparison']}
put(R/'CURRENT-STATE.json',state)
with (E/'CURRENT-STATE.md').open('a',encoding='utf-8') as f:
    f.write('\n\n## '+stamp+' — Me10/Am386 closed\nMenu, selector, live combat, Up jump and native coin/music PCM confirmed. No full round/player-attack/FPS claim. Original Esc exit0, helpererrors0, no observed close dialog and native Windows shutdown verified. Single controller26623 and VM closed. Both current disks have byte-exact closed delta checkpoints. ISO/protected-reference audit passed. See integration-round2/Me10-validation-checkpoint-08-final.json and Me10-CONTROL-VALIDATION-ES.md. R10e remains incomplete; open contracts and observer design are in CURRENT-STATE.json/RESEARCH-QUEUE.json.\n')

pins=[R/'Me10-functional-validation-scope.json',R/'Me10-final-native-journal.json',R/'Me10-final-native-journal.zlib',
 R/'Me10-qualified-driver-interval.json',R/'Me10-instrument-scope-reconciliation.json',R/'Me10-reference-preservation-after.json',
 R/'Me10-FPS-evidence-scope.json',R/'Me10-API-HISTORY-ARCHIVE-final.json',R/'STORAGE-CURRENT.json',
 R/'Me10-native-coin-PCM-1s.json',R/'Me10-native-coin-PCM-1s.wav',R/'Me10-native-battle-music-PCM-1s.json',R/'Me10-native-battle-music-PCM-1s.wav',
 C/'results.json',C/'final.png',C/'native-Am386-gameplay-observed.json',C/'native-Esc-desktop-observed.json',C/'native-Esc-exit-request.json',
 C/'native-Am386-desktop-after-Esc.png',C/'API-final.json',C/'generated-objects.json',C/'generated-object-index.json',C/'generator-dump-complete.json',
 C/'post-inspection-sites.json',R/'source/checkpoint_me10_gameplay.py',R/'source/checkpoint_me10_native_shutdown.py',Path(__file__),
 R/'source/reconcile_me10_scope.py',R/'source/verify_me10_protected_references.py']
pins += [E/'windows'/tag/'disk-checkpoint-closed.json' for tag in closed]
pins += [R/f'Me10-CONTROL-VALIDATION-{l}.md' for l in ['ES','EN']]
new(R/'Me10-validation-checkpoint-08-final.json',{'UTC':stamp,'UID':UID,'closed_native_trial':True,
 'native_game_exit_code':0,'native_Windows_shutdown_verified':True,'R10e_complete':False,
 'ISO_modified':False,'new_Windows_optimizations':0,'files':{str(p.relative_to(E)):sha(p) for p in pins}})
print(json.dumps({'reports_ES_EN_updated':True,'sealed_files':len(pins),'native_exit':0,
                  'native_shutdown':True,'ISO_unchanged':True,'R10e_complete':False,
                  'SSD_free_bytes':resources['SSD_free_bytes'],'growth_bytes':resources['growth_bytes']}))
