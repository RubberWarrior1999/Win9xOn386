"""Write bilingual evidence and current status without modifying guest media."""
from pathlib import Path
import json,hashlib,shutil
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
patch=json.loads((O/'runtime-patch/msxml-atomics-patch.json').read_text())
java=json.loads((O/'runtime-patch/msjava-patch.json').read_text())
build=json.loads((O/'xml-java-repair/probe-build.json').read_text())
original=json.loads((O/'xml-java-repair/original-guest-results.json').read_text())
complete=R/'reports/se-runtime-complete-audit'
data=json.loads((complete/'runtime-patch-manifest.json').read_text())
assert sum(x['unsupported_cmpxchg_instances'] for x in data)==22
assert sum(x['semantic_cases'] for x in data)==22528
status={'observed_dialogs':['Windows Update: error loading MSXML.DLL','Java Package Manager: xmldso4.cab / Class not registered','Java Package Manager: dajava.cab / Class not registered','Java Package Manager: iejava.cab / Class not registered'],'setup_phase':'Original guest restarted after full runtime recovery set; guest result pending','MSXML_exact_original_CAB_match':True,'MSJAVA_exact_original_CAB_match':True,'direct_MSXML_imports_verified':121,'MSXML_helper_detours':2,'MSXML_ABI_cases':patch['abi_tests'],'MSJAVA_exchange_replacements':1,'MSJAVA_semantic_cases':java['exchange_semantic_cases'],'registration_helper_flow_cases':build['flow_tests'],'live_original_KERNEL32_386_dispatch_verified':True,'captured_original_unsupported_instruction_exception':False,'diagnostic_trial_starts':7,'diagnostic_trial_processes_stopped':True,'preserved_patched_MSXML_guest_registration_S_OK':True,'original_MSXML_candidate_installed':original['installed_sha256']['MSXML.DLL']==patch['sha256'],'original_MSJAVA_candidate_installed':original['installed_sha256']['MSJAVA.DLL']==java['sha256'],'original_registration_repair_verified':original['completed_successfully'],'ISO_updated_with_runtime_patches':False,'error_resolved':original['completed_successfully'],'next_step':'Verify original guest registration results and resumed Setup; inspect native kernel dispatch and prepare media integration'}
status.update({'captured_original_unsupported_instruction_exception':True,'captured_fault_module':'OLEDB32.DLL','captured_fault_PC':'0x1f660202','captured_fault_instruction':'LOCK CMPXCHG [ESI], ECX','MSXML_MSJAVA_original_opcode_exception_captured':False,'data_runtime_DLLs_corrected':7,'data_runtime_CMPXCHG_instances':22,'data_runtime_semantic_cases':22528,'total_runtime_DLLs_corrected':9,'total_runtime_unsupported_instances':{'CMPXCHG':24,'XADD':1},'original_runtime_application_readback_verified':True,'NTKERN_CPU_dispatch_audit_complete':False})
restore=O/'xml-java-repair/package-restore.json'
if restore.exists():
 status.update({'desktop_reached_user_confirmed':True,'twelve_DLL_registrations_S_OK_before_package_restore':True,'observed_package_recovery_error':'XMLDSO4.CAB: The system cannot find the file specified','original_missing_Java_CABs_restored':json.loads(restore.read_text())['readback_verified']})
mediafile=R/'reports/se-runtime-media/iso-build-v3.json'
if mediafile.exists():
 counts=json.loads((mediafile.parent/'instruction-counts.json').read_text())
 assert counts['entry_sites_including_installer_and_CPU_name']==28 and counts['original_encodings_changed_at_entries_including_installer_and_CPU_name']==55
 media=json.loads(mediafile.read_text());status.update({'ISO_updated_with_runtime_patches':True,'complete_ISO_revision':3,'complete_ISO_sha256':media['output_sha256'],'complete_ISO_DOS_extraction_verified':media['DOS_EXTRACT_on_386_verified'],'complete_ISO_new_full_Setup_tested':media['new_full_Setup_installation_tested']})
 status['next_step']='Test fresh full Setup from complete v3; verify Java recovery and native CPU dispatch'
 if restore.exists():status['setup_phase']='Original SE reached desktop; twelve DLL registrations S_OK; Java recovery completion pending'
