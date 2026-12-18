from pathlib import Path
import collections,hashlib,json,shutil,zipfile
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r2';A=P/'full-audit';H=Path(__file__).parent
sha=lambda b:hashlib.sha256(b).hexdigest()
pe=json.loads((O/'PE/build.json').read_text());tests=json.loads((O/'PE/tests.json').read_text());le=json.loads((O/'exchange-build.json').read_text());templates=json.loads((O/'transformation-template-tests.json').read_text())
assert not tests['failures'],tests['failures']
assert {(x['system'],x['file'])for x in pe}=={(x['system'],x['file'])for x in tests['files']}
for x in pe:assert sha(Path(x['output']).read_bytes())==x['output_sha256']
for x in le['records']:assert sha(Path(x['output']).read_bytes())==x['sha256']

# CATALOG.CAB on Me is named .CAB but starts with ASN.1 SignedData, not MSCF.
ex=json.loads((A/'extraction.json').read_text())
for cab in ex['cabinets']:
 if not cab.get('success'):
  b=Path(cab['cab']).read_bytes()
  if bytes.fromhex('06092a864886f70d010702')in b[:32]:cab['excluded_format']='ASN.1 SignedData container, not an MSCF cabinet'
(A/'extraction.json').write_text(json.dumps(ex,indent=2))
audit=json.loads((A/'summary.json').read_text())
for r in audit:
 r['non_cabinet_containers']=[x for x in ex['cabinets']if x.get('excluded_format')and r['system']=='me']
 r['failed_cabinets']=[x for x in r['failed_cabinets']if x['cab']not in {y['cab']for y in r['non_cabinet_containers']}]
(A/'summary.json').write_text(json.dumps(audit,indent=2))
unchanged=[];V=R/'386-cpuid-dispatch-v2'
for manifest in ['PE-build.json','NE-build.json','VMM-build.json']:
 for row in json.loads((V/manifest).read_text()):
  p=Path(row['output']);actual=sha(p.read_bytes());assert actual==row['output_sha256'];unchanged.append({'file':str(p),'sha256':actual})
for row in json.loads((V/'media-VMM-build.json').read_text()):
 p=Path(row['path']);actual=sha(p.read_bytes());assert actual==row['sha256'];unchanged.append({'file':str(p),'sha256':actual})
(O/'preserved-v2-inputs.json').write_text(json.dumps(unchanged,indent=2))

summary=[]
for system in ['98fe','98se','me']:
 rows=[x for x in pe if x['system']==system];lr=next(x for x in le['records']if x['system']==system)
 swaps=sum(s['original_BSWAPs_replaced']for x in rows for s in x['new_changes'])+sum(1 if s['name']=='byteswap32'else 2 if s['name']=='byteswap64'else 0 for s in lr['sites'])
 kinds=collections.Counter(s['kind']for x in rows for s in x['new_changes'])
 summary.append({'system':system,'new_PE_modules':len(rows),'new_LE_modules':1,'new_BSWAP_instruction_fallbacks':swaps,
                 'new_direct_dead_return_LOCK_ADD':kinds['direct-LOCK-ADD'],'new_CLI_LOCK_AND':kinds['kernel-CLI-atomic-and'],
                 'new_NTKERN_fixed_exchange_XCHG':1,'new_NTKERN_CLI_LOCK_ADD':int(system!='me')})
report={'status':'experimental; not boot-tested; not integrated into ISOs or guest disks','date':'2026-12-02',
        'summary':summary,'new_modules':len(pe)+len(le['records']),
        'new_BSWAP_fallbacks':sum(r['new_BSWAP_instruction_fallbacks']for r in summary),
        'actual_binary_comparisons':tests['comparisons']+le['total_comparisons'],
        'synthetic_template_comparisons':templates['synthetic_transformation_comparisons'],
        'selector':'386 fallback; 486 and newer original instructions; no-CPUID 486 identified using EFLAGS.AC',
        'unmodified_release_binary_hashes_verified':len(unchanged),
        'user_mode_CLI_added':False,'complete_all_drivers_kernel_and_user_mode_BSWAP_coverage':False,
        'remaining':'Ambiguous/indirect code, new general NE/LE rewrites, nested cabinets and full guest boot/workload tests remain outside the verified modification set.'}
