from pathlib import Path
import collections,csv,hashlib,json,shutil,zipfile
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';F=P/'fixed-cas-review';Z=P/'zero-cas-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp');sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
pe=read(O/'PE-indirect.json');ne=read(O/'NE-indirect.json');le=read(O/'LE-indirect.json');lit=read(O/'PE-literal-pointers.json');audio=read(O/'audio-data-tests.json');firm=read(O/'firmware-data-tests.json');targets=read(O/'indirect-target-tests.json');conditional=read(O/'conditional-CAS-tests.json');fixed=read(F/'inline-fixed-CAS.json');fixedcalls=read(F/'fixed-CAS-calls.json');fixedseg=read(F/'kernel-segmented-fixed-CAS.json');fixedtests=read(F/'fixed-exchange-tests.json');kcalls=read(Z/'kernel-CompareExchange-calls.json')
assert all('error'not in r for r in le);assert not any(r['budget_exhausted']for r in pe+ne+le)
supp={(r['system'],r['file']):r for r in read(O/'NE-table-pass.json')}
ne=[supp.get((r['system'],r['file']),r)for r in ne]
# Keep the separate passes intact; this is the consolidated interpretation.
old=read(P/'user-cas-review/PE-boundary-review.json');pe_map={(r['system'],r['file'],s['rva']):s for r in pe for s in r['sites']};lit_map={(r['system'],r['file'],s['rva']):s for r in lit for s in r['sites']}
data_pe={(r['system'],r['file'].lower(),s['raw_opcode_rva']):r['classification']for r in audio for s in r['cases']}
data_le={(r['system'],r['file'],s['object'],s['offset']):'firmware input consumed by original reader/checksum'for r in firm for s in r['candidate_sites']}
inventory=[]
for r in old:
 for s in r['sites']:
  key=(r['system'],r['file'],s['rva']);latest=lit_map.get(key,pe_map.get(key));status=latest['status']if latest else s['boundary'];tier=latest.get('tier','')if latest else'earlier entry/export pass';evidence='PE-indirect.json / PE-literal-pointers.json'
  if key in data_pe:status='data: '+data_pe[key];tier='typed data / numeric and consumer evidence';evidence='audio-data-tests.json'
  if r['file']=='kernel32.dll'and s['rva']in ['0x43af','0x43ab','0x4383']:status='conditional CAS helper reached through verified export pointer';tier='actual indirect-transfer fixture in CPL3';evidence='indirect-target-tests.json'
  inventory.append({'system':r['system'],'file':r['file'],'format':'PE','location':s['rva'],'sha256':r['sha256'],'instruction_candidate':s['instruction'],'status':status,'evidence_tier':tier,'report':evidence})
for r in ne:
 for s in r['sites']:inventory.append({'system':r['system'],'file':r['file'],'format':'NE','location':str(s['segment'])+':'+s['offset'],'sha256':r['sha256'],'instruction_candidate':s['instruction'],'status':s['status'],'evidence_tier':s.get('tier','loader-field / unresolved'),'report':'NE-indirect.json / NE-table-pass.json'})
for r in le:
 for s in r['sites']:
  key=(r['system'],r['file'],s['object'],s['offset']);status=s['status'];evidence='LE-indirect.json';tier=s.get('tier','')
  if key in data_le:status='data: '+data_le[key];tier='actual reader/checksum fixture';evidence='firmware-data-tests.json'
  if(r['system'],r['file'],s['offset'])==('me','scsiport.pdr','0x11e6'):status='data: six-byte command table followed by padding';tier='256 original reader inputs';evidence='indirect-target-tests.json'
  inventory.append({'system':r['system'],'file':r['file'],'format':'LE','location':str(s['object'])+':'+s['offset'],'sha256':r['sha256'],'instruction_candidate':s['instruction'],'status':status,'evidence_tier':tier,'report':evidence})
assert len(inventory)==811,len(inventory)
with(O/'site-status.csv').open('w',newline='',encoding='utf-8-sig')as f:
 w=csv.DictWriter(f,fieldnames=list(inventory[0]));w.writeheader();w.writerows(inventory)
