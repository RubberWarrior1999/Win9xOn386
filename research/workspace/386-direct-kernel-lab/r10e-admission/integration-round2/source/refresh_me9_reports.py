"""Refresh ordinary reports from certified Me9 artifacts, preserving prior prose."""
from pathlib import Path
import json,hashlib,zlib,datetime,re,sys
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-9'
sys.path.insert(0,str(E/'source'))
from resources import require
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
resources=require('Me9-current-documentation',1_000_000)
history=R/'document-history';history.mkdir(exist_ok=True)
def preserve(p):
 b=p.read_bytes();h=hashlib.sha256(b).hexdigest();dest=history/(p.name+'.'+h+'.zlib')
 if not dest.exists():dest.open('xb').write(zlib.compress(b,9))
 assert zlib.decompress(dest.read_bytes())==b
 return h
def put(p,text):
 if p.exists():preserve(p)
 p.write_text(text,encoding='utf-8')
def read(p):return json.loads(p.read_text(encoding='utf-8'))
input_e=read(C/'native-player-input-and-attack-observed.json')
assert input_e['user_control_positive'] and input_e['attack_observed']
coin=read(R/'Me9-native-coin-PCM-1s.json');battle=read(R/'Me9-native-battle-music-PCM-1s.json')
assert coin['actual_Play_inside_PCM_window'] and battle['native_loop_Play_S_OK']
dialog=read(R/'Me9-close-dialog-qualified.json');assert any(x['qualified'] for x in dialog['rows'])
native=read(R/'Me9-final-native-journal.json') if (R/'Me9-final-native-journal.json').exists() else None
closed=read(C/'results.json') if (C/'results.json').exists() else None
os_shutdown=bool(closed and closed['native_shutdown_verified'])
exit_code=native.get('game_exit_code') if native else None
exit_es=('El proceso terminó con código '+str(exit_code)+'. ') if exit_code is not None else 'La salida del proceso sigue pendiente. '
exit_en=('The process ended with code '+str(exit_code)+'. ') if exit_code is not None else 'Process exit remains pending. '
exit_es+='El aviso durante el cierre se conserva; no se clasifica como salida sin errores. '+('Apagado nativo de Windows verificado.' if os_shutdown else 'Apagado nativo de Windows pendiente.')
exit_en+='The close-time dialog is retained; this is not classified as an error-free exit. '+('Native Windows shutdown verified.' if os_shutdown else 'Native Windows shutdown pending.')
updates={
7:("Me9 confirmó audio nativo del juego original en el control Cx486DLC40: DirectSoundCreate, creación de búferes y Buffer.Play con S_OK, proveedor y llamador verificados. Se conservaron PCM estéreo de 48 kHz de la ficha y de la música de combate: RMS -37,91 y -32,72 dBFS respectivamente. La captura ocurre antes de la ganancia del anfitrión, que sigue silenciado. No hay síntesis ni normalización. Los fallos del instrumental de Me6 y la salida forzada del auxiliar DDHelp en Me7 permanecen como resultados históricos separados.","Me9 confirms native original-game audio on the Cx486DLC40 control: qualified DirectSoundCreate, buffer creation and Buffer.Play S_OK. Unmodified 48 kHz stereo PCM is retained for coin and battle music, RMS -37.91 and -32.72 dBFS. Capture precedes the muted host gain; no synthesis or normalization. Me6 instrumentation failure and Me7 forced DDHelp closure remain separate historical results."),
8:("La llamada del propio Chaves.exe a QueryInterface con los 16 bytes reales de IID_IDirectDraw4 devolvió S_OK y un puntero no nulo. Las huellas del proveedor y del retorno identifican de forma independiente al juego; los reintentos de fetch no cuentan como llamadas distintas. Los 355 archivos originales y sus nombres largos fueron verificados antes de reutilizar el volumen privado.","The original Chaves.exe QueryInterface call with the full IID_IDirectDraw4 returned S_OK and a nonnull pointer. Provider and return fingerprints independently identify the game; fetch retries are not distinct calls. All 355 original files and long names were verified before private-volume reuse."),
9:("Se confirmaron menú de vídeo, título con créditos, selección de Chaves contra Quico y combate con escenario y HUD. Up produjo un salto y V una patada fuerte con bloqueo de Quico. No se terminó una ronda completa. La ventana blanca/negra inicial fue transitoria: la inicialización y conversión de imágenes originales terminaron sin parchear el juego. La CPU es Cx486DLC40 de control; no es una validación del juego en Am386. La pantalla nativa Display Properties confirmó Cirrus Logic a 640×480 y 256 colores después de salir del juego; no se cambió el modo. No es una llamada GetDeviceCaps capturada durante el combate. Alt+F4 produjo un aviso original calificado: List index out of bounds (1). FormClose accede al índice 1 de una lista de música serializada con un elemento; no se capturó el Count en el punto de lanzamiento. "+exit_es,"Video menu, title/credits, Chaves versus Quico selection and a real fight with stage/HUD are confirmed. Up produced a jump; V produced a strong kick and Quico block. No complete round was finished. Initial white/black presentation was transient: original initialization and image conversion completed without a game patch. This is the Cx486DLC40 control, not Am386 game validation. Native Display Properties confirmed Cirrus Logic at640×480 and256 colors after game exit, without changing the mode. This is not a captured GetDeviceCaps call during combat. Alt+F4 produced a qualified original List index out of bounds (1) dialog. FormClose indexes1 in a serialized one-item music list; Count at the throw site was not captured. "+exit_en),
11:("Ninguna optimización nueva de Windows fue certificada. La carga real produjo aperturas, conversiones gráficas, presentación, entrada y audio comprobados. Se conservaron los bucles finitos de inicialización y limpieza, sus pilas acotadas y las pruebas SMT condicionales; no son contratos globales de terminación ni una medición A/B de rendimiento. No se amplió el catálogo de 110 sitios. Las frecuencias de generación y de ejecución siguen separadas, con saturación y cobertura explícitas.","No new Windows optimization is certified. The real workload provides verified asset opens, image conversions, presentation, input and audio. Bounded initialization/cleanup stacks and conditional loop-rank SMT proofs are retained; these are not global termination contracts or Windows performance A/B measurements. The 110-site catalogue is unchanged. Generation and execution frequencies remain separate, with explicit retention/coverage limits."),
12:("Cero optimizaciones nuevas de Windows integradas, cero reintegraciones y cero cambios de ISO en esta ronda. El ejecutable original del juego conserva su hash. La comprobación fresca de Me9 valida los 15 archivos protegidos, dos streams Strict y dos discos congelados. Las extensiones de observación y las correcciones del instrumental pertenecen al emulador/controlador, no a una optimización admitida del SO.","Zero new Windows optimizations, helper reintegrations or ISO changes in this round. Original game executable hash is preserved. The fresh Me9 audit validates15 protected files,2 Strict streams and2 frozen disks. Observer extensions and instrumentation corrections belong to the emulator/controller, not an admitted OS optimization."),
13:(f"Ocupación R10e actual: {resources['session_allocated_bytes']:,} bytes; crecimiento desde su línea base: {resources['growth_bytes']:,} bytes; SSD libre: {resources['SSD_free_bytes']:,} bytes. Se conservan los límites de 5 GB, reserva de 25 GB y bloqueo de operaciones grandes bajo 35 GB. Los cambios globales de otros proyectos no se atribuyen a R10e. Se reutiliza el par RAW privado existente; las trazas históricas se comprimen con comprobación byte a byte. Véase STORAGE-CURRENT.json para los extremos de todas las muestras.",f"Current R10e allocated bytes: {resources['session_allocated_bytes']:,}; growth from baseline: {resources['growth_bytes']:,}; SSD free: {resources['SSD_free_bytes']:,}. The5 GB growth,25 GB reserve and35 GB large-operation stop remain enforced. Other projects' global free-space changes are not attributed to R10e. The existing private RAW pair is reused; historical exports are compressed with byte-exact verification. See STORAGE-CURRENT.json for sampled extrema.")}
answers=read(R/'13-answers-current.json');answers.update(UTC=stamp,round_complete=False,active_native_trial=None if closed else 'me-apps-9',latest_closed_trial='me-apps-9' if closed else None,CPU_scope='Cx486DLC40 control',native_shutdown_verified=os_shutdown)
for a in answers['answers']:
 if a['id'] in updates:a['answer_ES'],a['answer_EN']=updates[a['id']]
