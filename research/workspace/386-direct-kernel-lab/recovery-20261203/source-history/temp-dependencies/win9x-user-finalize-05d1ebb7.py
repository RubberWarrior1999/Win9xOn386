from pathlib import Path
import collections,hashlib,json,shutil,zipfile,os
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'user-cas-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp')
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=json.loads((O/'raw-user-CMPXCHG.json').read_text());boundary=json.loads((O/'PE-boundary-review.json').read_text());audit=json.loads((O/'audit-summary.json').read_text());ne=json.loads((O/'NE-review.json').read_text());tests=json.loads((O/'CPL3-tests.json').read_text());bits=json.loads((O/'bit-result-tests.json').read_text());reject=json.loads((O/'rejected-replacements-tests.json').read_text());priv=json.loads((O/'privilege-audit.json').read_text());calls=json.loads((O/'CAS-callers.json').read_text())
lookup={(r['system'],r['file'],s['rva']):s for r in raw for s in r['sites']}
for r in boundary:
 for s in r['sites']:
  current=lookup[(r['system'],r['file'],s['rva'])];s['raw_classification']=current['classification'];s['loop']=current.get('loop')
(O/'PE-boundary-review.json').write_text(json.dumps(boundary,indent=2))
decisions=[]
for row in boundary:
 for s in row['sites']:
  kind=s['raw_classification'];status=s['boundary']
  if status.startswith('opcode bytes inside'):decision='Exclude this raw hit as an instruction: it lies inside another reached operand.'
  elif kind.startswith('real-CAS-helper'):decision='Preserve conditional CAS. Review callers separately; a reusable helper cannot become an unconditional exchange.'
  elif kind=='fixed-value-retry-candidate':decision='Already optimized: MSJAVA fixed exchange uses guarded XCHG in the existing v2/R3 payload; verified in CPL3.'
  elif kind.startswith('publication'):decision='Preserve CAS and initialization-before-publication ordering; XCHG after publication is unsafe.'
  elif kind.startswith('conditional-or-waiting'):decision='Preserve retry guards, count limits, waits and conditional updates.'
  elif row['file']in ['esshared.dll','mtxdm.dll','odbc32.dll']and status.startswith('CMPXCHG reached'):decision='Preserve conditional lock/count, slow-path or lazy initialization operation; no unconditional LOCK/XCHG equivalence.'
  elif row['file']in ['msdatl2.dll','oledb32.dll','msdart32.dll']and status.startswith('CMPXCHG reached'):decision='Conditional fast path or publication: preserve comparison; desired value depends on live state.'
  else:decision='No blind rewrite. Boundary, indirect/generated path or dataflow is unproved.'
  decisions.append({'system':row['system'],'file':row['file'],'source_sha256':row['sha256'],**s,'decision':decision})
caller_decisions=[]
for c in calls:
 lp=c['loop'];kind=lp['kind']if lp else''
 if c['file']=='odbc32.dll'and c['call_rva']in ['0x22459','0x2ca29']:decision='Reject XCHG: same slot field is incremented in the slow path and may equal 2; tested with actual CAS caller/helper.'
 elif c['file']=='shlwapi.dll'and c['system']=='me'and c['call_rva']=='0x2af72':decision='Reject XCHG: losing candidate is freed by LocalFree; unconditional publication leaves a dangling global pointer.'
 elif kind.startswith('publication'):decision='Reject unconditional exchange: link initialization must precede publishing the node; preserve CAS retry.'
 elif kind.startswith('crosses-function'):decision='Not a valid local retry loop: backward scan crosses RET/function boundary; preserve original conditional call.'
 else:decision='Preserve conditional helper/import call; unconditional update invariant is not proved.'
 caller_decisions.append({**c,'decision':decision})
