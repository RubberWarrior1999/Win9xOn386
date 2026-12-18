"""Independent acceptance of the finite Me Cirrus8bpp regression, plus reports."""
from common import *
from resources import sample
import sys,collections
tag=sys.argv[1];assert tag=='me-graphics-8';case=O/'windows'/tag
prep=read(f'windows/{tag}/preparation.json');r=read(f'windows/{tag}/results.json');g=read(f'windows/{tag}/graphics-analysis.json');c=read(f'windows/{tag}/display-caps.json');cm=read(f'windows/{tag}/native-config-manager.json');driver=read(f'windows/{tag}/driver-verification.json');phases=read(f'windows/{tag}/phase-frequencies.json');stop=read(f'windows/{tag}/shutdown-observed.json')
assert r['outcome']=='Cirrus8bpp_graphics_12_phases_completed' and r['failure'] is None and r['clean_guest_shutdown_verified']
assert all(x['UID']==prep['run_id'] for x in [r,g,driver,stop]+phases)
assert r['info']['cpu_family']=='Am386DX' and r['info']['cpu_hz']==40_000_000 and r['info']['mem_kb']==32768 and not r['window_visible'] and not r['info']['cdrom']
assert c=={'bits_per_plane':8,'width':640,'height':480,'planes':1} and driver['identity_verified'] and cm['problem']==0 and cm['CONFIGRET']==0 and cm['BOOT_LOG_CONFIGRET']==0 and cm['free_handle_CONFIGRET']==0
assert g['graphics_pass'] and g['pixels_compared']==655360 and g['pixel_mismatches']==0 and g['old49_payload_match_ignoring_UID'] and len(phases)==12
assert all(p['completed'] and p['profiler_enabled'] and p['API_errors']==0 and p['counter_overflow']==0 for p in phases)
assert stop['safe_to_power_off_visible'] and sha(stop['screenshot'])==stop['screenshot_sha256']==read('Me-native-shutdown-reference.json')['screenshot_sha256']
counts=[]
for p in phases:
 counts.append({'phase':p['phase'],'operations':p['operations'],'API_errors':p['API_errors'],'Cirrus_qualified':sum(s['qualified_entries'] for s in p['sites'] if s['module']=='cirrus.drv'),'DIBENG_qualified':sum(s['qualified_entries'] for s in p['sites'] if s['module']=='dibeng.dll'),'enabled':p['profiler_enabled']})
assert sum(p['Cirrus_qualified'] for p in counts)>0 and sum(p['DIBENG_qualified'] for p in counts)>0
resources=sample('Me-Cirrus-final-acceptance',True);base=read('resource-baseline.json');samples=[json.loads(x) for x in (O/'resource-samples.jsonl').read_text().splitlines()];scans=[s for s in samples if 'session_allocated_bytes' in s];continuation=next(s for s in scans if s['label']=='Me-graphics-resume-preflight')
storage={'UTC':now(),'initial_R10e_SSD_free_bytes':base['SSD_free_bytes'],'initial_continuation_SSD_free_bytes':continuation['SSD_free_bytes'],'final_SSD_free_bytes':resources['SSD_free_bytes'],'minimum_sampled_SSD_free_bytes':min(s['SSD_free_bytes'] for s in samples),'initial_session_allocated_bytes':base['initial_session_allocated_bytes'],'final_session_allocated_bytes':resources['session_allocated_bytes'],'maximum_sampled_session_allocated_bytes':max(s['session_allocated_bytes'] for s in scans),'maximum_sampled_net_growth_bytes':max(s['session_allocated_bytes'] for s in scans)-base['initial_session_allocated_bytes'],'continuation_net_growth_bytes':resources['session_allocated_bytes']-continuation['session_allocated_bytes'],'largest_files':resources['largest_new_files'],'global_free_space_also_affected_by_other_projects':True,'private_images_reused_not_full_copied':True}
write('Me-Cirrus-validation-storage.json',storage)
created=[];start=datetime.datetime.fromisoformat(continuation['UTC']).timestamp()
for path in O.rglob('*'):
 if not path.is_file() or '__pycache__' in path.parts:continue
 st=path.stat()
 if getattr(st,'st_birthtime',st.st_ctime)>=start:created.append({'path':str(path.relative_to(O)),'logical_bytes':st.st_size})