put(R/'13-answers-current.json',json.dumps(answers,indent=2,ensure_ascii=False))
for lang in ['ES','EN']:
 p=R/f'ROUND-REPORT-{lang}.md';text=p.read_text(encoding='utf-8')
 for ident,pair in updates.items():
  pat=rf'(## {ident}\. [^\n]+\n).*?(?=\n## |\Z)'
  text,n=re.subn(pat,lambda m:m[1]+'\n'+pair[lang=='EN']+'\n',text,flags=re.S);assert n==1,(lang,ident)
 text=re.sub(r'UTC: [^\n]+','UTC: '+stamp,text,count=1)
 put(p,text)
for lang in ['ES','EN']:
 es=lang=='ES'
 body=('# Chaves en Windows Me: validación actual\n\n' if es else '# Chaves on Windows Me: current validation\n\n')+'UTC: '+stamp+'\n\n'+updates[9][not es]+'\n\n'+updates[7][not es]+'\n\n'
 body+=('Evidencia reproducible: ' if es else 'Reproducible evidence: ')+'`Me9-validation-checkpoint-08.json`, `Me9-close-dialog-qualified.json`, `Me9-close-lifecycle-progress.json`, `Me9-native-coin-PCM-1s.json`, `Me9-native-battle-music-PCM-1s.json`'+(' y ' if es else ' and ')+'`windows/me-apps-9/native-player-input-and-attack-observed.json`.\n\n'
 body+=('Los informes anteriores se conservan por hash en `document-history/*.zlib`; descomprimir con zlib y comprobar SHA-256 indicado en el nombre antes de restaurar. No se incluyen discos ni ISO en estos archivos.\n' if es else 'Prior reports are retained by hash in `document-history/*.zlib`; decompress with zlib and verify the SHA-256 in the filename before restoration. No disks or ISOs are included.\n')
 put(R/f'CHAVES-VALIDATION-{lang}.md',body)
samples=[json.loads(l) for l in (E/'resource-samples.jsonl').read_text().splitlines() if l.strip()]
base=read(E/'resource-baseline.json');scanned=[x for x in samples if 'session_allocated_bytes' in x]
storage={'UTC':stamp,'scope':'R10e cumulative, not a causal attribution of shared SSD changes','initial_SSD_free_bytes':base['SSD_free_bytes'],'current_SSD_free_bytes':resources['SSD_free_bytes'],'minimum_sampled_SSD_free_bytes':min(x['SSD_free_bytes'] for x in samples),'initial_project_allocated_bytes':base['initial_session_allocated_bytes'],'current_project_allocated_bytes':resources['session_allocated_bytes'],'current_growth_bytes':resources['growth_bytes'],'peak_sampled_project_allocated_bytes':max(x['session_allocated_bytes'] for x in scanned),'largest_current_files':resources['largest_new_files'],'no_new_full_RAW_pairs':True,'final_measurement':bool(closed)}
put(R/'STORAGE-CURRENT.json',json.dumps(storage,indent=2))
print(json.dumps({'reports_updated':True,'previous_prose_compressed_by_hash':True,'native_shutdown':os_shutdown,'process_exit_code':exit_code,'R10e_complete':False}))