(O/'site-decisions.json').write_text(json.dumps(decisions,indent=2));(O/'caller-decisions.json').write_text(json.dumps(caller_decisions,indent=2))
bc=dict(collections.Counter(s['boundary']for r in boundary for s in r['sites']))
iso=[]
for r in json.loads((P/'r3/ISO-build.json').read_text()):
 f=Path(r['output']);digest=hashlib.file_digest(f.open('rb'),'sha256').hexdigest();assert digest==r['sha256'],f
 iso.append({'system':r['system'],'path':str(f),'bytes':f.stat().st_size,'sha256':digest,'unchanged':True})
summary={'date':'2026-12-02','status':'Expanded user-mode CAS review complete within recorded static scope; no additional binary rewrite justified',
 'additional_Windows_instruction_sites_changed':0,'additional_ISO_binary_changes':0,'ISO_revision':'R3 retained',
 'raw_PE':audit,'PE_boundary_counts':bc,'NE_modules_scanned':ne['NE_modules_scanned'],'NE_raw_sites':ne['raw_sites'],
 'CPL3_actual_binary_comparisons':tests['actual_binary_comparisons'],'CPL3_synthetic_comparisons':tests['template_comparisons']+bits['comparisons'],
 'counterexample_families':reject['passed_counterexamples'],'CPL3_IOPL':0,'privilege_audit_generated_PE_blocks':priv['user_explicit_code_blocks'],
 'additional_CLI_STI_HLT_in_audited_user_blocks':0,'full_86Box_boots_or_installations_this_review':0,'ISO':iso,
 'limitations':['Static inventory covers top-level distribution payloads already extracted; nested optional cabinets and runtime-generated code are not an exhaustive universe.',
 'Raw opcode hits are not executable instruction proof. Unresolved boundaries and indirect/generated paths remain explicitly unresolved.',
 'CPL3 tests use Unicorn and modeled RAM interference, not the full Windows scheduler/exception dispatcher or a new 86Box installation.',
 'No additional safe CMPXCHG-to-LOCK/XCHG site was established. Existing runtime handling and conditional algorithms remain intact.']}