(O/'site-status.json').write_text(json.dumps(inventory,indent=2))
unresolved=[x for x in inventory if x['status'].startswith('unresolved')]
weak=[x for x in inventory if 'unproved'in x['evidence_tier']or 'not proven'in x['evidence_tier']]
(O/'remaining.json').write_text(json.dumps({'unresolved_boundaries_or_paths':unresolved,'additional_tentative_pointer_flow_contexts':weak,'note':'Unresolved is not the same as a demonstrated unsupported instruction. Address-taken/data pointer decoding is deliberately kept tentative; decoded byte sequences are not all real execution paths.'},indent=2))
iso=[]
for row in read(P/'r3/ISO-build.json'):
 f=Path(row['output'])
 with f.open('rb')as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
 assert digest==row['sha256'];iso.append({'system':row['system'],'path':str(f),'sha256':digest,'unchanged':True})
summary={'date':'2026-12-02','status':'Further indirect-flow and fixed-constant review recorded; no new Windows binary change justified','PE_modules_with_pending_sites_reviewed':len(pe),'NE_candidate_modules_reviewed':len(ne),'LE_modules_reviewed':len(le),'consolidated_sites':len(inventory),
 'new_data_role_evidence':{'firmware_matches':41,'audio_table_matches':50,'command_table_matches':1,'total':92},'unresolved_counts_by_format':dict(collections.Counter(x['format']for x in unresolved)),
 'tentative_pointer_flow_contexts_kept_separate':len(weak),'NE_selector_only_offset_tests':9,'NE_bounded_dispatch_tests':42,'KERNEL32_CPL3_indirect_landings':6,'SCSIPORT_reader_input_cases':256,'conditional_ADO_JRO_CPL3_cases':10,'audio_typed_data_cases':50,'audio_cosine_values_verified':642,'original_firmware_reader_fixtures':len(firm),
 'fixed_constant_inline_candidates_before_data_exclusion':len(fixed),'fixed_constant_inline_candidates_excluded_as_audio_data':2,'fixed_constant_helper_call_candidates':len(fixedcalls),'kernel_CompareExchange_import_calls_reviewed':len(kcalls),'fixed_constant_pure_retry_template_comparisons':fixedtests['CPL3_synthetic_pure_retry_comparisons'],
 'RT_SYS_status':'Promising zero-drain candidate, not adopted: experimental whole-loop XCHG changes selected list under an intervening clear; caller serialization invariant not established.',
 'new_Windows_instruction_sites_changed':0,'new_ISO_changes':0,'new_full_86Box_boots_or_installations':0,'ISO':iso,
 'limitations':['A pointer to executable-section bytes is not proof that those bytes execute; data exports and coefficient tables exist inside .text.','Direct/initial-pointer, address-taken and literal-pointer evidence are separate tiers; self-modifying code, callbacks and unproved paths remain.','Instruction fixtures and stubbed hardware outputs do not replace complete Windows/device runs.','The zero/fixed-value constant scan is candidate generation over bounded paths and local spills; values must dominate the actual loop on all relevant paths before rewriting.']}
(O/'summary.json').write_text(json.dumps(summary,indent=2));(O/'ISO-unchanged.json').write_text(json.dumps(iso,indent=2))
decisions=[]
for x in fixed:
 key=(x['system'],x['file'],x['rva']);value=x['constant_value']
 if key in data_pe:decision='Exclude: cosine data, not a CAS instruction.'
 else:decision='Retain conditional state/count algorithm; backward edge is not a pure fixed exchange. Checks/waits inside the retry remain relevant.'
 decisions.append({'system':x['system'],'file':x['file'],'site':x['rva'],'constant':hex(value),'loop':x['loop']['kind']if x['loop']else None,'decision':decision})
for x in fixedcalls:
 desired=x['arguments'][1]['value'];expected=x['arguments'][2]['value']
 if x['file']=='odbc32.dll':decision='Reject XCHG: slow path increments same field; 2 is a reachable state, already demonstrated with original caller/helper.'
 else:decision='One-shot conditional call, not a proven unconditional retry; a closed state domain has not been established.'
 decisions.append({'system':x['system'],'file':x['file'],'site':x['call_rva'],'constant':hex(desired),'comparand':hex(expected)if expected is not None else'unknown','loop':x['loop']['kind']if x['loop']else None,'decision':decision})
