"""Bilingual current progress, keeping the sealed Me9 report unchanged."""
from pathlib import Path
import json,hashlib,zlib,datetime
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-10'
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
certified=(C/'sound-vtable-certified.json').exists()
cert_es='La observación posterior en el contexto Win32 correcto confirmó las dos cabeceras nativas DSND/DSBF y las ocho entradas de vtable, sin cambiar registros ni ejecutar código del invitado durante las lecturas.' if certified else 'La certificación de clases sigue pendiente.'
cert_en='A later observation in the correct Win32 context verified native DSND/DSBF headers and all eight vtable entries, without register changes or guest execution during the reads.' if certified else 'Live class certification remains pending.'
native=read(R/'Me10-native-preflight.json');identity=read(R/'Me10-game-native-identity.json')
init=read(R/'Me10-init-qualified-API-request-1b58387a1b30c5d6.json');assert init['original_FormCreate_return_observed']
scope=read(R/'Me9-instrument-scope-reconciliation.json');sites=scope['existing_P5_family_parameterized_stride_sites']
use32=sum(x['retired_store_starts'] for x in sites if x['captured_entry_USE32'])
history=R/'document-history';history.mkdir(exist_ok=True)
def save(p,text):
 if p.exists():
  raw=p.read_bytes();out=history/(p.name+'.'+hashlib.sha256(raw).hexdigest()+'.zlib')
  if not out.exists():out.open('xb').write(zlib.compress(raw,9))
  assert zlib.decompress(out.read_bytes())==raw
 p.write_text(text,encoding='utf-8')