storage['largest_created_during_continuation']=sorted(created,key=lambda x:x['logical_bytes'],reverse=True)[:12];write('Me-Cirrus-validation-storage.json',storage)
cert={'UTC':now(),'UID':prep['run_id'],'accepted':True,'scope':'Finite offscreen functional Me Cirrus8bpp validation, not performance optimization or prolonged stability certification','CPU':'Emulated Am386 DX40','RAM_MiB':32,'mode':c,'device_status':cm,'driver_identity':driver,'completed_phases':12,'graphics':{k:v for k,v in g.items() if k!='rows'},'qualified_sites_by_phase':counts,'clean_native_shutdown':stop,'source_R10d_unchanged':r['source_R10d_unchanged'],'ISO_written':False,'Windows_binary_edits_this_continuation':0,'native_configuration_restore':'Me-native-resource-restore.json','storage':'Me-Cirrus-validation-storage.json','prior_case7_functional_pass_and_instrument_errors_preserved':True}
write(f'windows/{tag}/validation-final.json',cert)
def link(label,path):return '['+label+']('+str(Path(path).resolve()).replace('\\','/')+')'
table='| Phase | Nominal operations | API errors | Cirrus sites | DIBENG sites |\n|---:|---:|---:|---:|---:|\n'+'\n'.join('| '+ ' | '.join(str(p[k]) for k in ['phase','operations','API_errors','Cirrus_qualified','DIBENG_qualified'])+' |' for p in counts)
evidence='\n\n'.join([link('Final acceptance / aceptación final',case/'validation-final.json'),link('Exact pixel and49-case analysis / análisis gráfico',case/'graphics-analysis.json'),link('Native resource restoration / reparación nativa',O/'Me-native-resource-restore.json'),link('FE/Me configuration comparison / comparación',O/'Me-FE-display-profile-comparison.json'),link('Case7 reconciliation / reconciliación',O/'windows/me-graphics-7/validation-reconciled.json'),link('Storage / almacenamiento',O/'Me-Cirrus-validation-storage.json'),link('Protected references / referencias protegidas',O/'reference-preservation.json')])
space=f"R10e: {storage['initial_R10e_SSD_free_bytes']/1e9:.3f} GB free initially; {storage['final_SSD_free_bytes']/1e9:.3f} GB free finally. Sampled project peak: {storage['maximum_sampled_session_allocated_bytes']/1e9:.3f} GB; maximum net growth: {storage['maximum_sampled_net_growth_bytes']/1e9:.3f} GB. This continuation net growth: {storage['continuation_net_growth_bytes']/1e6:.2f} MB. Other projects also affect free space."
repro="""python -B -X utf8 source/build_pixels_guest.py --mode8 --cm-probe
python -B -X utf8 source/reuse_private.py me-graphics-8 me-graphics-9 guest-expanded-pixels
python -B -X utf8 source/run_me_graphics.py me-graphics-9
python -B -X utf8 source/analyze_me_graphics.py me-graphics-9"""
es=f'''# Windows Me: Cirrus a8 bits, doce fases y apagado

Validación finita completada en Am386 DX40 emulado,32MiB y Cirrus GD5422 ISA,640×480×8. Siete arranques privados en esta continuación: Me2,Me3,Me4,controlMe5-Cx486DLC,configuraciónMe6,pruebaMe7 y confirmaciónMe8. Todos se ejecutaron sin ventanas visibles. Las ISO no se montaron ni modificaron.

## Resultado

- Dispositivo iniciado: problema0; CM_Get_DevNode_Status y CM_Get_First_Log_Conf(BOOT_LOG_CONF) retornan0. El handle se libera correctamente.
- Identidad Cirrus comprobada con código vivo, por huellas de al menos32 bytes no afectados por fixups. Se distinguen inicio y fases; los contadores por fase están habilitados y sin desbordamientos.
- Doce fases completas, cero errores de API. Los49 casos coinciden con la referencia congelada FE-A3, ignorando únicamente el UID.
-80 superficies,655360 píxeles BGR comparados exactamente, cero diferencias. Controles del comparador:0,1,0,0; estado1.
- Apagado mediante ExitWindowsEx(EWX_SHUTDOWN), después de las pruebas. La imagen nativa de apagado seguro coincide exactamente con una referencia inspeccionada; sólo después se cierra86Box. Esto no se deduce del retorno de quit.

{table}

Los conteos son ejecuciones retiradas en los sitios instrumentados; no representan cobertura completa de cada módulo. No se mide una aceleración ni se aplica una nueva optimización Windows. Es una prueba finita con shell BENCH.EXE, incluyendo Notepad y Minesweeper; no certifica estabilidad prolongada ni todos los juegos o modos de vídeo.

## Diagnóstico y cambios

El INF ya persistía, pero la copia privada seguía en VGA4bpp. Faltaban la selección PnP y la lista de VDD delINI. Se repusieron `[boot] display.drv=pnpdrvr.drv` y `[386Enh] display=*vdd,*vflatd`. Esto por sí solo no solucionó el problema23. El Cx486DLC produjo el mismo estado0x08000621/problema23 que elAm386.

La comparación de jerarquías activas del registro mostró que Me carecía del BootConfig del adaptador ISA que sí existía en el FE validado. El programa propioMe6 usó RegOpenKeyExA/RegQueryValueExA/RegSetValueExA/RegFlushKey para reponer100 bytes REG_BINARY de la misma tarjeta y tres nombres de fuentes del perfil: fonts.fon=vgasys.fon, fixedfon.fon=vgafix.fon, oemfonts.fon=vgaoem.fon. Conservó la serialización4.10, sin relabelarla comoMe. Me la aceptó por su API de recursos en el siguiente arranque. No se editaron PTE, indicadores de problema, instrucciones, offsets ni binarios Windows. El conjunto resolvió la inicialización; BootConfig y fuentes se repusieron juntos y no se aisló cuál bastaba por separado. Esta receta es específica de esta configuración, no una configuración universal para otras tarjetas.

El código23 indica que el cargador retrasó el inicio sin anunciar después que estuviera listo; su texto tiene casos especiales para adaptadores de pantalla. Fuente primaria conservada: [Microsoft KB125174](https://mskb.pkisolutions.com/kb/125174). La selección PnP y las entradas normales delINI se describen en [KB273738](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/273/738.HTM) y [KB140441](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/140/441.HTM).

## Instrumental y evidencia anterior

Me7 ya pasó las doce fases y los píxeles. Un intento tardío de reconectar el controlador, pensado para antes de las fases, produjo un error del instrumental después de completarlas. Se conserva el error y su reconciliación independiente. Sus frecuencias por fase se invalidan: reset desactiva el contador. Me8 corrige reset+on, comprueba enabled antes y después de cada fase y confirma de nuevo la prueba completa y el apagado. El guard de reconexión ahora rechaza el caso antes de tocar unaVM que ya haya empezado las fases.

## Reproducción y conservación

Desde `{O}`, con Python y los ejecutables/ROM ya conservados, elegir un nombre de caso que todavía no exista. La siguiente receta reutiliza la única imagenMe cerrada, preservando primero un delta de64KiB con reconstrucción y hashes verificados; no crea otra imagen completa. La configuración deMe8 ya está reparada y la ejecución gráfica sólo usa consultas y cargas de prueba.

```powershell
{repro}
```

La aceptación se reproduce mediante las condiciones de `source/finalize_me_validation.py`, ajustando explícitamente su caso. Los estados anteriores se inspeccionan con `source/checkpoint_view.py` sin regenerar imágenes. Para una regresión se conserva el estado anterior a cada cambio en sus packs y manifiestos de delta; cualquier restauración debe comprobar base,pack,bloques ySHA final y utilizar una copia privada cerrada. No se restauró ninguna imagen histórica ni se regeneró unaISO durante esta continuación. Las recetas de las ISO R6e permanecen en la documentación previa; esta reparación de la configuración de pruebas no modifica sus constructores.

## Almacenamiento

{space}

Se mantiene una sola imagen privada actual deMe y la deFE previamente existente. Los mayores archivos son esas dos imágenes reutilizadas y el observador ya conservado; el detalle de bytes asignados está en el informe de almacenamiento. No se descargaron medios ni se crearon capturas extensas deRAM.

## Evidencia

{evidence}
'''
en=f'''# Windows Me: Cirrus8bpp, twelve phases and native shutdown

Finite offscreen validation passed on the emulated Am386 DX40,32MiB,Cirrus GD5422 ISA,640×480×8. Seven private boots in this continuation: Me2,Me3,Me4,Me5-Cx486DLC control,Me6 configuration,Me7 functional run andMe8 confirmation. No installationISO was mounted or modified.

The native device problem is0. Both status and BOOT_LOG_CONF queries succeed; the resource handle is released. Live code fingerprints qualify Cirrus execution. All twelve phases complete with enabled non-overflowing counters and zero API errors. All49 reference cases match;80 surfaces compare655360 BGR pixels exactly with zero mismatches. Comparator controls are0,1,0,0/status1. Native ExitWindowsEx shutdown reaches the independently certified safe-to-power-off frame before emulator quit.

{table}

Counts cover the instrumented retired sites, not the entire modules. No Windows optimization or performance gain is claimed. This finite BENCH.EXE-shell workload includes Notepad and Minesweeper; it does not certify prolonged stability or every application/video mode.

## Configuration repair

INF persistence alone did not activate the adapter. The privateINI lacked the PnP selector and full VDD list; restoring display.drv=pnpdrvr.drv and display=*vdd,*vflatd did not by itself resolve native problem23. The Cx486DLC control reproduced the same0x08000621/status23 asAm386.

Live registry hierarchy comparison found missing ISA BootConfig and font profile defaults. Me6 restored100 REG_BINARY bytes from the validated identical FE hardware configuration through native registry APIs, preserving its4.10 serialization, plus three standard VGA font names. Me accepted the boot resource configuration after reboot and independently started the device. No PTE, problem flag or Windows executable byte was patched. BootConfig and fonts were restored together; their individual necessity was not isolated. This is a configuration-specific recipe, not a universal driver configuration.

Primary historical documentation: [Microsoft KB125174](https://mskb.pkisolutions.com/kb/125174), [KB273738](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/273/738.HTM), [KB140441](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/140/441.HTM).

## Instrument corrections

Me7 already passed functional graphics. A late pre-phase controller handoff was rejected after all phases had completed; the original error and independent reconciliation remain intact. Its per-phase frequencies are invalid because reset disabled collection. Me8 explicitly re-enables and checks collection and repeats the entire validation. Late handoffs now fail before touching the runningVM. Shutdown recognition compares an exact retainedPNG with a visually certified native frame after an explicit native shutdown request.

## Reproduction and storage

Run from `{O}`, choosing an unused case name. Existing Python,ROM and binaries are sufficient. Reuse preserves a verified64KiB-block delta before moving the single closed private disk. No full image copy or media download is required.

```powershell
{repro}
```

Acceptance assertions are in source/finalize_me_validation.py; update its explicitly bounded case for a new reproduction. Read older checkpoints with checkpoint_view.py without restoring a disk. Preserve base/pack/block/final hashes before any future private restoration. No historical image was regenerated; previous R6eISO build recipes remain unchanged.

{space}

## Evidence

{evidence}
'''
for name,text in [('ME-CIRRUS-VALIDATION-ES.md',es),('ME-CIRRUS-VALIDATION-EN.md',en)]:
 for before,after in [('a8 bits','a 8 bits'),('Cirrus8bpp','Cirrus 8bpp'),('DX40','DX-40'),('32MiB','32 MiB'),('problema0','problema 0'),('problema23','problema 23'),('retornan0','retornan 0'),('twelve phases','twelve phases')]:text=text.replace(before,after)
 if name.endswith('-ES.md'):
  for before,after in [('emulado,32','emulado, 32'),('ISA,640','ISA, 640'),('Me2,Me3,Me4,controlMe5-Cx486DLC,configuraciónMe6,pruebaMe7 y confirmaciónMe8','Me2, Me3, Me4, control Me5-Cx486DLC, configuración Me6, prueba Me7 y confirmación Me8'),('al menos32','al menos 32'),('Los49','Los 49'),('\n-80 superficies,655360','\n- 80 superficies, 655.360'),('comparador:0,1,0,0; estado1','comparador: 0,1,0,0; estado 1'),('cierra86Box','cierra 86Box'),('VGA4bpp','VGA a 4 bpp'),('delINI','del INI'),('estado0x','estado 0x'),('elAm386','el Am386'),('propioMe6','propio Me6'),('reponer100','reponer 100'),('serialización4.10','serialización 4.10'),('ni binarios Windows','ni binarios de Windows'),('delta de64KiB','delta de 64 KiB'),('base,pack,bloques ySHA','base, pack, bloques y SHA'),('unaISO','una ISO')]:text=text.replace(before,after)
  text=text.replace('| Phase | Nominal operations | API errors | Cirrus sites | DIBENG sites |','| Fase | Operaciones nominales | Errores de API | Sitios Cirrus | Sitios DIBENG |')
  spanish_space=f"Espacio libre del SSD: {storage['initial_R10e_SSD_free_bytes']/1e9:.3f} GB al inicio de R10e, {storage['final_SSD_free_bytes']/1e9:.3f} GB en la muestra final. Máximo muestreado del proyecto: {storage['maximum_sampled_session_allocated_bytes']/1e9:.3f} GB; crecimiento neto máximo: {storage['maximum_sampled_net_growth_bytes']/1e9:.3f} GB. Esta continuación añadió {storage['continuation_net_growth_bytes']/1e6:.2f} MB. Los otros proyectos también afectan el espacio libre global."
  text=text.replace(space,spanish_space)
 p=O/name;t=p.with_suffix('.md.tmp');t.write_text(text,encoding='utf-8');os.replace(t,p)
print('Accepted Me Cirrus8bpp,12 phases,655360 pixels, native shutdown. Reports written.',flush=True)
