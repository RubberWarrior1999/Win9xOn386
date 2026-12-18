from pathlib import Path
import hashlib,json,shutil,zipfile
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'bit-cas-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp');read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
scan=read(O/'scan-summary.json');tests=read(O/'single-bit-tests.json');actual=read(O/'actual-case-tests.json');refs=read(O/'reference-pattern-tests.json');assert tests['synthetic_comparisons']==24576 and refs['reference_matches']==3
records=[]
for filename in ['user-inline.json','helper-calls.json','kernel-segmented.json']:
 for r in read(O/filename):
  rel=r['relation'];decision='No accepted single-bit update relation; guards, ownership or compound calculation remain. No rewrite.'
  if rel and rel['operation']=='multi-bit or compound mask':decision='Reject one BTS/BTR/BTC: update changes multiple bits. ACPI clears bits 0 and 1 while later observing old bit 0; existing LOCK AND fallback retained.'
  if rel and rel['operation'].startswith('LOCK '):decision='Reject BTR-only rewrite: NTKERN returns full-word CAS success, not the old bit, and has no pure retry loop. Actual-input counterexamples recorded.'
  records.append({'system':r['system'],'file':r['file'],'source_sha256':r['sha256'],'site':r['site'],'relation':rel,'loop':r['loop']['kind']if r['loop']else None,'decision':decision,'report':filename})
(O/'site-decisions.json').write_text(json.dumps(records,indent=2))
isos=[]
for r in read(P/'r3/ISO-build.json'):
 f=Path(r['output'])
 with f.open('rb')as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
 assert digest==r['sha256'];isos.append({'system':r['system'],'path':str(f),'sha256':digest,'unchanged':True})