for x in fixedseg:
 if 'constant_value'not in x:continue
 decisions.append({'system':x['system'],'file':x['file'],'site':x['site'],'constant':hex(x['constant_value']),'decision':summary['RT_SYS_status']if x['file']=='rt.sys'else'Fixed marker in a conditional operation without a retry loop; preserve comparison.'})
(F/'site-decisions.json').write_text(json.dumps(decisions,indent=2));shutil.copyfile(Z/'kernel-CompareExchange-calls.json',F/'kernel-CompareExchange-calls.json')
fixed_summary={'date':'2026-12-02','systems':['98fe','98se','me'],'user_PE_candidate_sites_examined':426,'inline_constant_candidates':17,'inline_candidates_excluded_as_cosine_data':2,'fixed_value_helper_calls':7,'kernel_import_call_sites':105,'kernel_import_backedge_candidates':sum(bool(x['loop'])for x in kcalls),'kernel_segmented_constant_candidates':2,'unproved_NE_raw_candidates_retained':18,'synthetic_pure_retry_comparisons':6912,'tested_constants':['0x0','0x1','0xffffffff','0x400','0x80000000','0xabac929c'],'new_Windows_sites_patched':0,'new_ISO_changes':0,'RT_SYS_status':summary['RT_SYS_status']}
(F/'summary.json').write_text(json.dumps(fixed_summary,indent=2))
refs='[Open Watcom NE structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h), [Wine NE loader](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/ne_segment.c), [InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange).'
pe_unresolved=summary['unresolved_counts_by_format'].get('PE',0);ne_unresolved=summary['unresolved_counts_by_format'].get('NE',0);le_unresolved=summary['unresolved_counts_by_format'].get('LE',0)
es=f'''# Seguimiento de caminos indirectos y CAS a constantes: FE, SE y Me

Fecha: 2 de diciembre de 2026. Se amplió la revisión de los tres sistemas. **No se aplicaron cambios nuevos a binarios de Windows ni a las ISO R3.** Los hallazgos descartan datos que parecían instrucciones y distinguen candidatos de sustituciones demostradas.

## Caminos indirectos y coincidencias pendientes

Se revisaron 126 módulos PE que todavía tenían coincidencias sin seguir, 105 módulos NE con candidatos y 44 controladores LE. El inventario consolidado contiene 811 posiciones: 426 PE, 246 NE y 139 LE. Los archivos, offsets/segmentos/objetos y hashes están en site-status.csv y site-status.json.

PE-indirect.json conserva entradas/exportaciones, punteros iniciales, propagación local conservadora de registros y tablas de direcciones reubicadas. Los destinos tomados de campos HIGHLOW se mantienen en un nivel separado de evidencia: un puntero a .text puede apuntar a datos. PE-literal-pointers.json incorpora direcciones de callbacks construidas con constantes, útiles también en EXE sin reubicaciones. Llegar por una hipótesis de puntero no autoriza por sí solo a parchear.

En NE se corrigió una omisión del rastreo: un fixup **solo de selector** conserva el offset contiguo, en lugar de dirigir toda llamada al offset cero. Nueve instrucciones lejanas reales, tres por sistema, validaron esa conservación en fixtures de segmentación. Se distinguieron 119 coincidencias dentro de otras instrucciones y 22 sobre campos de fixup; 93 de las primeras tienen contexto desde entradas/transferencias internas y 26 solo desde destinos de puntero. Las tablas CS acotadas se reconocen cuando hay prueba del índice. La tabla de WIN87EM con índices 0..12 se verificó con 42 casos entre los tres sistemas, incluida una salida por índice 13. Esto no resuelve todos los caminos internos del emulador de coma flotante.

En LE se siguieron entradas DDB, tablas de servicios, fixups internos y celdas de puntero indirecto. Los cuatro bytes tras INT 20h se tratan como datos de servicio. Las referencias indexadas sin límite demostrado quedan como candidatas, no como listas completas de destinos.

### 92 coincidencias con función de datos comprobada

| Grupo | Coincidencias | Evidencia |
| --- | ---: | --- |
| SMC8100, T20N3, T30N3 y CTNDW | 41 | Lectores/decodificadores/checksum originales sobre firmware, con ayudantes de hardware simulados. |
| DSOUND3D de SE y Me | 40 | Exportación CafBiquadCoeffs, resolución del símbolo por DSOUND y lectura como coeficientes de cuatro bytes. |
| DPVVOX de Me | 10 | Dos tablas de 321 cosenos; se comprobaron los 642 valores y se cargaron las diez posiciones como floats con instrucciones del codec. |
| SCSIPORT de Me | 1 | El supuesto BSWAP ESP cruza el último byte de una tabla de seis comandos y el relleno CC siguiente. El lector pasó los 256 valores de entrada. |

Los nueve lectores de T20N3/T30N3/CTNDW produjeron exactamente los 24.576 bytes de carga útil esperados por fixture; dos fixtures SMC leyeron su bloque de checksum de 8 KiB. No se realizó E/S real. En DSOUND3D, las 40 lecturas usan un fragmento original del lector de Me: 28 con su propia tabla y 12 como fixture del formato de SE. El consumidor nativo de SE también resuelve el mismo símbolo; no se presenta ese fixture cruzado como una ejecución completa del motor SE.

KERNEL32!InterlockedCompareExchange se comprobó mediante sus ranuras de puntero reales en CPL 3/IOPL 0: seis aterrizajes entre FE, SE y Me, tanto al destino inicial como al auxiliar CAS seleccionado. Solo se verificó el salto; no se ejecutó todo el despachador de servicios de Windows. Cinco operaciones condicionales adicionales de ADO/JRO se contrastaron con un candidato MOV/XCHG del mismo tamaño en diez casos: el valor devuelto puede coincidir mientras la escritura en memoria es incorrecta.

## CAS que escriben cero u otra constante fija

Esta comprobación es independiente de la anterior. Se analizaron constantes en registros y variables locales, argumentos de 50 llamadas de usuario a auxiliares/imports, y 105 llamadas CompareExchange de controladores, incluidas variantes de 64 bits que no pueden reducirse a un XCHG de 32 bits. El análisis de constantes sobre caminos acotados genera candidatos; una asignación en un camino no demuestra que domine todas las vueltas del bucle.

La búsqueda produjo 17 candidatos inline de usuario; dos eran datos de coseno de DPVVOX, quedando 15 operaciones condicionadas de ESSHARED, ODBC y MTXDM, con 0 o 0x400. Hay siete llamadas con argumento de intercambio constante, con 0 o 1; algunas no son bucles. Se distinguió el valor escrito del comparando: PUSH 0 seguido de PUSH 1 puede representar comparar con cero y escribir uno, no escribir cero.

| Caso | Resultado de la revisión |
| --- | --- |
| ESSHARED/ODBC/MTXDM, 0 y 0x400 | Conservan comprobaciones de contadores, estados, esperas o condiciones dentro de la vuelta. No se convierten en intercambio incondicional. |
| ODBC, constante 1 en slots | La ruta lenta incrementa el mismo campo; el valor 2 es posible. XCHG por 1 lo destruiría. |
| KSCLOCKF/KSPROXY/KSTVTUNE | Se encontraron llamadas condicionales con 0/1; no se demostró un dominio cerrado de estados que permita cambiarlas. |
| HIDCLASS, constante 1 | El propio código distingue 0, 1 y 2. No es válido asumir que el estado solo es booleano. |
| ACPI/KS | Los bucles tienen estados, efectos adicionales o valores dependientes del camino. La presencia de una constante en un camino no basta. |
| NTKERN Me, 0xabac929c | Marcador fijo en una operación condicional sin bucle de reintento puro. |
| RT.SYS Me, cero, RVA 0x1e96 | Candidato interesante para vaciar una lista, pendiente del contrato de sus llamadores; no adoptado. |

En RT.SYS se siguieron las seis referencias directas al campo global de cabecera y los dos llamadores directos de la rutina de vaciado. El productor publica nodos con CAS. El experimento XCHG coincide sin interferencia y con una inserción antes del primer intento. Sin embargo, si la cabecera pasa a cero en ese punto, el original conserva en ESI la lista previamente observada y el candidato selecciona cero. No se ha demostrado que un contrato de consumidor único/serialización excluya ese caso. Se conserva el algoritmo original; no se aplica una optimización basada en una suposición sin comprobar.

También se probó expresamente CompareExchange(ptr,0,0): conserva una memoria inicialmente distinta de cero, mientras XCHG por cero la borra. Es un contraejemplo a convertir cualquier escritura constante sin analizar la comparación.

### Cuándo sí funciona XCHG

Un bucle de reintento puro con dirección estable, constante estable y comparación usada solo para reintentar puede usar XCHG y devolver el valor anterior. Se ejecutaron **6.912 comparaciones sintéticas en CPL 3/IOPL 0** para 0, 1, -1, 0x400, 0x80000000 y 0xabac929c, con registros/banderas/pila/memoria, alineaciones e interferencia antes de la operación. La prueba reproduce las banderas del CAS exitoso cuando son observables. Son plantillas, no sitios nuevos de Windows.

Los intercambios fijos ya convertidos de MSJAVA y NTKERN siguen admitiendo que el llamador pase una constante. Se conservan los selectores 386/486+, el tratamiento de usuario y la restauración del IF de entrada en los auxiliares protegidos de kernel. Ninguna de las plantillas o variantes experimentales de este seguimiento se escribió a Windows.

## Pendientes y medios

El inventario consolidado conserva {pe_unresolved} posiciones PE, {ne_unresolved} NE y {le_unresolved} LE con límite o camino todavía sin resolver, además de {len(weak)} contextos tentativos de flujo por punteros registrados por separado. Son coincidencias o hipótesis, no ese número de instrucciones incompatibles demostradas. Entre los casos pendientes hay tablas/plantillas gráficas ATI, caminos de callbacks y coincidencias de audio/otros programas sin un lector o entrada suficiente. No se afirma una conversión exhaustiva de todos los controladores ni de todos los contenedores opcionales anidados.

Las tres ISO R3 conservan exactamente sus hashes (ISO-unchanged.json). Se actualizan los informes, fuentes, documentación en ambos idiomas y el ZIP existente. Hubo **cero arranques o instalaciones nuevos de 86Box** en esta revisión. Las pruebas son de instrucciones y datos aislados, con ayudantes simulados; no sustituyen pruebas del dispositivo ni del planificador completo de Windows.

Para reproducir hacen falta los originales y dependencias del laboratorio existente. Fuentes en source/: rastreadores PE/NE/LE y literales, fixtures de firmware/audio/selector/despacho, comprobaciones de constantes y finalizador. El wrapper win9x-fixed-cas-audit.py deriva el escáner general del escáner base de cero, ambos incluidos en fixed-cas-review/source. Las cachés temporales de instrucciones no forman parte del paquete: el rastreador PE las regenera.

Referencias primarias de formato/semántica: {refs} Los archivos y resultados específicos se apoyan en los hashes y evidencias locales, sin inferir la disponibilidad histórica de una API a partir de su documentación actual.
'''
en=f'''# Further indirect-flow and fixed-constant CAS review: FE, SE and Me

Date: December 2, 2026. All three systems received further analysis. **No additional Windows binary or R3 ISO instruction change was applied.** This pass identifies data misread as instructions and separates candidates from proven replacements.

## Indirect paths and pending byte matches

The pass covers 126 PE modules with previously unresolved sites, 105 candidate NE modules and 44 LE drivers. The consolidated inventory contains 811 positions: 426 PE, 246 NE and 139 LE. site-status.csv/json records files, RVAs/segments/objects and source SHA-256 hashes.

PE-indirect.json records entry/export, initial-pointer, conservative local register and relocated-table flows. HIGHLOW address-taken targets have a separate evidence tier: pointers into .text can point to data. PE-literal-pointers.json adds callback addresses constructed as literals, including EXEs without relocations. Reaching bytes under a pointer hypothesis alone does not authorize rewriting them.

The NE tracer now preserves the adjacent offset when applying a **selector-only** fixup rather than sending every far call to segment offset zero. Nine actual far instructions, three per system, validated offset preservation in segmentation fixtures. It identified 119 matches inside other decoded instructions and 22 overlapping loader fixup fields; 93 of the former have entry/internal-transfer context and 26 only address-taken context. Bounded CS word tables require an index proof. WIN87EM's 0..12 dispatch was checked with 42 cases across the systems, including the index-13 rejection. This does not resolve every internal floating-point-emulator path.

The LE pass follows DDB entries, service tables, internal fixups and indirect pointer cells, treating four bytes after INT 20h as inline service data. Indexed references with unproved bounds remain candidate target sets.

### 92 matches with demonstrated data roles

| Group | Matches | Evidence |
| --- | ---: | --- |
| SMC8100, T20N3, T30N3, CTNDW | 41 | Original firmware readers/decoders/checksum slices with stubbed hardware helpers. |
| SE/Me DSOUND3D | 40 | CafBiquadCoeffs data export, DSOUND symbol resolution and four-byte coefficient reads. |
| Me DPVVOX | 10 | Two 321-entry cosine tables; all 642 values checked and ten opcode matches loaded as floats with codec instructions. |
| Me SCSIPORT | 1 | The apparent BSWAP ESP spans the last byte of a six-command table and the following CC padding; all 256 reader inputs passed. |

The nine T20N3/T30N3/CTNDW fixtures produced exactly their expected 24,576 payload bytes per fixture; two SMC fixtures read their 8 KiB checksum block. No actual I/O occurred. DSOUND3D's forty reads use an original Me consumer slice: 28 with its own table and 12 as a cross-version SE-format fixture. Native SE DSOUND also resolves the same symbol; the cross-version fixture is not presented as a complete SE audio-engine run.

KERNEL32!InterlockedCompareExchange was tested through actual export pointer slots in CPL 3/IOPL 0: six landings across FE/SE/Me, covering initial and selected CAS-helper targets. Only export-to-helper transfer was tested, not the full Windows kernel-service dispatcher. Five additional ADO/JRO conditional operations were compared against a same-size MOV/XCHG candidate in ten cases: returned values can agree while the memory update is wrong.

## CAS writing zero or another fixed constant

This is a separately requested check. It covers register/local-spill constants, arguments at fifty user helper/import calls and 105 driver CompareExchange calls, including 64-bit variants that cannot become 32-bit XCHG. Bounded constant propagation generates candidates; an assignment on one path does not prove dominance on every loop iteration.

There were seventeen inline user candidates; two were DPVVOX cosine data, leaving fifteen conditional ESSHARED/ODBC/MTXDM operations with zero or 0x400. Seven helper calls have a constant exchange argument, zero or one; some are not loops. The exchanged value is distinguished from the comparand: PUSH 0 followed by PUSH 1 can mean compare with zero and write one.

| Case | Review decision |
| --- | --- |
| ESSHARED/ODBC/MTXDM, 0 and 0x400 | Retry regions retain count/state checks, waits or algorithm conditions; no unconditional exchange rewrite. |
| ODBC slots, constant 1 | Slow path increments the same field, so 2 is reachable; XCHG 1 would destroy it. |
| KSCLOCKF/KSPROXY/KSTVTUNE | Conditional 0/1 calls were found, but a closed state domain permitting replacement was not established. |
| HIDCLASS, constant 1 | Code explicitly distinguishes states 0, 1 and 2; it is not a proven Boolean state. |
| ACPI/KS | Loops have state, additional effects or path-dependent desired values. A constant on one path is insufficient. |
| Me NTKERN, 0xabac929c | Fixed marker in a conditional operation without a pure retry loop. |
| Me RT.SYS zero, RVA 0x1e96 | Interesting list-drain candidate, not adopted pending its callers' concurrency contract. |

RT.SYS's six direct head-field references and two direct drain callers were followed; the producer publishes nodes with CAS. The experimental XCHG variant agrees without interference and when a producer inserts before the first atomic attempt. If the head instead becomes zero there, the original retains the previously observed list in ESI while the candidate selects zero. A single-consumer/serialization contract excluding that case was not established. The original algorithm is retained rather than optimized under an unverified assumption.

CompareExchange(ptr,0,0) was also tested explicitly: it preserves nonzero memory while XCHG zero clears it. This is a counterexample to converting every constant write without examining the comparison.

### When XCHG does work

A pure retry with stable address, stable constant and comparison used only for retry can use XCHG and return the old value. There were **6,912 synthetic comparisons in CPL 3/IOPL 0** for 0, 1, -1, 0x400, 0x80000000 and 0xabac929c, comparing registers/flags/live stack/memory, alignments and pre-atomic interference. Observable successful-CAS flags are reproduced. These are templates, not additional Windows patch sites.

Existing fixed-exchange conversions in MSJAVA and NTKERN also support callers passing constants. The 386/486+ selectors, user-mode handling and incoming IF restoration in protected kernel helpers remain intact. No experimental instruction variant from this follow-up was written into Windows.

## Remaining work and media

The consolidated inventory retains {pe_unresolved} unresolved PE, {ne_unresolved} NE and {le_unresolved} LE positions, with another {len(weak)} tentative pointer-flow contexts recorded separately. These are byte matches or hypotheses, not that many demonstrated incompatible instructions. Remaining cases include ATI graphics templates/tables, callbacks and audio/other program matches without sufficient reader or entry evidence. There is no claim of exhaustive conversion of every driver or nested optional container.

All three R3 ISO hashes remain unchanged (ISO-unchanged.json). Reports, sources, bilingual documentation and the existing ZIP are updated. There were **zero new 86Box boots or installations** in this review. Isolated instruction/data fixtures and stubbed hardware helpers do not replace complete device or Windows scheduler tests.

Reproduction requires the existing lab's originals and Python dependencies. source/ contains PE/NE/LE/literal tracers, firmware/audio/selector/dispatch fixtures, constant checks and the finalizer. win9x-fixed-cas-audit.py derives the general scanner from the zero scanner; both are included under fixed-cas-review/source. Temporary decoded-instruction caches are not packaged; the PE tracer regenerates them.

Primary format/API references: {refs} Specific files and findings come from hash-identified local evidence; current API documentation is not used to infer historical API availability.
'''
(O/'README-ES.md').write_text(es,encoding='utf-8');(O/'README-EN.md').write_text(en,encoding='utf-8')
for lang,title,text in [('ES','CAS con constantes: cero y otros valores','La búsqueda general incluye cero, uno, 0x400 y el marcador de NTKERN. Se conservaron las condiciones del algoritmo y no se aplicó ninguna variante experimental. Véase [el seguimiento completo](../indirect-review/README-ES.md), especialmente la sección de CAS a constantes. site-decisions.json distingue candidatos, datos y casos rechazados; fixed-exchange-tests.json contiene las 6.912 comparaciones de reintento puro y los contraejemplos.'),('EN','Fixed-constant CAS: zero and other values','The general search includes zero, one, 0x400 and the NTKERN marker. Algorithm conditions were preserved and no experimental variant was applied. See [the full follow-up](../indirect-review/README-EN.md), especially its fixed-constant CAS section. site-decisions.json separates candidates, data and rejected rewrites; fixed-exchange-tests.json records 6,912 pure-retry comparisons and counterexamples.')]:
 (F/('README-'+lang+'.md')).write_text('# '+title+'\n\n'+text+'\n',encoding='utf-8')