(O/'status.json').write_text(json.dumps(status,indent=2))
en='''# Windows 98 SE: MSXML and Java compatibility repair for the 80386

## Current verification

The original installation passed the file-copy stage and reached final settings. Setup displayed an MSXML load error, followed by Java Package Manager errors for `xmldso4.cab`, `dajava.cab` and `iejava.cab` (“Class not registered”). Acknowledging these dialogs skips failed work; it does not repair the components. After the OLEDB32 invalid-instruction fault, the original emulator was paused and closed. A full verified disk checkpoint was saved. Nine runtime DLL corrections and the separately audited SYSDM CPU-name patch were applied with exclusive access and exact readback. The original guest was restarted; registration completion, Setup completion and the live CPU label remain pending. The ISO has not been updated with these runtime repairs.

One preserved guest log verifies that patched MSXML loaded at `0x79350000` and `DllRegisterServer` returned `S_OK` on a 386 diagnostic clone. Seven diagnostic trial starts were made, and all were stopped. Subsequent baseline and confirmation trials did not reach the structured probe; the baseline captured `C0000005` in a KERNEL32 loader routine after an interrupted ScanDisk. These are inconclusive controls and do not prove that MSXML caused that access violation. No original error trace establishing a fault at the incompatible MSXML/MSJAVA instructions was captured. This count is diagnostic starts, not seven fresh installations or an exhaustive manual-reset count.

## MSXML binary repair

Installed MSXML is identical to its original `WIN98_38.CAB` member: 512,000 bytes, SHA-256 `8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07`. All 121 direct imported functions/ordinals have exports in installed dependencies. This verifies copy identity and direct export availability, not every runtime dependency.

The helper at entry RVA `0x13D5` contains XADD at `0x13DD`; the helper at `0x194B` contains CMPXCHG at `0x1957`. Each entry gets a five-byte JMP to a position-independent wrapper. The wrappers use existing imports to resolve KERNEL32 `InterlockedExchangeAdd` and `InterlockedCompareExchange`, preserving return values, memory effects, callee-saved registers and stdcall stack cleanup. Volatile registers and flags follow the API contract. Original incompatible opcode bytes remain behind the detoured entries. Stub RVAs are `0x5E120` (164 bytes) and `0x5E070` (168 bytes). Code-section VirtualSize extends; file size, imports and base relocations stay unchanged.

Independent live page-table/code matching verified that the original SE KERNEL32 dispatch selects its 386-compatible VxD atomic services. KERNEL32 is not patched. There are 1,304 ABI comparisons at two load bases and 28,087 direct branch checks. Patched MSXML SHA-256: `9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e`.

## MSJAVA binary repair

Installed MSJAVA is identical to its original `WIN98_34.CAB` member: 942,080 bytes, SHA-256 `cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045`. Its real exchange loop starts at RVA `0x1448` and uses CMPXCHG at `0x1452`. The 18-byte body `8b4c24048b5424088b010fb11175fbc20800` becomes `8b4c24048b5424088bc287013bc0c2080090`, using an atomic memory XCHG supported by the 386. Nine bytes differ. This is one incompatible-opcode instance in one helper; the surrounding instruction rewrite is not nine instruction patches.

The replacement preserves EAX's old memory value, ECX, EDX, other registers, stack cleanup and the arithmetic flags of the successful original loop. It passed 8,256 semantic cases, including boundaries and random values, and 58,255 direct control-flow checks. No external direct branch enters the replaced body's interior; no relocation overlaps it. File size, imports, exports and relocations remain unchanged. Two CPUID sites at `0x29CB0` and `0x29CC4` remain unchanged; their presence alone does not prove they execute without a guard on the 386. Patched SHA-256: `775bdec30f7468b72f0a4e05ec062f82b46412a6f51509a2ba6f9ef01c8d7b0d`. This exact SE binary was audited independently; Me offsets/binaries are not transplanted.

## Registration and package recovery

The 13,312-byte, 386-compatible `REGFIX.EXE` registers twelve installed COM components, including MSXML and MSJAVA, and then repeats these exact SE distribution commands through `JavaPkgMgr_Install`:

- MSJAVA16.INF: `C:\\WINDOWS\\Java\\classes\\xmldso4.cab,0,0,0,0,4,26`
- AXA.INF: `C:\\WINDOWS\\SYSTEM\\dajava.cab,0,4,10,0610,0,14`
- IEFILES.INF: `C:\\WINDOWS\\SYSTEM\\iejava.cab,0,0,0,0,0,10`

The package callback is void; its return register is not interpreted as an HRESULT. The helper checks nonempty REG_SZ Path values for four `com\\ms\\xml` package namespaces (`dso`, `om`, `parser`, `util`) two `com\\ms\\dxmedia` namespaces (root and `rawcom`) and `com\\ms\\ie`. It records DLL load/export/HRESULT and package stages in `C:\\REGFIX.BIN` and clears its WIN.INI startup entry only if all registration and namespace checks succeed. Explorer remains the shell. Forty-six modeled success/failure cases passed. The complete combined helper has not yet run in the original guest. SHA-256: `ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5`.

## Application and scope

Close the emulator before any disk write. The actual application checkpoint was taken at the interrupted final-Setup OLEDB32 fault. The startup installer requires an empty existing WIN.INI run entry, an exact helper hash, exclusive disk access and a full verified disk backup. DLL installers require exact audited original/candidate hashes, exclusive access, complete file backups and exact readback. Then apply the separately audited SYSDM CPU-name change, restart and read actual guest results. No fixed processor string, product key, owner or organization is supplied by this repair. The runtime changes are additional to the earlier SE installer/CPU-name patch; they do not alter FE/Me instruction totals.
'''
es='''# Windows 98 SE: reparación de MSXML y Java para el 80386

## Verificación actual

La instalación original pasó la copia de archivos y llegó a la configuración final. Setup mostró un error de carga de MSXML y después avisos de Java Package Manager para `xmldso4.cab`, `dajava.cab` e `iejava.cab` (“Class not registered”). Aceptarlos omite el trabajo que falló; no repara los componentes. Después del fallo de instrucción ilegal en OLEDB32 se pausó y cerró el emulador original. Se guardó una copia completa verificada del disco. Se aplicaron las correcciones de nueve DLL y el parche independiente de nombre de CPU en SYSDM, con acceso exclusivo y lectura exacta posterior. Se reinició el invitado; quedan pendientes el registro completo, la finalización de Setup y el nombre de CPU en pantalla. La ISO todavía no incluye estas reparaciones de ejecución.

Un registro conservado del invitado comprueba que MSXML parcheado cargó en `0x79350000` y que `DllRegisterServer` devolvió `S_OK` en una copia de diagnóstico sobre el 386. Se realizaron siete arranques de diagnóstico y se cerraron todos. Las pruebas posteriores de control original y confirmación no llegaron al programa de registro; el control capturó `C0000005` en una rutina de carga de KERNEL32 después de interrumpir ScanDisk. Son controles inconclusos y no prueban que MSXML provocara esa infracción de acceso. No se capturó una excepción del error original que demuestre un fallo en las instrucciones incompatibles de MSXML/MSJAVA. El recuento corresponde a arranques de diagnóstico, no a siete instalaciones nuevas ni a todos los reinicios manuales.

## Reparación binaria de MSXML

MSXML instalado es idéntico al miembro original de `WIN98_38.CAB`: 512.000 bytes, SHA-256 `8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07`. Las 121 funciones u ordinales importados directamente encuentran exportaciones en las dependencias instaladas. Esto verifica la identidad de la copia y las exportaciones directas, no todas las dependencias durante la ejecución.

La rutina con entrada RVA `0x13D5` contiene XADD en `0x13DD`; la de `0x194B` contiene CMPXCHG en `0x1957`. Cada entrada recibe un JMP de cinco bytes a una rutina independiente de la dirección de carga. Se usan importaciones existentes para resolver `InterlockedExchangeAdd` e `InterlockedCompareExchange` de KERNEL32. Se conservan el resultado, los efectos sobre memoria, los registros preservados por la convención y la limpieza de pila stdcall. Los registros volátiles y las banderas siguen el contrato de la API. Los bytes incompatibles originales permanecen detrás de las entradas redirigidas. Las rutinas nuevas están en RVA `0x5E120` (164 bytes) y `0x5E070` (168 bytes). Se amplía VirtualSize de la sección de código; no cambian el tamaño del archivo, las importaciones ni las reubicaciones.

El mapeo independiente de tablas de páginas y bytes de código del invitado verificó que KERNEL32 original de SE selecciona sus servicios atómicos VxD compatibles con el 386. No se modifica KERNEL32. Pasaron 1.304 comparaciones del ABI en dos direcciones de carga y 28.087 comprobaciones de saltos directos. SHA-256 parcheado: `9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e`.

## Reparación binaria de MSJAVA

MSJAVA instalado es idéntico al miembro original de `WIN98_34.CAB`: 942.080 bytes, SHA-256 `cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045`. El bucle real de intercambio empieza en RVA `0x1448` y usa CMPXCHG en `0x1452`. Se sustituye el cuerpo de 18 bytes `8b4c24048b5424088b010fb11175fbc20800` por `8b4c24048b5424088bc287013bc0c2080090`, con XCHG de memoria atómico admitido por el 386. Difieren nueve bytes. Es una instancia de opcode incompatible en una rutina; la reescritura circundante no equivale a nueve instrucciones parcheadas.

Se conservan EAX con el valor anterior de memoria, ECX, EDX, los demás registros, la limpieza de pila y las banderas aritméticas del bucle original cuando tiene éxito. Pasaron 8.256 casos semánticos, con bordes y valores aleatorios, y 58.255 comprobaciones de flujo directo. Ningún salto directo externo entra al interior del cuerpo reemplazado; no hay reubicaciones superpuestas. Se conservan tamaño, importaciones, exportaciones y reubicaciones. Permanecen los dos CPUID de `0x29CB0` y `0x29CC4`: su presencia no demuestra que se ejecuten sin protección en el 386. SHA-256 parcheado: `775bdec30f7468b72f0a4e05ec062f82b46412a6f51509a2ba6f9ef01c8d7b0d`. Se auditó este binario exacto de SE de forma independiente; no se trasplantan binarios ni desplazamientos de Me.

## Recuperación del registro y los paquetes

`REGFIX.EXE`, compatible con 386 y de 13.312 bytes, registra doce componentes COM instalados, incluidos MSXML y MSJAVA, y después repite mediante `JavaPkgMgr_Install` las órdenes exactas de la distribución SE:

- MSJAVA16.INF: `C:\\WINDOWS\\Java\\classes\\xmldso4.cab,0,0,0,0,4,26`
- AXA.INF: `C:\\WINDOWS\\SYSTEM\\dajava.cab,0,4,10,0610,0,14`
- IEFILES.INF: `C:\\WINDOWS\\SYSTEM\\iejava.cab,0,0,0,0,0,10`

La función de paquetes no devuelve HRESULT; no se interpreta su registro de retorno como tal. El programa comprueba valores Path REG_SZ no vacíos en cuatro namespaces `com\\ms\\xml` (`dso`, `om`, `parser`, `util`) dos `com\\ms\\dxmedia` (raíz y `rawcom`) y `com\\ms\\ie`. Registra carga, exportación, HRESULT y etapas de paquetes en `C:\\REGFIX.BIN`. Solo vacía su entrada de inicio en WIN.INI si todos los registros y comprobaciones de namespaces tienen éxito. Explorer sigue siendo el shell. Pasaron cuarenta y seis casos modelados de éxito y fallo. El programa conjunto aún no se ha ejecutado en el invitado original. SHA-256: `ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5`.

## Aplicación y alcance

Hay que cerrar el emulador antes de escribir el disco. Se aplicó el conjunto desde una copia de la configuración final interrumpida por el fallo de OLEDB32. El instalador del inicio exige que run de WIN.INI esté vacío, hash exacto del programa, acceso exclusivo y copia completa verificada del disco. Los instaladores de las DLL exigen hashes originales/candidatos exactos, acceso exclusivo, copias completas de archivos y verificación posterior de lectura. Después corresponde aplicar la corrección independiente de nombre de CPU en SYSDM, arrancar y leer los resultados reales. Esta reparación no impone nombre de procesador, clave de producto, propietario ni organización. Los cambios de ejecución son adicionales al parche anterior del instalador/nombre de CPU de SE; no cambian los recuentos de FE/Me.
'''
table='\n'.join('| '+Path(x['file']).name+' | '+str(x['unsupported_cmpxchg_instances'])+' | '+str(x['semantic_cases'])+' |' for x in data)
extra_en='''## Additional data-runtime corrections and captured failure

The original Regsvr32 Details dialog identified an invalid instruction in OLEDB32.DLL at `0x1F660202`. The captured `C000001D` record and exact installed binary map this to RVA `0x40202`, bytes `F0 0F B1 0E`: `LOCK CMPXCHG [ESI], ECX`. This is direct evidence for the OLEDB32 failure; it does not establish the cause of the earlier MSXML or Java dialogs.

Seven independently audited SE DLLs receive 22 inline CMPXCHG detours. Existing GetModuleHandleA/GetProcAddress imports resolve the verified 386-compatible KERNEL32 InterlockedCompareExchange service. Helpers preserve registers, stack, memory effects and arithmetic flags. Trampolines preserve displaced instructions; branch entries and relocation overlaps were checked. File lengths and import/relocation entries remain unchanged; used zero section padding is made executable and retained. Two load bases and two flag states are included in 22,528 semantic comparisons.

| DLL | CMPXCHG sites | Semantic cases |
| --- | ---: | ---: |
'''+table+'''

Together with MSXML and MSJAVA, nine DLLs bypass or replace 25 incompatible opcode instances: 24 CMPXCHG and one XADD. This is a count of incompatible opcode instances, not all rewritten surrounding instructions, changed bytes or added helper instructions. The separate installer and SYSDM naming changes are excluded. All nine runtime candidates and SYSDM were applied to the original disk with a full backup and exact readback; guest completion is still unverified.

The source-code audit found no CMPXCHG/XADD/BSWAP/CPUID candidates in SE VDHCP, VIP, VTCP or MSOERT2 executable sections. NTKERN contains both later-CPU instructions and adjacent 386 alternatives; its dispatch audit is unfinished, so native coverage is not yet declared complete. Two SQLOLEDB BSWAP-ESP patterns appear in a likely data region and were not blindly replaced. No full clean installation using media containing this combined set has been completed. The current ISO still lacks these runtime corrections.

'''
extra_es='''## Correcciones adicionales de datos y fallo capturado

Details de Regsvr32 identificó una instrucción ilegal en OLEDB32.DLL en `0x1F660202`. El registro `C000001D` capturado y el binario instalado exacto sitúan el fallo en RVA `0x40202`, bytes `F0 0F B1 0E`: `LOCK CMPXCHG [ESI], ECX`. Es evidencia directa del fallo de OLEDB32; no demuestra la causa de los avisos anteriores de MSXML o Java.

Siete DLL de SE auditadas independientemente reciben 22 redirecciones de CMPXCHG. Las importaciones existentes GetModuleHandleA/GetProcAddress resuelven InterlockedCompareExchange de KERNEL32, cuyo servicio compatible con 386 fue verificado. Las rutinas conservan registros, pila, efectos sobre memoria y banderas aritméticas. Los trampolines conservan instrucciones desplazadas; se comprobaron entradas de saltos y reubicaciones superpuestas. No cambian tamaños ni entradas de importación/reubicación; el relleno cero utilizado se marca ejecutable y se conserva. Las 22.528 comparaciones semánticas incluyen dos direcciones de carga y dos estados de banderas.

| DLL | Instancias CMPXCHG | Casos semánticos |
| --- | ---: | ---: |
'''+table+'''

Con MSXML y MSJAVA, nueve DLL evitan o sustituyen 25 instancias de opcodes incompatibles: 24 CMPXCHG y un XADD. Este recuento no incluye todas las instrucciones circundantes reescritas, los bytes cambiados ni las instrucciones auxiliares nuevas. Tampoco incluye los cambios independientes del instalador y del nombre en SYSDM. Se aplicaron los nueve candidatos y SYSDM al disco original, con copia completa y lectura posterior exacta; todavía no se ha verificado la finalización en el invitado.

La auditoría del código original no encontró candidatos CMPXCHG/XADD/BSWAP/CPUID en las secciones ejecutables de VDHCP, VIP, VTCP o MSOERT2 de SE. NTKERN contiene instrucciones de procesadores posteriores y alternativas contiguas para 386; falta terminar la auditoría de su selección, por lo que aún no se declara completa la cobertura nativa. Dos patrones BSWAP-ESP de SQLOLEDB aparecen en una región probablemente de datos y no se sustituyeron a ciegas. No se ha completado una instalación limpia desde medios que incluyan todo este conjunto. La ISO actual todavía no contiene las correcciones de ejecución.

'''
en=en.replace('## MSXML binary repair',extra_en+'## MSXML binary repair')
es=es.replace('## Reparación binaria de MSXML',extra_es+'## Reparación binaria de MSXML')
if restore.exists():
 en=en.replace('The original guest was restarted; registration completion, Setup completion and the live CPU label remain pending.','The original guest was restarted and reached the desktop; all twelve DLL registrations returned S_OK. Java recovery completion and the live CPU label remain pending.')
 es=es.replace('Se reinició el invitado; quedan pendientes el registro completo, la finalización de Setup y el nombre de CPU en pantalla.','Se reinició el invitado y llegó al escritorio; las doce DLL devolvieron S_OK al registrarse. Quedan pendientes la recuperación Java completa y el nombre de CPU en pantalla.')
 en=en.replace('The complete combined helper has not yet run in the original guest.','The combined helper ran in the original guest: all twelve registrations returned S_OK; Java package recovery remains pending after restoring the missing sources.')
 es=es.replace('El programa conjunto aún no se ha ejecutado en el invitado original.','El programa conjunto se ejecutó en el invitado original: los doce registros devolvieron S_OK; falta confirmar la recuperación Java después de restaurar las fuentes ausentes.')
 en=en.replace('## MSXML binary repair','''## Desktop recovery: missing Java package sources

The user confirmed that SE reached the desktop. The first combined recovery log records S_OK from all twelve DLL registrations, including MSXML, MSJAVA and OLEDB32. It then stopped inside the XMLDSO4 package callback while a dialog reported “The system cannot find the file specified”. A targeted FAT read found all three expected CAB source files absent. The earlier installed IEJAVA source had been readable before this recovery, so source availability must be rechecked after Setup.

The three exact original members were extracted through Microsoft FDI from WIN98_22.CAB (XMLDSO4 and IEJAVA) and WIN98_60.CAB (DAJAVA), restored to the original INF destination paths on the closed disk, and read back exactly. A second full disk backup preserves the desktop checkpoint. DLL corrections and startup configuration were retained. The complete recovery script now checks these source files and restores missing packages before boot. No new CPU instruction substitutions were required for this file-not-found error. Guest Java namespace checks and final startup cleanup still need confirmation after the restart.

## MSXML binary repair''')
 es=es.replace('## Reparación binaria de MSXML','''## Recuperación en el escritorio: fuentes Java ausentes

El usuario confirmó que SE llegó al escritorio. El primer registro de recuperación conjunta contiene S_OK de las doce DLL, incluidas MSXML, MSJAVA y OLEDB32. Después se detuvo dentro de la función de XMLDSO4 mientras un aviso decía “The system cannot find the file specified”. La lectura dirigida de FAT confirmó que faltaban los tres CAB en sus rutas esperadas. IEJAVA se había podido leer antes de esta recuperación, por lo que hay que comprobar otra vez la disponibilidad de las fuentes después de Setup.

Se extrajeron los tres miembros originales exactos mediante Microsoft FDI de WIN98_22.CAB (XMLDSO4 e IEJAVA) y WIN98_60.CAB (DAJAVA). Se restauraron en los destinos originales del INF, con el disco cerrado, y se verificaron mediante lectura exacta. Otra copia completa conserva el estado del escritorio. Se conservaron las DLL corregidas y la configuración de inicio. El programa de recuperación completa ahora comprueba estas fuentes y restaura las ausentes antes del arranque. Este error de archivo ausente no requirió nuevas sustituciones de instrucciones de CPU. Falta confirmar los namespaces Java y la limpieza del inicio después del reinicio.

## Reparación binaria de MSXML''')
if mediafile.exists():
 en=en.replace('The ISO has not been updated with these runtime repairs.','Revision 3 now contains these runtime repairs in the actual CAB members; see the media section below.')
 en=en.replace('The current ISO still lacks these runtime corrections.','Revision 3 now contains these runtime corrections; its fresh full Setup remains untested.')
 es=es.replace('La ISO todavía no incluye estas reparaciones de ejecución.','La revisión 3 ya contiene estas reparaciones en los miembros reales de los CAB; véase la sección de medios.')
 es=es.replace('La ISO actual todavía no contiene las correcciones de ejecución.','La revisión 3 ya contiene estas correcciones; falta probar Setup completo desde cero.')
 dos=media['DOS_EXTRACT_on_386_verified']
 en+='\n## Complete SE ISO revision 3\n\n`'+Path(media['output_iso']).name+'` includes all nine runtime DLLs, SYSDM in its original continued CAB chain, W98SETUP CPU gating and an interactive boot floppy with blank name/organization fields and no key. Nine CABs are replaced; original CFFILE tables, member offsets, sizes, folder indices, split markers, cabinet links and unmodified compressed streams are retained. Seven complete folder chains are recompressed as MSZIP. Host Microsoft FDI verified all member instances in the nine modified CABs, including 523 unchanged member instances. ISO9660 and Joliet comparisons verified all 3,533 original file payloads in each namespace against the original or exact replacement.\n\nThe FIX386 folder additionally contains three original Java package CABs, the tested registration helper and an optional REPAIR.INF. The INF copies the sources and schedules registration on reboot, for interrupted installations in C:\\WINDOWS with an empty WIN.INI run field. It is included as a recovery tool, not automatically installed by fresh Setup; INF deployment remains untested. Direct corrected CAB installation is the default path.\n\nSHA-256: `'+media['output_sha256']+'`. DOS extraction with original SE EXTRACT.EXE on the 386 '+('verified all thirteen target/package files exactly.'if dos else'is in progress; no successful result is assumed.')+' A complete fresh Setup installation from this ISO has not been tested. Native NTKERN dispatch and end-to-end Java recovery remain unverified. Earlier media and original source are preserved.\n'
 es+='\n## ISO completa de SE, revisión 3\n\n`'+Path(media['output_iso']).name+'` incluye las nueve DLL, SYSDM en su cadena original de CAB divididos, la comprobación de CPU en W98SETUP y un disquete interactivo con nombre/organización vacíos y sin clave. Se reemplazan nueve CAB; se conservan tablas CFFILE, desplazamientos y tamaños de miembros, índices de carpetas, marcas de división, enlaces entre CAB y flujos comprimidos no modificados. Se recomprimen siete cadenas completas como MSZIP. Microsoft FDI verificó todos los miembros de los nueve CAB modificados, incluidas 523 instancias de archivos intactos. La comparación ISO9660/Joliet verificó los 3.533 archivos originales de cada espacio de nombres contra el original o su reemplazo exacto.\n\nFIX386 también contiene tres CAB Java originales, el programa de registro probado y REPAIR.INF opcional. El INF copia las fuentes y programa el registro al reiniciar, para instalaciones interrumpidas en C:\\WINDOWS con run vacío en WIN.INI. Es una herramienta de recuperación incluida, no se instala automáticamente con Setup nuevo; falta probar su despliegue INF. Setup usa por defecto los CAB corregidos directamente.\n\nSHA-256: `'+media['output_sha256']+'`. La extracción con EXTRACT.EXE original de SE en el 386 '+('verificó exactamente los trece archivos objetivo/paquetes.'if dos else'está en curso; no se da por aprobada.')+' No se ha probado Setup nuevo completo desde esta ISO. Falta confirmar la selección de NTKERN y la recuperación Java completa. Se conservan los medios anteriores y la fuente original.\n'
 en+='\nThe entry-range inventory independently disassembles the exact originals. Runtime patches have 25 entry sites, intersecting 54 original instruction positions; 52 original encodings differ at those positions. Including two SYSDM JE changes and one W98SETUP TEST change gives 28 sites, 57 positions and 55 changed original encodings. Partially overwritten instructions are included; displaced instructions count as changed at the old address even when their behavior is retained in a trampoline. Added helper/trampoline instructions and PE metadata changes are excluded. These counts are distinct from the 25 incompatible opcode instances.\n'
 es+='\nEl inventario de entradas desensambla los originales exactos de forma independiente. Los cambios de ejecución tienen 25 sitios de entrada que afectan 54 posiciones originales; difieren 52 codificaciones en esas posiciones. Con los dos JE de SYSDM y el TEST de W98SETUP suman 28 sitios, 57 posiciones y 55 codificaciones originales cambiadas. Se incluyen instrucciones parcialmente sobrescritas; las desplazadas se cuentan como cambiadas en su dirección anterior aunque el trampolín conserve su comportamiento. No se cuentan instrucciones auxiliares nuevas ni cambios de metadatos PE. Son recuentos distintos de las 25 instancias de opcodes incompatibles.\n'
 if dos and media.get('tested_CAB_payloads_unchanged_after_INF_update'):
  en+='\nAfter DOS testing, the optional recovery INF was updated to use CopyFiles flag 32 for nested CAB sources, matching the original SE XML package INF. The final ISO has different directory/volume metadata and that INF payload; all tested CAB extents and hashes in ISO9660/Joliet and the boot image were independently verified unchanged. The DOS report retains both the tested pre-INF ISO hash and final ISO hash with explicit CAB bindings. This metadata/tool update is not another CPU patch or a repeated full installation.\n'
  es+='\nDespués de las pruebas DOS, el INF opcional recibió la bandera CopyFiles 32 para las fuentes CAB, como el INF original del paquete XML de SE. Cambian ese INF y metadatos de directorios/volumen; se verificaron independientemente iguales las posiciones y hashes de todos los CAB probados en ISO9660/Joliet y el arranque. El informe DOS conserva el hash anterior probado y el hash final con correspondencias explícitas de CAB. No es otro parche de CPU ni otra instalación completa.\n'
(O/'README.md').write_text(en+'\n'+es,encoding='utf-8')
print('Updated bilingual report: original runtime patches applied; combined guest verification pending.')