(O/'summary.json').write_text(json.dumps(report,indent=2))
iterations={'scope':'This R2 work session only; not the historical FE/SE/Me installation-attempt count.',
 'guest_boot_attempts':0,
 'NTKERN_builder_runs':2,
 'NTKERN_first_run':'Stopped on nonzero bytes outside the declared SE code size; replaced per-site selectors with a compact shared selector in verified zero space.',
 'PE_builder_runs':3,
 'PE_builder_progression':['12 FE modules','13 FE modules including the ACPI AND loop','44 FE/SE/Me modules'],
 'PE_test_runs':3,
 'PE_first_test_run':'Test fixture errors: write hook read an unmapped page and route counter treated native retry entry as a second selection. Fixture corrected.',
 'PE_second_test_run':'13 FE files passed; later expanded test operands include low-bit ACPI edge cases.',
 'PE_final_test_run':'44 files passed, 55488 comparisons.',
 'template_test_runs':1,'full_distribution_extraction_runs':1,
 'analysis_correction':'34 NE files with USE32 code segments were rescanned in the correct mode.'}
(O/'iteration-log.json').write_text(json.dumps(iterations,indent=2))
total_mz=sum(r['unique_MZ_files']for r in audit)
table='\n'.join(f"| {s['system']} | {s['new_PE_modules']} + 1 NTKERN | {s['new_BSWAP_instruction_fallbacks']} | {s['new_direct_dead_return_LOCK_ADD']} | {s['new_CLI_LOCK_AND']} | {s['new_NTKERN_fixed_exchange_XCHG']} |"for s in summary)
actual=report['actual_binary_comparisons'];synthetic=report['synthetic_template_comparisons']
texts={
'ES':f'''# Windows 9x en 386: experimento ampliado R2

2026-12-02. Estado: **experimental**. Se prepararon y compararon los binarios; no se probaron arrancando Windows en 86Box ni se integraron en las ISO o discos actuales. No equivale a un parche completo de todos los controladores y componentes.

## Cambios preparados

| Sistema | Modulos nuevos | BSWAP nuevos | LOCK ADD directo | LOCK AND con CLI | XCHG de intercambio fijo |
| --- | ---: | ---: | ---: | ---: | ---: |
{table}

Son {report['new_modules']} modulos nuevos y {report['new_BSWAP_fallbacks']} instancias originales de BSWAP con fallback nuevo. Las cifras de BSWAP cuentan instrucciones originales, no bytes ni stubs: algunos stubs contienen dos BSWAP. Las instrucciones originales siguen disponibles en la ruta nativa.

El paquete conserva tambien el TCPIP.SYS de la primera prueba de Me, con su LOCK ADD directo en RVA 0xF787 y las 15 conversiones BSWAP anteriores. Conserva los tres auxiliares de Me de incremento, decremento y suma de R1; ademas agrega la alternativa de suma con CLI y LOCK ADD a los auxiliares identificados de FE y SE. Las dos conversiones XCHG de MSJAVA.DLL en SE y Me ya estaban en v2 y se conservaron.

## Selector de procesador

El 386 usa las secuencias compatibles. El 486 y posteriores ejecutan las instrucciones originales del sitio seleccionado. Sin CPUID, EFLAGS.AC distingue un 386 de un 486. Se probaron rutas de 386, 486 sin CPUID, 486 con CPUID y Pentium. Los nuevos selectores de NTKERN comparten una rutina dentro del espacio libre verificado del objeto; se conservan sus tablas de paginas, fixups y otros objetos.

## Intercambios con XCHG

Se identifico un bucle de intercambio fijo en NTKERN de cada sistema. Su operando EDX permanece fijo y el salto vuelve al mismo CMPXCHG sin restablecer EAX a una constante ni recalcular una suma. La alternativa del 386 es:

```asm
mov eax,edx
xchg dword ptr [ecx],eax
cmp eax,eax
```

XCHG sobre memoria conserva la indivisibilidad del intercambio y devuelve el valor anterior. CMP reproduce las banderas del CMPXCHG exitoso. Este camino no necesita CLI. Las pruebas fuerzan tambien un primer intento fallido del bucle original: este reintenta, mientras XCHG produce el mismo resultado en un intercambio.

No se cambia un intercambio condicional aislado por XCHG. Tampoco un bucle que restablezca el valor esperado en cada intento, espere una condicion concreta o recalculase una transformacion con el valor actualizado. El test incluye un contraejemplo: con memoria=2, esperado=0 y deseado=7, CMPXCHG conserva 2 y un XCHG incorrecto escribiria 7.

## Operaciones aritmeticas y logicas

Se revisaron patrones canonicos para INC, DEC, ADD, SUB, AND, OR, XOR, NOT, NEG, BTS, BTR y BTC. El criterio es que la comparacion solo gestione los reintentos, que el destino sea el mismo y que se conserven las salidas y banderas requeridas. Los casos complejos o ambiguos quedan sin modificar.

En ACPI.SYS de cada sistema se encontro:

```asm
retry:
mov edx,eax
and edx,0xfffffffc
lock cmpxchg dword ptr [ecx],edx
jne retry
```

El codigo posterior utiliza un bit del EAX anterior. La alternativa mantiene EAX y EDX, protege la lectura/calculo con CLI, actualiza mediante LOCK AND y reproduce las banderas del intercambio exitoso. Restaura el IF de entrada, incluso IF=0. No usa STI incondicionalmente. Se asumen una sola CPU, memoria RAM ordinaria e interrupciones enmascarables; CLI no demuestra seguridad frente a SMP, NMI, DMA o fallos de pagina.

WBEMCOMN.DLL de cada sistema descarta el resultado antiguo de un LOCK XADD mediante una sobrescritura completa de EAX. Se usa LOCK ADD en esos tres sitios, sin CLI ni otro manejador en modo usuario. Los XADD con resultado utilizado o no demostrado se conservan.

NOT, NEG, BTS, BTR, BTC y SUB se incluyeron en el clasificador y en pruebas de plantillas. No se encontraron sitios adicionales confirmados de esos tipos en el conjunto revisado. No se inventaron sustituciones para completar una lista. Las mascaras constantes de un bit pueden convertirse en BTS/BTR/BTC en las plantillas; un indice variable requiere estudiar la diferencia entre el rango de bits de un registro y el de memoria, por lo que se rechaza la sustitucion directa. CF y las otras salidas se comprueban antes de aceptar una conversion.

## BSWAP y alcance pendiente

Las secuencias de 386 preservan las banderas y los registros auxiliares. Para EAX se usa PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Los registros sin mitades de ocho bits usan temporalmente EAX, preservandolo. Los trampolines mantienen el codigo nativo para el 486. No se convierten coincidencias de BSWAP ESP ni bytes ambiguos por busqueda ciega.

Se inventariaron {total_mz} archivos MZ distintos de las distribuciones principales. Se extrajeron los miembros de los CAB MSCF presentes y se revisaron los archivos MZ directos. CATALOG.CAB de Me es un contenedor ASN.1 SignedData, no un CAB MSCF; se registro como tal. Los segmentos NE USE32 se decodificaron como 32 bits.

El seguimiento de flujo PE empieza en entradas, exportaciones, llamadas/saltos directos y ciertos punteros reubicados a funciones. Es conservador e incompleto ante flujo indirecto; no prueba ejecucion real. El desensamblado lineal tambien encuentra tablas de datos con bytes que parecen instrucciones. Se aplazan los tramos con entradas interiores, llamadas/retornos que no se puedan reubicar con seguridad, instrucciones ambiguas y otras dificultades. Los NE/LE generales requieren tratamiento adicional; solo se modificaron los auxiliares NTKERN identificados. Los CAB anidados y contenedores instalados generados posteriormente no estan cubiertos por una afirmacion exhaustiva.

## Pruebas

- {actual} comparaciones sobre los binarios R2 reales, incluidas rutas de CPU y reubicacion PE en dos bases de carga. Se comparan registros, EFLAGS y memoria viva escrita; se excluye el espacio temporal de pila situado bajo el ESP de entrada.
- {synthetic} comparaciones de plantillas sinteticas para los doce operadores. Estas NO son instancias adicionales parcheadas en Windows.
- Tres ejemplos inseguros rechazados: CAS condicional, valor esperado restablecido y bits con indice variable no normalizado.
- {len(unchanged)} binarios de entrada v2 comprobados contra sus hashes registrados y conservados.

Las pruebas usan Unicorn y un modelo explicito de AC/ID/CPUID. La RAM creada para los operandos de prueba no representa dispositivos ni efectos MMIO. Falta validar arranque, instalacion, red, multimedia y controladores reales en 86Box. No se afirma una mejora de rendimiento medida ni compatibilidad integral de cada modulo con todas las demas instrucciones del 386.

`iteration-log.json` registra esta ampliacion: dos ejecuciones del constructor NTKERN, tres del constructor PE, tres del comprobador PE y cero intentos de arranque del invitado. La primera construccion NTKERN se detuvo ante datos que no eran espacio libre; el primer comprobador PE tuvo errores del entorno simulado que se corrigieron. No se mezclan estos recuentos con intentos historicos de instalacion.

## Archivos y uso

`98fe/NTKERN.VXD`, `98se/NTKERN.VXD`, `me/NTKERN.VXD` y `me/TCPIP.SYS` son las copias de laboratorio. Los componentes PE adicionales estan en `PE/<sistema>/`. Los JSON contienen hashes, bytes originales/nuevos, offsets, clasificacion y pruebas. `PE/deferred.json` explica los casos aplazados, incluidos algunos ya cubiertos por v2. La documentacion y los informes se incluyen en el ZIP sin los archivos originales extraidos.

Estos NTKERN son componentes de distribucion. Un Windows instalado que incluya NTKERN dentro de VMM32 necesita un tratamiento acorde con su contenedor; copiar este archivo suelto no constituye una actualizacion verificada. La integracion en CAB/ISO y las pruebas de invitado quedan pendientes.

El codigo de `source/` reproduce el trabajo en el mismo espacio de trabajo, con los originales y dependencias existentes. Orden: construir R1 con `build-lab.py`, ejecutar la auditoria completa, refinar/clasificar y actualizar operadores, construir `win9x-exchange-r2.py`, construir/probar los PE y ejecutar las pruebas de plantillas. Los offsets solo valen para los hashes registrados. Las ISO v2 siguen siendo los medios actuales.

Referencia: [manuales de Intel, volumen 2 para las instrucciones y volumen 3 para privilegios/interrupciones](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Los hallazgos concretos y las cifras proceden de los archivos locales identificados en los JSON.
''',
'EN':f'''# Windows 9x on a 386: expanded R2 experiment

2026-12-02. Status: **experimental**. Binaries have been prepared and compared; they have not been boot-tested in 86Box or integrated into current ISOs/guest disks. This is not a complete patch of every driver and component.

## Prepared changes

| System | New modules | New BSWAPs | Direct LOCK ADD | CLI + LOCK AND | Fixed-exchange XCHG |
| --- | ---: | ---: | ---: | ---: | ---: |
{table}

There are {report['new_modules']} new modules and {report['new_BSWAP_fallbacks']} original BSWAP instruction instances with new fallbacks. BSWAP counts refer to original instructions, not bytes or stubs: some stubs contain two BSWAPs. Original instructions remain available on the native route.

The package also preserves the first experimental Me TCPIP.SYS with direct LOCK ADD at RVA 0xF787 and its 15 earlier BSWAP conversions. It retains the three R1 Me increment/decrement/exchange-add helpers and adds a CLI-plus-LOCK-ADD alternative to the identified FE/SE exchange-add helpers. The two MSJAVA.DLL XCHG conversions in SE/Me were already in v2 and remain unchanged.

## CPU selector

The 386 uses compatible sequences. A 486 or newer executes the original instructions at the selected site. Without CPUID, EFLAGS.AC distinguishes the 386 from a 486. Tested routes include 386, no-CPUID 486, CPUID-capable 486 and Pentium. New NTKERN guards share a selector in verified unused object bytes; page tables, fixups and other objects are preserved.

## Fixed exchanges with XCHG

One fixed-value exchange loop was identified in each system's NTKERN. EDX remains fixed and the back edge repeats CMPXCHG without resetting expected EAX to a constant or recalculating arithmetic. The 386 alternative is:

```asm
mov eax,edx
xchg dword ptr [ecx],eax
cmp eax,eax
```

Memory XCHG retains exchange atomicity and returns the previous value. CMP reproduces successful-CMPXCHG status flags. This path needs no CLI. Tests also force an initial failed comparison: the original retries while XCHG obtains the same result with one exchange.

An isolated conditional exchange is not replaced by XCHG. Nor is a loop that resets its expected value, waits for a specific condition or recalculates a transformation after failure. A counterexample is included: with memory=2, expected=0 and desired=7, CMPXCHG keeps 2 whereas an incorrect XCHG writes 7.

## Arithmetic and logical operations

Canonical retry patterns were reviewed for INC, DEC, ADD, SUB, AND, OR, XOR, NOT, NEG, BTS, BTR and BTC. The comparison must only implement interference retries, the target must stay the same, and required outputs/flags must survive. Complex or ambiguous cases remain unchanged.

Each ACPI.SYS contains:

```asm
retry:
mov edx,eax
and edx,0xfffffffc
lock cmpxchg dword ptr [ecx],edx
jne retry
```

Following code needs a bit from the old EAX value. The alternative preserves EAX/EDX, protects the load/calculation with CLI, updates memory with LOCK AND and reproduces successful-comparison flags. Incoming IF is restored, including IF=0; there is no unconditional STI. These variants assume one CPU, ordinary RAM and maskable interrupts. CLI does not prove safety against SMP, NMI, DMA or page faults.

Each WBEMCOMN.DLL discards one LOCK XADD old-value result with a full EAX overwrite. Those three sites use LOCK ADD without CLI or a new user-mode handler. XADD sites with live or unproved results remain unchanged.

NOT, NEG, BTS, BTR, BTC and SUB were included in classification and template tests. No additional confirmed sites of those types were found in the reviewed set. No substitutions were invented merely to fill a list. Constant single-bit masks can use BTS/BTR/BTC in templates. A variable bit index requires checking register-versus-memory bit-range semantics and is rejected for direct substitution. CF and other outputs must be checked before conversion.

## BSWAP and remaining coverage

386 sequences preserve flags and scratch registers. EAX uses PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Registers without eight-bit halves temporarily use a saved EAX. Trampolines retain native 486 code. BSWAP ESP matches and ambiguous byte patterns are not blindly rewritten.

The inventory covers {total_mz} distinct MZ files from the main distribution folders, extracting members of the available MSCF cabinets and reading direct MZ files. Me CATALOG.CAB is ASN.1 SignedData rather than an MSCF cabinet and is recorded separately. NE USE32 segments were decoded as 32-bit code.

PE control-flow decoding starts at entries, exports, direct calls/branches and selected relocated function pointers. It is conservative and incomplete for indirect flow; it does not prove runtime execution. Linear decoding also finds instruction-like bytes in data tables. Interior entry points, unsafe stolen call/return spans, ambiguous instructions and other difficult cases are deferred. General NE/LE rewriting needs additional work; only the identified NTKERN helpers were changed. Nested cabinets and subsequently generated installed containers are not covered by an exhaustive claim.

## Validation

- {actual} comparisons on actual R2 binaries, including CPU routes and PE relocation at two load bases. Complete GPRs, EFLAGS and written live memory are compared; dead stack scratch below incoming ESP is excluded.
- {synthetic} synthetic template comparisons for twelve operators. These are NOT additional modified Windows instruction instances.
- Three unsafe examples are rejected: conditional CAS, reset expected value and an unnormalized variable bit index.
- {len(unchanged)} v2 input binaries verified against their recorded hashes and preserved.

Tests use Unicorn and explicitly modeled AC/ID/CPUID. Fault-mapped operand RAM does not represent real devices or MMIO effects. Boot, installation, networking, multimedia and real-driver tests in 86Box remain outstanding. No measured speedup or whole-module compatibility with all other 386 instruction requirements is claimed.

`iteration-log.json` records this expansion: two NTKERN builder runs, three PE builder runs, three PE test runs and zero guest boot attempts. The first NTKERN run stopped at bytes that were not free space; the first PE test run had simulation-fixture errors that were corrected. These counts are separate from historical installation attempts.

## Files and use

`98fe/NTKERN.VXD`, `98se/NTKERN.VXD`, `me/NTKERN.VXD` and `me/TCPIP.SYS` are laboratory copies. Additional PE components are in `PE/<system>/`. JSON records provide hashes, original/new bytes, offsets, classifications and tests. `PE/deferred.json` explains deferred cases, including some already covered by v2. The ZIP contains reports and documentation without extracted original files.

These NTKERN files are distribution components. An installed Windows with NTKERN inside VMM32 needs matching container handling; copying this standalone file is not a verified installed-system update. CAB/ISO integration and guest testing remain outstanding.

`source/` reproduces the work in the same workspace with the original inputs and existing dependencies. Order: build R1 with `build-lab.py`; run full audit, refinement/classification and operator refresh; build `win9x-exchange-r2.py`; build/test the PE files; run template tests. Offsets apply only to recorded input hashes. Existing v2 ISOs remain the current installation media.

Reference: [Intel manuals, volume 2 for instruction semantics and volume 3 for privilege/interrupts](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Specific findings and counts derive from the local files identified in the JSON reports.
'''}
for lang,text in texts.items():(O/f'README-{lang}.md').write_text(text,encoding='utf-8')
src=O/'source';src.mkdir(exist_ok=True)
names=['win9x-full-instruction-audit.py','win9x-classify-candidates.py','win9x-refine-audit.py','win9x-refresh-ops.py','win9x-exchange-r2.py','win9x-build-pe-r2.py','win9x-test-pe-r2.py','win9x-test-transformations.py','win9x-finalize-r2.py']
for name in names:
 p=H/name
 if p.resolve()!=(src/name).resolve():shutil.copyfile(p,src/name)
shutil.copyfile(P/'build-lab.py',src/'build-lab.py')
auditout=O/'audit';auditout.mkdir(exist_ok=True)
for p in A.glob('*.json'):shutil.copyfile(p,auditout/p.name)
files=[p for p in O.rglob('*')if p.is_file()and p.name!='SHA256SUMS.txt'and 'stock'not in p.relative_to(O).parts and '__pycache__'not in p.parts]
(O/'SHA256SUMS.txt').write_text('\n'.join(f'{sha(p.read_bytes())}  {p.relative_to(O).as_posix()}'for p in sorted(files))+'\n')
dest=R/'Windows-9x-386-direct-instructions-R2-experimental.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED)as z:
 for p in files+[O/'SHA256SUMS.txt']:z.write(p,p.relative_to(O))
with zipfile.ZipFile(dest)as z:assert z.testzip()is None
for line in (O/'SHA256SUMS.txt').read_text().splitlines():
 digest,name=line.split('  ',1);assert sha((O/name).read_bytes())==digest
print(json.dumps({'summary':report,'zip':str(dest),'bytes':dest.stat().st_size,'sha256':sha(dest.read_bytes())}),flush=True)