(O/'summary.json').write_text(json.dumps(summary,indent=2))
table_es='\n'.join('| '+r['system']+' | '+r['file']+' | '+str(r['comparisons'])+' |'for r in tests['actual_files'])
table_en=table_es
common_refs='[InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange).'
es=f'''# Revisión de CMPXCHG en modo usuario: 98 FE, 98 SE y Me

Fecha: 2 de diciembre de 2026. Resultado: **cero sitios adicionales modificados**. Se conservan las ISO **386 ISA R3**, con sus hashes verificados. Esta revisión amplía y corrige el análisis; no crea una revisión de medios sin cambios binarios.

## Cobertura y correcciones del análisis

Se buscaron los bytes 0F B0/B1 en todas las secciones ejecutables PE de los archivos inventariados, además de llamadas directas a auxiliares CAS reconocidos y a imports/thunks de InterlockedCompareExchange. Se encontraron {audit['raw_sites']} coincidencias en {audit['user_PE_modules_with_raw_opcode']} módulos PE tratados con restricciones de usuario. De ellas, 19.868 pisan campos HIGHLOW de reubicación y seis pertenecen a directorios PE declarados; no son sitios aceptados para reescritura. Los {sum(bc.values())} casos restantes se documentan por dirección y SHA-256 en site-decisions.json.

La pasada desde entradas/exportaciones y flujo directo encontró 55 coincidencias CMPXCHG y 53 coincidencias dentro de operandos de otras instrucciones. Quedaron 318 sin demostrar mediante ese flujo. Esto es evidencia estática acotada: no alcanzar un sitio no prueba que sea un dato, y llegar desde una exportación no demuestra todos sus usos. Los auxiliares con patrón exacto y las funciones conocidas tienen evidencia adicional separada. Ningún módulo agotó el presupuesto de esta pasada.

Se reconocieron 17 auxiliares/thunks y se revisaron {audit['CAS_helper_or_import_calls']} llamadas. De las 14 regiones con un salto hacia atrás, nueve inicializan un enlace antes de publicar un nodo, dos recorren slots con un contador y tres cruzaban un límite de función; no eran bucles locales válidos. La variante de SHLWAPI con marco EBP se añadió a los patrones reconocidos. Se conservan por separado las convenciones cdecl y stdcall y la limpieza real de pila.

También se revisaron los segmentos de código de {ne['NE_modules_scanned']} archivos NE, respetando USE16/USE32: {ne['code_segments']} segmentos, {ne['code_bytes']} bytes y {ne['raw_sites']} coincidencias crudas. No se convierten esas coincidencias en instrucciones por suposición. NE-review.json conserva segmento, modo y contexto. La revisión no demuestra todas las entradas segmentadas ni todo el código generado por controladores.

La cabecera PE Subsystem=NATIVE **no basta para decidir el privilegio de ejecución**. MTXDM.DLL de Me se trata como DLL de usuario y no puede recibir CLI. Esta corrección del análisis no exige retirar un CLI de MTXDM: las alternativas nuevas con CLI de R2/R3 corresponden a ACPI/NTKERN, no a esa DLL. SYS/VXD/PDR/MPD se excluyen de la clasificación de usuario; las demás extensiones conservan la restricción de no añadir instrucciones privilegiadas.

## Sustituciones existentes que se conservan

- MSJAVA.DLL de SE y Me: el bucle de intercambio fijo ya usa XCHG en la ruta 386. No calcula una suma ni depende de otra condición del algoritmo.
- WBEMCOMN.DLL de FE, SE y Me: XADD cuyo valor anterior se descarta ya usa LOCK ADD. Es una conversión de XADD; no se cuenta como una nueva conversión de CMPXCHG.
- KERNEL32!InterlockedExchange ya usa XCHG en los tres originales. InterlockedCompareExchange conserva su comparación; un auxiliar reutilizable no puede convertirse globalmente en intercambio incondicional.
- Se mantiene el selector: 386 toma la alternativa; 486 sin CPUID se reconoce mediante AC y conserva las instrucciones nativas; 486 con CPUID y Pentium también toman la ruta nativa. No se añaden CLI/STI en usuario.

## Casos descartados con contraejemplos

| Archivo y dirección RVA | Sustitución descartada | Diferencia comprobada |
| --- | --- | --- |
| ODBC32 SE, 0x8494 | LOCK INC | Con 0x3fe→0x3ff antes de la operación, el original vuelve a comprobar el límite y conserva 0x3ff; INC escribe 0x400. |
| ODBC32 SE, 0x84fc | XCHG por cero | Con 1→2 antes de actualizar, el original conserva 2; XCHG lo borra. |
| MSDART32 Me, 0x1ef2 | XCHG y después inicializar el enlace | Un lector puede observar el nodo publicado con un enlace sin inicializar, aunque el estado final coincida. |
| ODBC32 SE 0x22459 / Me 0x2ca29 | XCHG por uno | La ruta lenta usa InterlockedIncrement sobre el mismo campo: 2 es un valor posible. CAS 0→1 conserva 2; XCHG lo convierte en 1. |
| SHLWAPI Me, 0x2af72 | XCHG del búfer global | El perdedor llama LocalFree sobre su búfer candidato. Publicarlo incondicionalmente dejaría un puntero global colgante. |

rejected-replacements-tests.json contiene los cinco grupos de contraejemplos. Se ejecutan fragmentos binarios originales y candidatos deliberadamente ingenuos en memoria del emulador; **ninguno de esos candidatos se aplicó a archivos de Windows o a las ISO**. En SHLWAPI se comprueba el puntero y se lee la rama original hacia LocalFree; no se emula el heap completo de Windows.

Los restantes casos de ESSHARED, ODBC y MTXDM incluyen comprobaciones de estado, campos de bits, esperas y rutas lentas. Los enlaces de MSADCE/MSADO15/MSADOMD/MSADRH15/MSJRO/SQLOLEDB y otros conservan la inicialización previa a publicación. Ignorar el valor devuelto no convierte por sí solo una escritura condicional en una incondicional.

## Pruebas nuevas

La entrada a usuario se realiza con IRETD y descriptores GDT de DPL 3; no es una etiqueta CS modificada sin transición de privilegio. CPL=3 e IOPL=0. Como controles, CLI, STI y HLT generan #GP(13), y POPFD no puede borrar IF.

| Sistema | Binario real | Comparaciones |
| --- | --- | --- |
{table_es}

Total: **20.480 comparaciones de binarios reales**. Incluyen cuatro perfiles de CPU, dos estados de banderas con IF=0/1, cuatro alineaciones, valores límite e interferencia de memoria antes de la operación atómica. En el intercambio fijo se fuerza el fallo del primer CMPXCHG y su reintento. Se comparan registros generales, EFLAGS, memoria destino y pila viva. Los binarios probados siguen siendo los que usa R3; sus hashes constan en CPL3-tests.json.

Se probaron además 3.456 comparaciones sintéticas de INC/DEC/ADD/SUB/AND/OR/XOR/NOT/NEG/BTS/BTR/BTC, con resultados completos muertos, y 864 de BTS/BTR/BTC que devuelven expresamente el bit anterior mediante CF. Total sintético: **4.320**. Estas plantillas no representan sitios nuevos de Windows. Registros, banderas o variables locales vivos, índices de bit variables, direcciones MMIO o condiciones del algoritmo requieren su propia demostración.

El desensamblado de 358 bloques PE generados de usuario, 10.721 instrucciones, no encontró CLI/STI/HLT. Incluye guardas y bytes explícitos de alternativas R2/R3. Los campos v2 fallback-copy vacíos remiten a auxiliares antiguos y no se cuentan como cuerpos completos auditados; NE/LE quedan fuera de esta comprobación concreta de manifiestos.

## Archivos, reproducción y límites

Las tres ISO R3 conservan exactamente sus hashes. No se reconstruyen CAB ni medios porque no hay nuevos cambios de instrucciones. Se actualizan estos informes, los README de R3 y su paquete de fuentes/documentación. ISO-unchanged.json y summary.json identifican los medios. No se agrega información personal ni una clave al medio.

Fuentes en source/: ejecutar win9x-user-cas-audit.py, win9x-user-boundaries.py, win9x-user-cpl3-tests.py, win9x-user-bit-results.py, win9x-user-counterexamples.py, win9x-user-privilege-audit.py y el finalizador. Los scripts auxiliares conservan correcciones parciales reproducibles. Se necesitan los binarios originales, manifiestos y dependencias Python del laboratorio existente.

No hubo arranques ni instalaciones nuevos en 86Box durante esta revisión. Unicorn no emula aquí el planificador, el despachador de excepciones ni todos los dispositivos de Windows. Los imports/callbacks indirectos, código generado, contenedores opcionales anidados y límites de instrucciones no resueltos impiden afirmar que todos los caminos de todos los componentes estén demostrados. Las condiciones y el manejo de ejecución existentes se conservan; no se hace una sustitución ciega.

Referencias de semántica de las API: {common_refs} Los sitios y resultados específicos proceden de los archivos locales identificados por hash; las páginas actuales no se usan para inferir la disponibilidad histórica de una API.
'''
en=f'''# User-mode CMPXCHG review: Windows 98 FE, 98 SE and Me

Date: December 2, 2026. Result: **zero additional Windows instruction sites changed**. The **386 ISA R3** ISOs remain current and their hashes were verified. This review expands and corrects the analysis; it does not create a media revision without binary changes.

## Scope and analysis corrections

All executable PE sections in the existing inventory were searched for raw 0F B0/B1 bytes, alongside direct calls to recognized CAS helpers and InterlockedCompareExchange imports/thunks. There were {audit['raw_sites']} raw matches in {audit['user_PE_modules_with_raw_opcode']} PE modules treated with user-mode restrictions. Of these, 19,868 overlap HIGHLOW relocation fields and six lie in declared PE directories; they are not accepted rewrite sites. The remaining {sum(bc.values())} matches have per-RVA, per-SHA-256 decisions in site-decisions.json.

An entry/export/direct-flow pass reached 55 CMPXCHG matches and identified 53 matches inside other instruction operands. Another 318 were not established by that flow. This is bounded static evidence: failure to reach a site does not prove data, and reaching it from an export does not establish every use. Exact helper patterns and known functions have separate supporting evidence. No module exhausted this pass's budget.

Seventeen helpers/thunks and {audit['CAS_helper_or_import_calls']} calls were recorded. Of fourteen regions with backward branches, nine initialize a link before publishing a node, two search slots holding a count, and three crossed a function boundary rather than forming a valid local retry loop. The EBP-frame SHLWAPI helper variant was added. cdecl/stdcall and actual callee stack cleanup are recorded separately.

Code segments in {ne['NE_modules_scanned']} NE modules were also searched, respecting USE16/USE32: {ne['code_segments']} segments, {ne['code_bytes']} bytes and {ne['raw_sites']} raw matches. NE-review.json retains segment, mode and context. These hits are not automatically promoted to executable instructions; segmented entries and driver-generated code are not completely proven.

PE Subsystem=NATIVE **does not establish execution privilege**. Me's MTXDM.DLL is treated as a user DLL and must not receive CLI. No MTXDM binary rollback is required by this correction: the new R2/R3 CLI alternatives belong to ACPI/NTKERN, not that DLL. SYS/VXD/PDR/MPD files are excluded from the user category; other extensions retain the no-new-privileged-instructions restriction.

## Existing replacements retained

- SE/Me MSJAVA.DLL: fixed-value exchange retries already use XCHG on the 386 path. They do not recompute an arithmetic update or implement an additional algorithmic condition.
- FE/SE/Me WBEMCOMN.DLL: XADD with a discarded old value already uses LOCK ADD. This is an XADD conversion, not a new CMPXCHG conversion.
- KERNEL32!InterlockedExchange already uses XCHG in all three originals. InterlockedCompareExchange remains conditional; a reusable CAS helper cannot globally become an unconditional exchange.
- The selector remains: 386 uses the fallback; a non-CPUID 486 is distinguished through AC and keeps native instructions; CPUID-capable 486 and Pentium use the native path too. No user CLI/STI is introduced.

## Rejected candidates with counterexamples

| File and RVA | Rejected replacement | Demonstrated difference |
| --- | --- | --- |
| SE ODBC32, 0x8494 | LOCK INC | If 0x3fe changes to 0x3ff just before the atomic update, the original rechecks the limit and leaves 0x3ff; INC writes 0x400. |
| SE ODBC32, 0x84fc | XCHG zero | If 1 changes to 2 before updating, the original preserves 2; XCHG clears it. |
| Me MSDART32, 0x1ef2 | XCHG followed by link initialization | A reader can observe a published node with an uninitialized link even when final memory matches. |
| SE ODBC32 0x22459 / Me 0x2ca29 | XCHG one | The slow path calls InterlockedIncrement on the same field: 2 is reachable. CAS 0→1 preserves 2; XCHG changes it to 1. |
| Me SHLWAPI, 0x2af72 | XCHG global buffer | The loser calls LocalFree on its candidate buffer. Publishing it unconditionally would leave a dangling global pointer. |

rejected-replacements-tests.json records the five counterexample families. Original binary slices and deliberately naive candidates execute in emulator memory; **none of those candidates was applied to Windows files or ISOs**. The SHLWAPI test checks the pointer and reads the original LocalFree branch; it does not emulate the Windows heap.

Other ESSHARED/ODBC/MTXDM operations have state checks, bitfields, waits and slow paths. MSADCE/MSADO15/MSADOMD/MSADRH15/MSJRO/SQLOLEDB and related linked-list paths retain initialization-before-publication ordering. An ignored return value alone does not make a conditional write equivalent to an unconditional one.

## New tests

User mode is entered through IRETD with DPL 3 GDT descriptors, not a CS label assignment without a privilege transition. CPL=3, IOPL=0. Control probes confirm CLI/STI/HLT raise #GP(13), and POPFD cannot clear IF.

| System | Actual binary | Comparisons |
| --- | --- | --- |
{table_en}

Total: **20,480 actual-binary comparisons**. They cover four CPU profiles, two flag states with IF clear/set, four alignments, boundary values and a modeled memory update before the atomic operation. Fixed exchanges are forced to fail their first original CMPXCHG and retry. GPRs, EFLAGS, target memory and live stack are compared. Tested binaries are still those used by R3; their hashes are in CPL3-tests.json.

There are also 3,456 synthetic comparisons for INC/DEC/ADD/SUB/AND/OR/XOR/NOT/NEG/BTS/BTR/BTC with dead full-value results, plus 864 BTS/BTR/BTC comparisons explicitly returning the previous bit through CF: **4,320 synthetic comparisons** total. These templates are not additional Windows patch sites. Live registers/flags/locals, variable bit indices, MMIO targets and algorithm conditions require separate proofs.

Disassembly of 358 explicit generated user PE blocks, 10,721 instructions, found no CLI/STI/HLT. This covers guards and explicit R2/R3 fallback bytes. Empty v2 fallback-copy fields refer to older runtime helpers and are not counted as fully audited helper bodies; NE/LE are outside this specific manifest check.

## Artifacts, reproduction and limits

All three R3 ISO hashes remain exactly unchanged. No cabinet or media rebuild is needed because no additional instruction change was justified. These reports, the R3 README files and source/documentation archive are updated. ISO-unchanged.json and summary.json identify the media. No personal identity or product key is added to the media.

Sources are in source/: run win9x-user-cas-audit.py, win9x-user-boundaries.py, win9x-user-cpl3-tests.py, win9x-user-bit-results.py, win9x-user-counterexamples.py, win9x-user-privilege-audit.py and the finalizer. Auxiliary scripts preserve reproducible partial corrections. Existing lab originals, manifests and Python dependencies are required.

There were no new 86Box boots or full installations in this review. Unicorn does not model the full Windows scheduler, exception dispatcher or devices here. Indirect imports/callbacks, generated code, nested optional containers and unresolved boundaries prevent claiming every path in every component has been proven. Existing conditional algorithms and runtime handling are retained instead of blind rewrites.

API semantic references: {common_refs} Specific sites and outcomes come from hash-identified local files; current API documentation is not used to infer historical API availability.
'''
(O/'README-ES.md').write_text(es,encoding='utf-8');(O/'README-EN.md').write_text(en,encoding='utf-8');(O/'ISO-unchanged.json').write_text(json.dumps(iso,indent=2))
iteration={'scope':'This focused user-mode review only; historical installation attempts are not reconstructed','new_86Box_boots':0,'new_Windows_binary_modifications':0,
 'core_CPL3_harness_executions':2,'initial_harness_error':'Scratch page mapping ended before the IRETD trampoline; failed before comparisons. Corrected mapping passed all comparisons.',
 'core_passed_actual_binary_comparisons':20480,'core_passed_synthetic_comparisons':3456,'bit_return_harness_executions':1,'bit_return_synthetic_comparisons':864,
 'counterexample_executions':[{'families':3,'passed':True},{'families':4,'passed':True},{'families':5,'passed':True}],
 'analysis_corrections':['Exclude MPD miniports from user classification','Stop backward-loop candidates crossing RET boundaries','Record actual cdecl/stdcall cleanup','Include import thunks and the EBP-frame SHLWAPI CAS helper','Prove ODBC slot field can exceed 1 from its InterlockedIncrement slow path']}
