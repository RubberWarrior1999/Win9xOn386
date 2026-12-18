from pathlib import Path
import hashlib,json,shutil,zipfile
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'toggle-cas-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp')
read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
scan=read(O/'scan-summary.json');tests=read(O/'toggle-tests.json');controls=read(O/'analyzer-controls.json');cases=read(O/'nearby-NOT-decisions.json')
assert scan['NOT_value_relations']==scan['BTC_value_relations']==0
assert tests['new_synthetic_comparisons']==5024 and len(controls)==17 and len(cases)==4
isos=[]
for r in read(P/'r3/ISO-build.json'):
 f=Path(r['output'])
 with f.open('rb')as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
 assert digest==r['sha256'];isos.append({'system':r['system'],'path':str(f),'sha256':digest,'unchanged':True})
summary={'date':'2026-12-02','request':'Detect additional CAS retry loops suitable for LOCK BTC or LOCK NOT in Windows 98 FE, SE and Me.',**scan,
 'analyzer_controls_passed':len(controls),'new_synthetic_CPL3_comparisons':5024,'NOT_comparisons':3456,'variable_index_BTC_comparisons':1568,'negative_controls':7,'nearby_NOT_contexts_rejected':4,
 'previous_constant_index_BTC_comparisons_not_rerun':8192,'accepted_new_Windows_9x_replacements':0,'Windows_binary_files_changed':0,'ISO_build_attempts':0,'full_guest_boots':0,'ISO':isos,
 'limits':'Bounded symbolic value search over existing CAS inventories and helper targets. USE16 short neighborhoods are hints only. Unknown indirect/generated paths, pointer aliasing, unresolved boundaries and all equivalent arithmetic forms are not proved exhaustively.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));(O/'ISO-unchanged.json').write_text(json.dumps(isos,indent=2))
es='''# Bucles CAS candidatos a LOCK BTC y LOCK NOT

Revisión del 2 de diciembre de 2026 para Windows 98 FE, 98 SE y Me. **No se encontró una sustitución adicional demostrada por LOCK BTC o LOCK NOT. No se modificaron binarios de Windows ni ISO.** Esto no demuestra que no existan otros casos en caminos aún sin resolver.

## Búsqueda

Se revisaron las 124 posiciones PE de usuario que quedaban tras excluir 302 coincidencias ya identificadas como datos u operandos del inventario de 426. La búsqueda incluyó las 50 llamadas a auxiliares/imports de usuario, las 105 llamadas CompareExchange de controladores y los candidatos de kernel/segmentos del inventario existente. Se conservaron 28 contextos inline de usuario, 22 de llamadas y 12 de kernel/segmentos con operaciones de bits o bucles para su revisión; estos 62 contextos no son sustituciones aceptadas.

El reconocimiento conserva la relación entre valor esperado y deseado. Incluye NOT, XOR con todos los bits a 1, máscaras inmediatas o en registros y BTC con índice constante. Se agregaron las identidades de valor de 32 bits NEG/DEC, NEG/SUB 1, INC/NEG, ADD 1/NEG y -1 menos el valor anterior. ADD o SUB 0x80000000 se reconoce como inversión del bit 31; sumar otra potencia de dos no se confunde con invertir ese bit. La normalización sirve para generar candidatos y no supone equivalencia de banderas. Pasaron 17 controles positivos y negativos del analizador.

No apareció ninguna relación nueva de inversión de un bit o del operando completo en los contextos analizados. Las relaciones conocidas de ACPI (AND para borrar dos bits) y NTKERN (borrar un bit del comparando con resultado de éxito de palabra completa) siguen teniendo los descartes del informe bit-cas-review. Una condición de comparación no se elimina por encontrar una operación de bits cerca.

En los 18 contextos CAS crudos de NE USE16 se revisaron además las vecindades cortas ya guardadas; no hubo pistas NOT/BTC/XOR -1. No se confirmó por ello ningún límite de instrucción pendiente ni se presenta esa comprobación como análisis completo de flujo de 16 bits.

## NOT próximos que no son inversiones del estado

| Sistema | Archivo | RVA de llamada CAS | Operación del estado |
| --- | --- | --- | --- |
| 98 FE | ACPI.SYS | 0x59f | old OR mask; la máscara incluye el bit 31 |
| 98 SE | ACPI.SYS | 0x619 | misma actualización OR |
| Me | ACPI.SYS | 0x5f7 | misma actualización OR |
| Me | NIC1394.SYS | 0x65aa | old AND NOT caller_mask; devuelve el valor anterior completo |

En ACPI los NOT construyen máscaras o examinan qué bits estaban desactivados. Con old=0 y máscara efectiva 0x80000001, la actualización escribe 0x80000001: NOT escribiría 0xffffffff y BTC del bit 31 escribiría 0x80000000. En NIC1394 se invierte la máscara que recibe la función; con máscara 0 el estado permanece igual, mientras NOT lo invertiría. nearby-NOT-decisions.json conserva instrucciones originales, hashes y estos contraejemplos estáticos; no son ejecuciones completas de los controladores.

## Pruebas nuevas

Se ejecutaron 5.024 comparaciones sintéticas en CPL 3 e IOPL 0, comparando registros, EFLAGS, memoria y pila viva:

- 3.456 para NOT de 8, 16 y 32 bits, con valores límite/aleatorios, cuatro alineaciones, dos estados de banderas y cambio de RAM antes de la primera operación atómica cuando IF=1.
- 1.568 para BTC con índices en registro 0, 3, 31, 32, 63, 64 y 0xffffffff, incluyendo alineaciones e interferencia de RAM. La variante candidata enmascara una copia del índice a 0..31 y conserva el registro original.
- Siete controles negativos: tres tamaños de NOT con banderas incorrectas y cuatro índices BTC que tocarían otra palabra sin enmascarar.

LOCK NOT conserva las banderas, pero el CAS que finalmente tiene éxito deja las de una comparación igual. En la plantilla probada, los valores completos anterior/nuevo ya no se usan; CMP reg,reg reconstruye esas banderas. Sin esa reconstrucción el control negativo falla aunque memoria y registros coincidan. No se presupone que esta plantilla sirva si sigue vivo el valor completo anterior o nuevo.

BTC sobre un registro reduce el índice al ancho del operando. Con destino en memoria y un índice en registro, bits fuera de rango pueden seleccionar otra palabra. Por ello, trasladar sin más BTC reg,index a LOCK BTC [ptr],index no conserva necesariamente la dirección. Las pruebas comparan también la memoria vecina para detectar ese error. El contrato probado devuelve solo el bit anterior; las demás banderas se normalizan en la continuación.

Las 8.192 comparaciones anteriores de BTC con índices constantes 0..31 siguen en bit-cas-review/single-bit-tests.json. No se repitieron ni se incluyeron en las 5.024 nuevas. Ninguna plantilla se cuenta como sitio real de Windows. No hubo arranques nuevos de 86Box ni pruebas completas del planificador, NMI o MMIO.

## Entrega y límites

Se conservan el selector de CPU y los fallbacks anteriores: 386 usa la alternativa y 486 o superior la ruta nativa correspondiente. No se añadió CLI/STI ni se cambió el tratamiento de interrupciones. Los hashes de las tres ISO R3 se comprobaron contra ISO-build.json y siguen iguales; ISO-unchanged.json registra el resultado.

El ZIP R3 de fuentes y documentación se actualiza con este informe y los scripts, preservando los demás contenidos salvo los README y resumen raíz que incorporan el enlace. Fuentes en source/: auditoría, casos próximos, pruebas y finalizador. La reproducción requiere el inventario, originales, cachés y dependencias del laboratorio existente. Se mantienen pendientes los caminos indirectos/generados, alias y límites todavía sin demostrar. El informe anterior sigue vigente para sus propios casos.

Referencia primaria de disponibilidad y semántica: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), entradas LOCK, NOT y BTC. Los sitios y decisiones específicos se basan en los originales locales identificados por SHA-256.
'''
en='''# CAS loops considered for LOCK BTC and LOCK NOT

December 2, 2026 review for Windows 98 FE, 98 SE and Me. **No additional equivalent LOCK BTC or LOCK NOT replacement was established. No Windows binary or ISO was modified.** This does not prove that no other case exists along unresolved paths.

## Search

The pass reviewed 124 user PE positions after excluding 302 known data/operand matches from the inventory of 426. It also covered fifty user helper/import calls, 105 driver CompareExchange calls, and existing kernel/segmented candidates. Twenty-eight user-inline, twenty-two helper-call and twelve kernel/segmented bit/retry contexts were retained for review. These 62 contexts are not accepted replacements.

Recognition tracks the relation between expected and desired values. It includes NOT, XOR with all ones, immediate/register-held masks and constant-index BTC. Added 32-bit value identities include NEG/DEC, NEG/SUB 1, INC/NEG, ADD 1/NEG and -1 minus the old value. ADD or SUB 0x80000000 is recognized as toggling bit 31; addition of another power of two is not treated as a bit toggle. Normalization generates candidates without assuming flag equivalence. Seventeen positive/negative analyzer controls passed.

No additional single-bit or whole-operand complement relation appeared in the analyzed contexts. The known ACPI two-bit AND updates and NTKERN expected-word bit clear with full-word comparison success retain their rejection decisions from bit-cas-review. A nearby bit operation does not authorize removing a comparison condition.

Existing short neighborhoods around eighteen raw NE USE16 CAS contexts were checked for NOT/BTC/XOR -1 hints; none appeared. This did not establish any unresolved instruction boundary and is not a complete USE16 flow analysis.

## Nearby NOT instructions that do not invert the state

| System | File | CAS call RVA | State update |
| --- | --- | --- | --- |
| 98 FE | ACPI.SYS | 0x59f | old OR mask; mask includes bit 31 |
| 98 SE | ACPI.SYS | 0x619 | same OR update |
| Me | ACPI.SYS | 0x5f7 | same OR update |
| Me | NIC1394.SYS | 0x65aa | old AND NOT caller_mask; returns the complete old value |

ACPI's NOT instructions construct masks or examine previously clear bits. With old=0 and effective mask 0x80000001, the update writes 0x80000001. NOT would write 0xffffffff; BTC bit 31 would write 0x80000000. NIC1394 inverts a caller-supplied clear mask. A zero mask leaves the state unchanged, whereas NOT would invert it. nearby-NOT-decisions.json records original instructions, hashes and these static operand-value counterexamples, not complete driver executions.

## New tests

There were 5,024 synthetic comparisons in CPL 3, IOPL 0, comparing GPRs, EFLAGS, target/neighbor memory and live stack:

- 3,456 for 8/16/32-bit NOT, covering boundary/random values, four alignments, two flag states and a pre-atomic RAM update when IF=1.
- 1,568 for register-index BTC using indices 0, 3, 31, 32, 63, 64 and 0xffffffff, including alignment and RAM interference. The candidate masks an index copy to 0..31 and preserves the original register.
- Seven negative controls: three NOT widths with incorrect live flags and four unmasked BTC indices that address another word.

LOCK NOT leaves flags unchanged, while a successful CAS leaves equal-comparison flags. In the tested template, full old/new register values are dead and CMP reg,reg reconstructs those flags. Without reconstruction, the negative control fails even though memory and GPRs agree. This template is not assumed valid when a full old or new value remains live.

Register BTC wraps its index within the operand width. Memory BTC with a register index can instead select another word, so replacing BTC reg,index with LOCK BTC [ptr],index directly can change the address. Neighbor-memory comparisons expose that error. The tested contract returns only the previous bit and normalizes other flags in its continuation.

The previous 8,192 constant-index BTC comparisons for bits 0..31 remain in bit-cas-review/single-bit-tests.json. They were neither rerun nor included in the 5,024 new comparisons. Templates are not real Windows patch sites. There were no new 86Box boots or complete scheduler, NMI or MMIO tests.

## Delivery and limits

Existing CPU selectors/fallbacks remain: the 386 uses the alternative, while the 486 or later uses the corresponding native path. No CLI/STI was added and interrupt handling was not changed. All three R3 ISO hashes were checked against ISO-build.json and remain unchanged; ISO-unchanged.json records them.

The existing R3 source/documentation ZIP is updated with this report and sources, preserving other entries except the root READMEs/summary that link the report. source/ contains the audit, nearby cases, tests and finalizer. Reproduction requires the existing lab's inventory, originals, caches and dependencies. Indirect/generated paths, aliases and unproved boundaries remain limitations. Earlier reports retain their own scope and decisions.

Primary availability/semantics reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), LOCK, NOT and BTC entries. Specific sites and decisions come from local SHA-256-identified originals.
'''
for lang,body in [('ES',es),('EN',en)]: (O/('README-'+lang+'.md')).write_text(body,encoding='utf-8')
(O/'iteration-log.json').write_text(json.dumps({'scope':'This BTC/NOT follow-up only','analysis_passes':1,'analyzer_controls':17,'template_passes':1,'template_comparisons':5024,'static_nearby_NOT_review':4,'failed_test_assertions':0,'Windows_patch_attempts':0,'ISO_build_attempts':0,'full_guest_boots':0},indent=2))
d=O/'source';d.mkdir(exist_ok=True)
for f in TMP.glob('win9x-toggle-cas-*.py'):shutil.copyfile(f,d/f.name)
for name in ['win9x-bit-cas-audit.py','win9x-zero-cas-audit.py','win9x-user-cas-audit.py','win9x-user-cpl3-tests.py','win9x-full-instruction-audit.py']:shutil.copyfile(TMP/name,d/name)
manifest={str(f.relative_to(O)).replace('\\','/'):sha(f.read_bytes())for f in sorted(O.rglob('*'))if f.is_file()and f.name!='SHA256SUMS.json'}
(O/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
for lang in ['ES','EN']:
 path=P/'r3'/('README-'+lang+'.md');heading='CAS con BTC y NOT'if lang=='ES'else'CAS with BTC and NOT';marker='\n## '+heading
 before=path.read_text(encoding='utf-8').split(marker)[0].rstrip()
 text=('La búsqueda ampliada en FE/SE/Me no estableció nuevas sustituciones por LOCK BTC o LOCK NOT. Se descartaron cuatro contextos donde NOT opera sobre máscaras. Pasaron 5.024 comparaciones nuevas de plantillas, 17 controles de reconocimiento y siete controles negativos. Las ISO y selectores permanecen iguales. Véase [el informe en español](../toggle-cas-review/README-ES.md), también en toggle-cas-review dentro del ZIP.'if lang=='ES'else'The extended FE/SE/Me search established no new LOCK BTC/LOCK NOT replacement. Four nearby-NOT contexts operate on masks. There were 5,024 new template comparisons, seventeen recognition controls and seven negative controls. ISO files and CPU selectors remain unchanged. See [the English report](../toggle-cas-review/README-EN.md), also under toggle-cas-review in the ZIP.')
 path.write_text(before+'\n\n## '+heading+'\n\n'+text+'\n',encoding='utf-8')
sp=P/'r3/summary.json';root=read(sp);root['BTC_NOT_CAS_review']={'report':'toggle-cas-review/summary.json','accepted_new_Windows_9x_sites':0,'new_synthetic_CPL3_comparisons':5024,'analyzer_controls':17,'negative_controls':7,'ISO_hashes_unchanged':True};sp.write_text(json.dumps(root,indent=2))
archive=R/'Windows-9x-386-ISA-R3-source-and-docs.zip';tmp=TMP/'win9x-toggle-cas-docs-R3.zip';replace={'README-ES.md':P/'r3/README-ES.md','README-EN.md':P/'r3/README-EN.md','summary.json':sp};oldhash={}
with zipfile.ZipFile(archive)as old,zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as new:
 for info in old.infolist():
  if info.filename.startswith('toggle-cas-review/'):continue
  b=old.read(info.filename);oldhash[info.filename]=sha(b)
  if info.filename in replace:b=replace[info.filename].read_bytes()
  new.writestr(info.filename,b)
 for f in sorted(O.rglob('*')):
  if f.is_file():new.write(f,'toggle-cas-review/'+str(f.relative_to(O)).replace('\\','/'))
with zipfile.ZipFile(tmp)as z:
 assert z.testzip()is None
 for name,digest in oldhash.items():
  if name not in replace:assert sha(z.read(name))==digest,name
 for name,digest in manifest.items():assert sha(z.read('toggle-cas-review/'+name))==digest,name
shutil.copyfile(tmp,archive);digest=sha(archive.read_bytes());assert digest==sha(tmp.read_bytes());archive.with_name(archive.name+'.sha256.txt').write_text(digest+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','new_Windows_replacements':0,'new_template_comparisons':5024,'ISO_hashes_unchanged':True,'archive_sha256':digest,'archive_entries_preserved':len(oldhash)-len(replace),'report_ES':str(O/'README-ES.md')},indent=2),flush=True)