for folder,patterns in [(O,['win9x-indirect-*.py','win9x-review-finalize.py']),(F,['win9x-fixed-*.py','win9x-zero-*.py'])]:
 d=folder/'source';d.mkdir(exist_ok=True)
 for pattern in patterns:
  for f in TMP.glob(pattern):shutil.copyfile(f,d/f.name)
 # Shared definitions required by the saved fixtures.
 for name in ['win9x-user-cpl3-tests.py','win9x-user-cas-audit.py','win9x-full-instruction-audit.py']:shutil.copyfile(TMP/name,d/name)
for folder in [O,F]:
 manifest={str(f.relative_to(folder)).replace('\\','/'):sha(f.read_bytes())for f in sorted(folder.rglob('*'))if f.is_file()and f.name!='SHA256SUMS.json'};(folder/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
for lang in ['ES','EN']:
 path=P/'r3'/('README-'+lang+'.md');marker='\n## Seguimiento de caminos indirectos y constantes'if lang=='ES'else'\n## Indirect-flow and fixed-constant follow-up';text=path.read_text(encoding='utf-8').split(marker)[0].rstrip()
 extra=('\n\n## Seguimiento de caminos indirectos y constantes\n\nSe documentaron 92 coincidencias como datos y se amplió el rastreo PE/NE/LE, incluidos fixups solo de selector, punteros de KERNEL32 y tablas acotadas. Se buscaron CAS con cero y otras constantes: no se justificaron cambios nuevos a las ISO. Las 6.912 comparaciones de plantillas no se cuentan como sitios parcheados. Véase [el informe en español](../indirect-review/README-ES.md) y la carpeta indirect-review dentro del ZIP. Los casos pendientes y sus niveles de evidencia están en remaining.json.\n'if lang=='ES'else'\n\n## Indirect-flow and fixed-constant follow-up\n\nNinety-two byte matches were documented as data and PE/NE/LE tracing was extended, including selector-only fixups, KERNEL32 pointers and bounded tables. CAS with zero and other fixed values were investigated; no additional ISO change was justified. The 6,912 template comparisons are not new patched sites. See [the English report](../indirect-review/README-EN.md) and indirect-review inside the ZIP. Remaining cases and evidence tiers are in remaining.json.\n')
 path.write_text(text+extra,encoding='utf-8')
sp=P/'r3/summary.json';rs=read(sp);rs['indirect_and_fixed_constant_followup']={'report':'indirect-review/summary.json','new_data_role_matches':92,'new_instruction_changes':0,'fixed_constant_template_comparisons':6912,'ISO_hashes_unchanged':True};sp.write_text(json.dumps(rs,indent=2))
archive=R/'Windows-9x-386-ISA-R3-source-and-docs.zip';tmp=TMP/'win9x-indirect-fixed-docs-R3.zip';replace={'README-ES.md':P/'r3/README-ES.md','README-EN.md':P/'r3/README-EN.md','summary.json':sp};oldhash={}
with zipfile.ZipFile(archive)as old,zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as new:
 for info in old.infolist():
  if info.filename.startswith(('indirect-review/','fixed-cas-review/','zero-cas-review/')):continue
  data=old.read(info.filename);oldhash[info.filename]=sha(data)
  if info.filename in replace:data=replace[info.filename].read_bytes()
  new.writestr(info.filename,data)
 for folder in [O,F,Z]:
  for f in sorted(folder.rglob('*')):
   if f.is_file():new.write(f,folder.name+'/'+str(f.relative_to(folder)).replace('\\','/'))
with zipfile.ZipFile(tmp)as z:
 assert z.testzip()is None
 for name,digest in oldhash.items():
  if name not in replace:assert sha(z.read(name))==digest,name
 for folder in [O,F]:
  for name,digest in read(folder/'SHA256SUMS.json').items():assert sha(z.read(folder.name+'/'+name))==digest,name
 for name,path in replace.items():assert z.read(name)==path.read_bytes()
shutil.copyfile(tmp,archive);digest=sha(archive.read_bytes());assert digest==sha(tmp.read_bytes());archive.with_name(archive.name+'.sha256.txt').write_text(digest+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','data_matches':92,'unresolved_by_format':summary['unresolved_counts_by_format'],'tentative_contexts':len(weak),'fixed_templates':6912,'new_Windows_sites':0,'ISO_hashes_unchanged':True,'archive_sha256':digest,'archive_bytes':archive.stat().st_size,'report_ES':str(O/'README-ES.md'),'report_EN':str(O/'README-EN.md')},indent=2),flush=True)