(O/'iteration-log.json').write_text(json.dumps(iteration,indent=2))
source=O/'source';source.mkdir(exist_ok=True)
for f in TMP.glob('win9x-user-*.py'):shutil.copyfile(f,source/f.name)
for lang,appendix in [('ES','\n## Revisión adicional de modo usuario\n\nSe amplió la búsqueda de CMPXCHG, auxiliares y llamadas en FE/SE/Me. No se justificaron nuevos cambios binarios: las ISO R3 conservan sus hashes. La clasificación de MTXDM.DLL como usuario corrige la inferencia basada en Subsystem=NATIVE; no se añadió CLI a esa DLL. Pasaron 20.480 comparaciones de binarios en CPL 3/IOPL 0, 4.320 comparaciones sintéticas y cinco grupos de contraejemplos que descartan cambios incorrectos. Véase [el informe completo en español](../user-cas-review/README-ES.md), o user-cas-review/README-ES.md dentro del ZIP actualizado. Los límites de instrucciones y caminos indirectos no resueltos siguen documentados; no hubo nuevos arranques en 86Box.\n'),('EN','\n## Additional user-mode review\n\nThe CMPXCHG/helper/caller search was expanded for FE/SE/Me. No further binary change was justified: R3 ISO hashes remain unchanged. MTXDM.DLL is correctly treated as user code rather than inferred kernel code from Subsystem=NATIVE; no CLI was added to that DLL. There were 20,480 actual-binary comparisons in CPL 3/IOPL 0, 4,320 synthetic comparisons and five counterexample families rejecting invalid changes. See [the complete English report](../user-cas-review/README-EN.md), or user-cas-review/README-EN.md inside the updated ZIP. Unresolved instruction boundaries and indirect paths remain documented; no new 86Box boot occurred.\n')]:
 path=P/'r3'/('README-'+lang+'.md');old=path.read_text(encoding='utf-8');marker='\n## Revisión adicional de modo usuario'if lang=='ES'else'\n## Additional user-mode review';path.write_text(old.split(marker)[0].rstrip()+'\n'+appendix,encoding='utf-8')