summary={'date':'2026-12-02','request':'Search Windows 98 FE/SE/Me for CAS loops where only the previous bit is needed, using the supplied Server 2003 examples as positive references.',**scan,
 'Server_2003_reference_patterns_matched':3,'analyzer_mask_register_subregister_checks':5,'synthetic_CPL3_comparisons':24576,'Windows_9x_actual_test_inputs':19,'Windows_9x_actual_sites_tested':4,
 'Server_2003_FLTMGR_whole_function_comparisons':128,'Server_2003_kernel_continuation_comparisons':256,'accepted_new_Windows_9x_replacements':0,'new_Windows_or_Server_instruction_files_changed':0,'new_ISO_changes':0,'full_guest_boots':0,'ISO':isos,
 'scope':'Bounded symbolic bit-mask relation, register-held masks, partial-register transforms, retries and bit-result review. Context lists include rejected/ambiguous cases. No claim that all indirect/generated paths or every possible equivalent algorithm was proved.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));(O/'ISO-unchanged.json').write_text(json.dumps(isos,indent=2))
es='''# CAS cuyo único resultado necesario es el bit anterior

Revisión del 2 de diciembre de 2026 para Windows 98 FE, 98 SE y Me. **No se aceptaron sustituciones nuevas en Windows 9x y las ISO R3 conservan sus hashes.** Los tres ejemplos aportados de Server 2003 sí coinciden con el patrón en las copias locales identificadas por SHA-256.

## Referencias de Server 2003

| Binario | RVA de CMPXCHG | Transformación reconocida | Resultado observado |
| --- | --- | --- | --- |
| NTOSKRNL | 0x1177e3 | AND con máscara -9: borrar bit 3 | TEST AL,8 después del reintento |
| NTKRNLMP | 0x12636b | AND con máscara -9: borrar bit 3 | TEST AL,8 después del reintento |
| FLTMGR | 0x1a033 | OR con máscara 1: activar bit 0 | TEST DL,AL; se devuelve un estado según ese bit |

Las máscaras de los ejemplos están en registros, no necesariamente como inmediatos junto al AND/OR. Se incluyó PUSH -9/POP EDX, XOR/INC para construir 1 y operaciones sobre AL/AH/AX, conservando los bits superiores. reference-pattern-tests.json contiene las tres coincidencias y cinco controles de reconocimiento. Los RVA son específicos de esos archivos; no se trasladan a Windows 9x.

Se contrastó FLTMGR con LOCK BTS bit 0 y la materialización de CF para que el TEST original reciba el mismo bit. Pasaron 128 comparaciones de la función completa hasta su retorno, incluyendo registros generales, EFLAGS, memoria y pila viva. Para los dos kernels pasaron otras 256 comparaciones hasta la continuación común donde OR EAX,-1 sustituye por completo el valor anterior. En la ruta que usa el bit, EAX se carga antes con otro dato; en la otra ruta se sobrescribe en esa continuación. No se presenta esa comprobación de continuación como una ejecución completa de la función del kernel.

Estas variantes se escribieron únicamente en memoria del emulador de instrucciones. **No se modificó ningún archivo ni ISO de Server 2003.** Los fragmentos relativos de los kernels se cargaron en la base de fixture 0x01000000 para evitar el área de GDT; los datos del escenario se prepararon aparte. No es una prueba del planificador ni de dispositivos de Windows.

## Búsqueda en FE, SE y Me

Se partió de las 426 posiciones PE de usuario del inventario ampliado, excluyendo 302 coincidencias ya clasificadas como datos u operandos y manteniendo 124 para esta búsqueda. También se revisaron las 50 llamadas de usuario a auxiliares/imports, las 105 llamadas CompareExchange de controladores y los candidatos de kernel/segmentos de la auditoría existente. Las coincidencias NE de 16 bits sin límites de instrucción confirmados siguen pendientes; no se promovieron a código por suposición.

El analizador conserva la relación de máscaras entre valor esperado y valor deseado: AND, OR, XOR, BTS, BTR y BTC; admite máscaras inmediatas o preparadas en registros y proyecciones sobre subregistros. Una relación de bits no prueba por sí sola que la comparación pueda desaparecer. Hay que conservar la dirección, el bucle, las condiciones y todo resultado o bandera que siga vivo.

Quedaron 28 contextos inline de usuario, 22 contextos de llamadas y 12 de kernel/segmentos con operaciones de bits o reintentos que merecían revisión. Son contextos candidatos, no 62 oportunidades aceptadas. Solo apareció una relación de actualización de un bit en los archivos 9x analizados: NTKERN de Me, descrita a continuación.

## Casos reales descartados

| Sistema y archivo | RVA de CMPXCHG | Motivo |
| --- | --- | --- |
| 98 FE ACPI.SYS | 0x2477 | AND 0xfffffffc borra dos bits; después solo se consulta el bit anterior 0. |
| 98 SE ACPI.SYS | 0x25c5 | Misma operación de dos bits. |
| Me ACPI.SYS | 0x25b2 | Misma operación de dos bits. |
| Me NTKERN.VXD, objeto 1 | 0xbbb8 | Limpia el bit 0 del valor esperado, pero devuelve éxito de la comparación de palabra completa, no el bit anterior. No es un reintento puro. |

En ACPI, con memoria inicial 2, el original escribe 0; un único BTR del bit 0 dejaría 2. El bit devuelto puede coincidir mientras la actualización está mal. Se conservaron las alternativas LOCK AND protegidas ya presentes en R3.

En NTKERN, con esperado=1 y memoria=5, el CAS falla, conserva 5 y devuelve falso. Un BTR escribiría 4 y devolvería el bit anterior 1. Además, con esperado=4 y memoria=4, el CAS tiene éxito aunque el bit anterior sea 0: éxito de comparación y valor anterior del bit son resultados distintos. actual-case-tests.json registra 19 entradas entre los cuatro sitios reales; los candidatos rechazados nunca se aplicaron a Windows.

Los demás contextos conservan condiciones de estado/contadores, cálculos compuestos, efectos de publicación o evidencia insuficiente para convertirlos en una primitiva de un solo bit. No se cambiaron los selectores de CPU ni el manejo de usuario/kernel existente.

## Pruebas de la sustitución válida

Se ejecutaron **24.576 comparaciones sintéticas en CPL 3, IOPL 0**, para BTS/BTR/BTC en los bits 0..31. Incluyen valores límite y aleatorios, cuatro alineaciones, IF activado/desactivado y una actualización concurrente de RAM antes de la operación atómica. Se comparan registros, banderas finales, memoria y pila viva.

En esas plantillas, solo se devuelve el bit anterior mediante CF y se descartan los resultados completos. No se presupone que BTS/BTR/BTC reproduzcan todas las banderas de CMPXCHG: el consumidor debe materializar el bit y conservar o reconstruir las banderas que necesite. Cambiar dos bits mediante dos operaciones separadas tampoco conserva automáticamente la atomicidad de una única actualización.

Las pruebas de plantillas no se cuentan como nuevos sitios parcheados. Hubo cero arranques nuevos de 86Box. Las llamadas indirectas, código generado, alias y límites todavía sin demostrar siguen siendo límites de la revisión. El resultado es que estos patrones de Server 2003 son útiles para buscar, pero no se encontró una nueva sustitución equivalente demostrada en FE/SE/Me durante esta pasada.

Fuentes en source/. Para reproducir hacen falta los originales, inventarios, cachés o su regeneración y dependencias del laboratorio existente. El orden es: rastreo bit-cas-audit, controles reference-tests, plantillas bit-cas-tests, casos reales actual-tests y finalizador. summary.json y site-decisions.json separan evidencias y decisiones.

Referencias primarias: [manual Intel 80386](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [BTR](https://intel.github.io/SDM/instruction/BTR.html), [BTS](https://intel.github.io/SDM/instruction/BTS.html) y [BTC](https://intel.github.io/SDM/instruction/BTC.html). Los offsets y resultados específicos se apoyan en los binarios locales identificados por hash.
'''
en='''# CAS where only the previous bit is needed

December 2, 2026 review for Windows 98 FE, 98 SE and Me. **No additional Windows 9x replacement was accepted; R3 ISO hashes are unchanged.** The three supplied Server 2003 examples match the pattern in the local SHA-256-identified originals.

## Server 2003 positive references

| Binary | CMPXCHG RVA | Recognized transform | Observed result use |
| --- | --- | --- | --- |
| NTOSKRNL | 0x1177e3 | AND with -9: clear bit 3 | TEST AL,8 after retry |
| NTKRNLMP | 0x12636b | AND with -9: clear bit 3 | TEST AL,8 after retry |
| FLTMGR | 0x1a033 | OR with 1: set bit 0 | TEST DL,AL; returned status depends on that bit |

These masks are held in registers, not necessarily encoded as immediate AND/OR operands. Recognition includes PUSH -9/POP EDX, XOR/INC constructing 1, and AL/AH/AX transforms preserving upper bits. reference-pattern-tests.json records three matches and five analyzer controls. These RVAs belong to the identified binaries and cannot be transferred to Windows 9x.

FLTMGR was compared against LOCK BTS bit 0 with CF materialized for the original TEST. There were 128 whole-function comparisons through return, covering GPRs, EFLAGS, target memory and live stack. The two kernels passed another 256 comparisons through the common continuation where OR EAX,-1 fully overwrites the old value. The bit-taken path loads EAX from other data earlier; the other path overwrites it at that continuation. This continuation check is not presented as executing the entire kernel function.

All candidate edits existed only in instruction-emulator memory. **No Server 2003 binary or ISO was modified.** The kernels' relative fragments used fixture base 0x01000000 to avoid the GDT scratch region, with scenario data prepared separately. These are not Windows scheduler/device tests.

## Search in FE, SE and Me

The pass began with 426 user PE positions from the expanded inventory. It excluded 302 previously classified data/operand hits and retained 124 for this search. It also reviewed fifty user helper/import calls, 105 driver CompareExchange calls, and existing kernel/segmented instruction candidates. Unconfirmed USE16 NE byte matches were not upgraded to executable instructions by assumption.

The analyzer tracks expected-to-desired bit-mask relations for AND/OR/XOR/BTS/BTR/BTC, including register-held masks and subregister transforms. A bit relation alone does not prove that the comparison may disappear: target address, retry, algorithm conditions and all live values/flags still matter.

There were 28 user-inline, 22 helper-call and 12 kernel/segmented bit/retry contexts retained for review. These are candidate contexts, not 62 accepted opportunities. Only one single-bit update relation appeared in the analyzed 9x files: Me NTKERN, discussed below.

## Rejected actual cases

| System and file | CMPXCHG RVA | Reason |
| --- | --- | --- |
| 98 FE ACPI.SYS | 0x2477 | AND 0xfffffffc clears two bits; later code observes only old bit 0. |
| 98 SE ACPI.SYS | 0x25c5 | Same two-bit update. |
| Me ACPI.SYS | 0x25b2 | Same two-bit update. |
| Me NTKERN.VXD, object 1 | 0xbbb8 | Clears expected bit 0, but returns full-word comparison success, not the old bit. No pure retry loop. |

For ACPI, starting from memory value 2, the original writes 0 while a single BTR bit 0 leaves 2. The returned bit can agree while the update is wrong. Existing R3 protected LOCK AND fallbacks were retained.

For NTKERN, expected=1 and actual=5 makes CAS fail, leave 5 and return false. BTR would write 4 and return old bit 1. With expected=actual=4, CAS succeeds even though old bit 0 was clear: comparison success and previous bit are different results. actual-case-tests.json records nineteen input cases across these four real sites. None of the rejected candidates was applied to Windows.

Other contexts retain count/state guards, compound calculations, publication effects or insufficient evidence for a single-bit primitive. Existing CPU selectors and user/kernel handling were not changed.

## Tests of the valid substitution contract

There were **24,576 synthetic comparisons in CPL 3, IOPL 0**, covering BTS/BTR/BTC for bits 0..31, boundary/random values, four alignments, IF clear/set and a modeled RAM update before the atomic operation. GPRs, final flags, target memory and live stack are compared.

Only the previous bit is returned through CF in these templates; full-value results are dead. BTS/BTR/BTC do not automatically reproduce every CMPXCHG flag: the consumer must materialize the bit and preserve or reconstruct any live flags. Two separate bit updates also do not automatically preserve the atomicity of one combined update.

Template comparisons are not new Windows patch sites. There were no new 86Box boots. Indirect/generated paths, aliasing and unresolved boundaries remain limits. The Server 2003 patterns are useful search references, but this pass did not establish an additional equivalent FE/SE/Me replacement.

Sources are under source/. Reproduction requires the existing lab's originals, inventories, decoded caches or regeneration, and Python dependencies. Run bit-cas-audit, reference-tests, bit-cas-tests, actual-tests and the finalizer. summary.json and site-decisions.json separate evidence and decisions.

Primary references: [Intel 80386 manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [BTR](https://intel.github.io/SDM/instruction/BTR.html), [BTS](https://intel.github.io/SDM/instruction/BTS.html), [BTC](https://intel.github.io/SDM/instruction/BTC.html). Specific offsets and outcomes come from hash-identified local binaries.
'''
(O/'README-ES.md').write_text(es,encoding='utf-8');(O/'README-EN.md').write_text(en,encoding='utf-8')
iteration={'scope':'This bit-result review only','analysis_passes':2,'analysis_extension':'Second pass includes register-held masks and partial registers, checked against the three supplied positive references.','template_passes':1,'template_comparisons':24576,'reference_harness_attempts':2,'initial_reference_fixture_issue':'Keystone dependency path was missing after three reference recognitions; fixed path and passed all five analyzer controls.','actual_fixture_attempts':3,'initial_actual_pass':'19 Windows 9x inputs and 128 FLTMGR comparisons passed.','extended_fixture_issue':'Kernel preferred image base overlapped the ring-transition GDT scratch mapping; corrected fixture base for the tested relative code.','final_actual_pass':'19 Windows 9x inputs, 128 FLTMGR comparisons, 256 kernel continuation comparisons passed.','Windows_patch_attempts':0,'ISO_build_attempts':0,'full_guest_boots':0}
(O/'iteration-log.json').write_text(json.dumps(iteration,indent=2))
d=O/'source';d.mkdir(exist_ok=True)
for f in TMP.glob('win9x-bit-cas-*.py'):shutil.copyfile(f,d/f.name)
for name in ['win9x-zero-cas-audit.py','win9x-user-cas-audit.py','win9x-user-cpl3-tests.py','win9x-full-instruction-audit.py']:shutil.copyfile(TMP/name,d/name)
manifest={str(f.relative_to(O)).replace('\\','/'):sha(f.read_bytes())for f in sorted(O.rglob('*'))if f.is_file()and f.name!='SHA256SUMS.json'};(O/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
for lang in ['ES','EN']:
 path=P/'r3'/('README-'+lang+'.md');marker='\n## CAS y el bit anterior'if lang=='ES'else'\n## CAS and the previous bit';before=path.read_text(encoding='utf-8').split(marker)[0].rstrip()
 appendix=('\n\n## CAS y el bit anterior\n\nSe contrastaron las referencias BTR/BTS de Server 2003 y se buscó el patrón en FE/SE/Me. Pasaron 24.576 comparaciones de plantillas, 128 de la función FLTMGR de referencia y 256 hasta las continuaciones de los dos kernels. ACPI cambia dos bits aunque solo consulte uno; el auxiliar de NTKERN devuelve éxito de comparación completa. No hubo nuevas sustituciones en 9x ni cambios de ISO. Véase [el informe en español](../bit-cas-review/README-ES.md), también en bit-cas-review dentro del ZIP.\n'if lang=='ES'else'\n\n## CAS and the previous bit\n\nThe Server 2003 BTR/BTS references were checked and the pattern searched in FE/SE/Me. There were 24,576 template comparisons, 128 reference FLTMGR whole-function comparisons and 256 through the two kernel continuations. ACPI changes two bits despite observing one; the NTKERN helper returns full comparison success. No new 9x replacement or ISO change was made. See [the English report](../bit-cas-review/README-EN.md), also under bit-cas-review in the ZIP.\n')
 path.write_text(before+appendix,encoding='utf-8')
sp=P/'r3/summary.json';root=read(sp);root['previous_bit_CAS_review']={'report':'bit-cas-review/summary.json','new_Windows_9x_sites':0,'synthetic_CPL3_comparisons':24576,'Server_reference_patterns':3,'ISO_hashes_unchanged':True};sp.write_text(json.dumps(root,indent=2))
archive=R/'Windows-9x-386-ISA-R3-source-and-docs.zip';tmp=TMP/'win9x-bit-cas-docs-R3.zip';replace={'README-ES.md':P/'r3/README-ES.md','README-EN.md':P/'r3/README-EN.md','summary.json':sp};oldhash={}
with zipfile.ZipFile(archive)as old,zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as new:
 for info in old.infolist():
  if info.filename.startswith('bit-cas-review/'):continue
  b=old.read(info.filename);oldhash[info.filename]=sha(b)
  if info.filename in replace:b=replace[info.filename].read_bytes()
  new.writestr(info.filename,b)
 for f in sorted(O.rglob('*')):
  if f.is_file():new.write(f,'bit-cas-review/'+str(f.relative_to(O)).replace('\\','/'))
with zipfile.ZipFile(tmp)as z:
 assert z.testzip()is None
 for name,digest in oldhash.items():
  if name not in replace:assert sha(z.read(name))==digest,name
 for name,digest in manifest.items():assert sha(z.read('bit-cas-review/'+name))==digest,name
shutil.copyfile(tmp,archive);digest=sha(archive.read_bytes());assert digest==sha(tmp.read_bytes());archive.with_name(archive.name+'.sha256.txt').write_text(digest+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','accepted_new_9x_replacements':0,'template_comparisons':24576,'reference_matches':3,'Server_FLTMGR_comparisons':128,'Server_kernel_continuation_comparisons':256,'ISO_hashes_unchanged':True,'archive_sha256':digest,'report_ES':str(O/'README-ES.md')},indent=2),flush=True)