mem=native['native_memory'][0];disk={chr(x[2]):x[4]*x[5] for x in native['native_disk_free'] if x[3]}
texts={
'ES':f'''# Windows Me en Am386: validación en curso

UTC: {stamp}

La única VM activa es Me10: Am386 DX-40, 32 MB, Cirrus GD5422 ISA y SB16 PnP, sin ventana visible. Usa los discos privados existentes y el ejecutable original de Chaves; no hay cambios en las ISO ni nuevas optimizaciones de Windows integradas.

La consulta nativa GetDeviceCaps confirmó 640×480, 8 bits por píxel y un plano. Tanto el helper como el juego obtuvieron el IID real de IDirectDraw4 con S_OK y puntero no nulo, con huellas del proveedor y de cada llamador. La identidad del juego se derivó de esta ejecución: FS {identity['FS_base']:#x}, CR3 {identity['CR3']:#x}, PID nativo {identity['native_CreateProcess_PID']}.

El retorno original de FormCreate se confirmó a 699896 ms emulados mediante bytes, identidad y ESP+4. DirectSoundCreate, SetCooperativeLevel, 99 creaciones de búfer y 98 bloqueos/desbloqueos devolvieron S_OK. Por sí solas, esas operaciones no demuestran reproducción. Después se confirmó la ficha con PCM nativo de 48000 fotogramas estéreo a48kHz,14436 muestras no nulas,pico-22,68dBFS y RMS-41,62dBFS; el Play S_OK del juego está dentro de la ventana capturada. Menú, introducción y selector completo de Chaves están confirmados en400×300 en ventana. El combate sigue pendiente.

Una primera lectura de vtables se rechazó porque la CPU estaba en VMM/Ring0 y no en el contexto Win32 calificado del juego. Se conserva la observación; no se relajó ese criterio ni se clasificó como fallo de Windows. Véase Me10-sound-vtable-context-rejection.json. {cert_es}

Antes del juego, GlobalMemoryStatus informó dwMemoryLoad={mem[2]}, RAM física total={mem[3]}, disponible={mem[4]}, total de archivo de paginación={mem[5]}, disponible={mem[6]}. Son los campos nativos, sin convertir dwMemoryLoad en una fórmula de RAM utilizada. GetDiskFreeSpace informó C: {disk['C']} y D: {disk['D']} bytes libres. Este espacio pertenece al invitado, no al SSD del anfitrión; no demuestra por sí solo una causa de lentitud.

El control Me9/Cx486DLC40 terminó con menú, selección, combate, salto y patada del jugador y PCM nativo. El proceso salió con código 0 y Windows completó su apagado nativo. Alt+F4 produjo el aviso original List index out of bounds (1), que se conserva. El código original de Esc llama al mismo procedimiento de salida, que consulta callbacks y puede publicar WM_QUIT sin entrar directamente en FormClose: se probará al terminar las comprobaciones. No se parcheó el juego.

La auditoría de los 2048 objetos retenidos de Me9 reconcilia 38885928 instrucciones retiradas, 514 abortadas y cero REP parciales; los 514 registros PF mostraron retorno y reintento. Hubo 2383 objetos descartados. La familia P5 existente aparece en 306 instancias, con {use32} inicios de store retirados bajo USE32 capturado; 46 corresponden al inmediato original 270h. No son candidatos nuevos, cobertura completa, frecuencia exclusiva de combate ni una mejora de rendimiento medida. Los contratos completos de P5 y DIBENG siguen abiertos.

Esta comparación es funcional. El estado del disco avanzó entre Me9 y Me10 y el helper R6 añade telemetría; no es un A/B de rendimiento con imágenes iniciales idénticas. Se separan los ciclos de manuales, los costes PIT del modelo y los resultados dentro de Windows.

Continuación: CURRENT-STATE.json, Me10-validation-checkpoint-05.json y el controlador único de la sesión 26623. No crear otra conexión ni reiniciar la VM. La referencia cerrada de Me9 está sellada en Me9-validation-checkpoint-09-final.json; su auditoría posterior en Me9-analysis-supplement-01.json.
''',
'EN':f'''# Windows Me on Am386: validation in progress

UTC: {stamp}

The only active VM is Me10: Am386 DX-40, 32 MB, Cirrus GD5422 ISA and SB16 PnP, without a visible window. It reuses the existing private disks and original Chaves executable. No ISO changes or new Windows optimizations were integrated.

Native GetDeviceCaps confirmed 640×480, 8 bits per pixel and one plane. Both helper and game obtained the real IDirectDraw4 IID with S_OK and a nonnull pointer, qualified by provider and distinct caller fingerprints. This run supplies the fresh game identity: FS {identity['FS_base']:#x}, CR3 {identity['CR3']:#x}, native PID {identity['native_CreateProcess_PID']}.

The original FormCreate return was qualified at699896 emulated ms using code bytes, identity and ESP+4. DirectSoundCreate, SetCooperativeLevel,99 buffer creations and98 Lock/Unlock calls returned S_OK. Those operations alone do not establish playback. Native coin PCM was subsequently confirmed:48000 stereo frames at48kHz,14436 nonzero samples,peak-22.68dBFS,RMS-41.62dBFS; qualified game Play S_OK lies inside the capture window. Menu,introduction and complete Chaves selector are confirmed in400×300 windowed mode. The fight remains pending.

An initial vtable observation was rejected because the CPU was in VMM/Ring0 rather than the qualified game Win32 context. The observation is retained; this criterion was not weakened and the result is not a Windows failure. See Me10-sound-vtable-context-rejection.json. {cert_en}

Before launch, GlobalMemoryStatus reported dwMemoryLoad={mem[2]}, total physical={mem[3]}, available physical={mem[4]}, total page file={mem[5]}, available page file={mem[6]}. These are native fields; dwMemoryLoad is not converted into a derived physical-RAM formula. GetDiskFreeSpace reported C: {disk['C']} and D: {disk['D']} free bytes. These are guest volumes, not host SSD capacity, and do not alone establish the cause of slow initialization.

The Me9/Cx486DLC40 control completed menu, selection, a real fight, player jump/kick and native PCM. Process exit code was0 and native Windows shutdown completed. Alt+F4 produced the original List index out of bounds(1) dialog, retained as a negative result. Original Esc code invokes the same exit procedure, which queries callbacks and may post WM_QUIT without directly entering FormClose; runtime testing follows gameplay checks. No game patch was applied.

The2048 retained Me9 objects reconcile38885928 retired instructions,514 aborted and zero partial REP; all514 PF records showed return and retry. Another2383 objects were dropped. The existing P5 family occurs in306 instances with{use32} retired store starts under captured USE32;46 use the original270h immediate. These are not new candidates, complete coverage, gameplay-only frequencies or measured Windows speedups. Full P5 and DIBENG admission contracts remain open.

This is a functional comparison. Disk state advanced between Me9 and Me10 and R6 adds native telemetry; this is not a performance A/B with identical initial images. Manual cycles, PIT model costs and Windows outcomes remain separate.

Continue from CURRENT-STATE.json, Me10-validation-checkpoint-05.json and the sole controller session26623. Do not open another connection or restart the VM. The closed Me9 control is sealed in Me9-validation-checkpoint-09-final.json, with subsequent analysis in Me9-analysis-supplement-01.json.
'''}
for lang,text in texts.items():save(R/f'Me10-PROGRESS-{lang}.md',text)
print('Bilingual Me10 progress saved; Am386 gameplay/audio remain pending, no new admission.')