sp=P/'r3/summary.json';rs=json.loads(sp.read_text());rs['additional_user_mode_review']={'report':'user-cas-review/summary.json','new_instruction_changes':0,'actual_CPL3_comparisons':20480,'synthetic_CPL3_comparisons':4320,'counterexample_families':5,'ISO_hashes_unchanged':True};sp.write_text(json.dumps(rs,indent=2))
manifest={str(f.relative_to(O)).replace('\\','/'):sha(f.read_bytes())for f in sorted(O.rglob('*'))if f.is_file()and f.name!='SHA256SUMS.json'};(O/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
# Rebuild the existing source/docs archive in Temp, preserve every payload,
# and replace only after verifying both old entries and new review contents.
archive=R/'Windows-9x-386-ISA-R3-source-and-docs.zip';temp=TMP/'win9x-user-review-updated-R3.zip';replaced={'README-ES.md':P/'r3/README-ES.md','README-EN.md':P/'r3/README-EN.md','summary.json':sp};before={}
with zipfile.ZipFile(archive)as old,zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as new:
 for info in old.infolist():
  if info.filename.startswith('user-cas-review/'):continue
  data=old.read(info.filename);before[info.filename]=sha(data)
  if info.filename in replaced:data=replaced[info.filename].read_bytes()
  new.writestr(info.filename,data)
 for f in sorted(O.rglob('*')):
  if f.is_file():new.write(f,'user-cas-review/'+str(f.relative_to(O)).replace('\\','/'))
with zipfile.ZipFile(temp)as z:
 assert z.testzip()is None
 for name,digest in before.items():
  if name not in replaced:assert sha(z.read(name))==digest,name
 for name,path in replaced.items():assert z.read(name)==path.read_bytes(),name
 for name,digest in manifest.items():assert sha(z.read('user-cas-review/'+name))==digest,name
shutil.copyfile(temp,archive);assert sha(archive.read_bytes())==sha(temp.read_bytes())
checksum=archive.with_name(archive.name+'.sha256.txt');checksum.write_text(sha(archive.read_bytes())+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','additional_instruction_changes':0,'actual_CPL3':20480,'synthetic_CPL3':4320,'counterexample_families':5,'ISO_hashes_unchanged':True,'archive':str(archive),'archive_sha256':sha(archive.read_bytes()),'archive_bytes':archive.stat().st_size,'review_report':str(O/'README-ES.md')},indent=2),flush=True)
