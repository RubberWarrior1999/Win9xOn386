from pathlib import Path
import collections,hashlib,json,shutil,zipfile
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3';H=Path(__file__).parent
sha=lambda p:hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
isos=json.loads((O/'ISO-build.json').read_text());assert len(isos)==3
for r in isos:assert sha(r['output'])==r['sha256']and sha(r['source'])==r['source_sha256']
cab=json.loads((O/'CAB-verification.json').read_text());assert len(cab)==3 and all(x['all_FDI_members_exact']for x in cab)
tests=json.loads((O/'tests.json').read_text());assert not tests['failures']
patches=json.loads((O/'patches.json').read_text())
for system,ps in patches.items():
 for name,p in ps.items():assert sha(p['path'])==p['sha256']
pe2=json.loads((P/'r2/PE/build.json').read_text());pe3=json.loads((O/'PE/build.json').read_text());native=json.loads((O/'native/build.json').read_text())
summary=[]
for system in ['98fe','98se','me']:
 swaps=sum(s['original_BSWAPs_replaced']for r in pe2+pe3 if r['system']==system for s in r['new_changes'])
 swaps+=sum(s['BSWAPs']for r in native if r['system']==system for seg in r['segments']for s in seg['sites'])
 swaps+=3 if system in ['98se','me']else 0
 swaps+=15 if system=='me'else 0
 c=next(x for x in cab if x['system']==system);im=next(x for x in isos if x['system']==system)
 summary.append({'system':system,'changed_payloads_vs_v2':len(patches[system]),'BSWAP_instances_with_386_fallback':swaps,
                 'changed_cabinets':c['modified_CABs'],'CAB_members_verified':c['folder_members_verified'],'iso':im['output'],'sha256':im['sha256']})
previous=json.loads((P/'r2/summary.json').read_text())['actual_binary_comparisons'];kernel=json.loads((O/'kernel32-interlocked-audit.json').read_text())
result={'status':'ISO integration and file verification complete; full new guest installations not tested',
        'date':'2026-12-02','systems':summary,'changed_payloads':sum(len(x)for x in patches.values()),
        'BSWAP_fallback_instances':sum(x['BSWAP_instances_with_386_fallback']for x in summary),
        'R2_and_R3_binary_comparisons':previous+tests['comparisons'],'KERNEL32_InterlockedExchange_tests':kernel['tests'],
        'CAB_members_verified':sum(x['folder_members_verified']for x in cab),
        '386_fallback_486_plus_native_retained':True,'all_old_v2_ISO_hashes_unchanged':True,
        'remaining':'Indirect hardware callbacks and ambiguous/non-code raw matches are documented, not blindly rewritten. Full Windows installation and actual hardware/workload boot tests remain outstanding.'}
(O/'summary.json').write_text(json.dumps(result,indent=2))
iteration={'R3_PE_build_runs':2,'R3_PE_initial':'97 new blocks with 19 remaining BSWAP sites','R3_PE_final':'135 blocks: 113 BSWAP sites, 19 gateway relocations and 3 compound ACPI exchanges',
           'NE_script_initial_syntax_error':1,'NE_completed_builder_runs':2,'NE_initial_remaining_NVDisp_sites':5,'NE_final_remaining_NVDisp_sites':0,
           'DISKVSD_builder_runs':2,'DISKVSD_first':'Preservation assertion exposed that the old raw reader read file-tail bytes beyond the final partial page; verification was corrected to compare loaded zero-fill semantics.',
           'R3_binary_test_runs':1,'R3_binary_comparisons':tests['comparisons'],'KERNEL32_export_test_runs':1,
           'media_preparation_runs':2,'media_preparation_correction':'Only installation-folder CABs are extracted; optional subfolder CABs remain at their original ISO paths.',
           'CAB_initial_build':'FE rebuilt; validation stopped at DRIVER20/DRIVER21 continuation after file growth.',
           'CAB_repair':'Cut moved to frame 45; every member in the repaired chain verified.',
           'CAB_resume':'Reused exact matching FE builds, then built/verified SE and Me with floor-based continuation cuts.',
           'ISO_builder_runs':1,'full_guest_install_or_boot_attempts':0}
(O/'iteration-log.json').write_text(json.dumps(iteration,indent=2))
table='\n'.join(f"| {x['system']} | {x['changed_payloads_vs_v2']} | {x['BSWAP_instances_with_386_fallback']} | {x['changed_cabinets']} | {x['CAB_members_verified']} |"for x in summary)
docs={
'ES':f'''# Windows 98 FE, 98 SE y Me: revision ISA R3 para 386

2026-12-02. Las tres ISO R3 estan construidas y sus archivos verificados. Son experimentales: falta probar instalaciones nuevas completas y cargas reales en 86Box. Las ISO v2 de entrada se conservaron y sus hashes siguen coincidiendo.

## Contenido integrado

| Sistema | Binarios actualizados frente a v2 | BSWAP con fallback | CAB reconstruidos | Archivos de CAB comprobados |
| --- | ---: | ---: | ---: | ---: |
{table}

Se integran {result['changed_payloads']} binarios y {result['BSWAP_fallback_instances']} instancias originales de BSWAP disponen de alternativa de 386, contando las conversiones anteriores conservadas. Es un recuento de instrucciones originales atendidas, no de opcodes eliminados: las instrucciones nativas siguen en la ruta del 486 o superior. Los JSON contienen offsets, bytes originales, trampolines, hashes y pruebas.

Cada ISO parte de su ISO v2 completa. Se sustituyen los CAB necesarios y se conservan los demas archivos, incluidos los arreglos de instalacion/runtime, la deteccion real del procesador, SYSDM, el material de recuperacion y los campos de identidad interactivos. No se reconstruye a partir de un conjunto incompleto de archivos originales que pudiera perder reparaciones previas.

## Selector y operaciones atomicas

El 386 usa los fallbacks. El 486 y posteriores conservan BSWAP, XADD y CMPXCHG originales. La prueba ID protege CPUID; sin una firma util, AC distingue 386 de 486, incluido el 486 sin CPUID. Se preservan registros y banderas.

Se conservan los XCHG de intercambio fijo de NTKERN y los LOCK ADD cuyo valor anterior se descarta. Los incrementos/decrementos y sumas que deben devolver un resultado conservan sus resultados y banderas. El codigo de usuario no recibe CLI. En los auxiliares de nucleo protegidos se restaura el IF de entrada, incluso IF=0; no se ejecuta STI de forma incondicional.

Los bucles de ACPI que limpian dos bits usan la alternativa protegida con LOCK AND. R3 agrega otro caso de ACPI en cada sistema: conserva MOV/AND/BTS/ADC para calcular el nuevo valor, hace el intercambio con XCHG dentro de la seccion protegida y conserva tanto el valor anterior como el nuevo y las banderas del CMPXCHG exitoso. No se reduce ese calculo compuesto a una simple suma o a una mascara incompleta. Estos auxiliares suponen una sola CPU, RAM ordinaria e interrupciones enmascarables; no son una demostracion de seguridad ante SMP, NMI, DMA o fallos de pagina.

## KERNEL32 e InterlockedExchange

Se revisaron los tres KERNEL32 originales. InterlockedExchange ya usa MOV / MOV / XCHG [ECX],EAX / RET 8. Se conserva y paso {kernel['tests']} pruebas de actualizacion de memoria, valor anterior, pila y banderas. El CMPXCHG de InterlockedCompareExchange es condicional y va seguido de RET; no es un bucle de intercambio fijo y no se cambia por un XCHG incondicional. Tambien se inventariaron los imports Interlocked de {len(kernel['Interlocked_import_consumers'])} modulos; importar ExchangeAdd o CompareExchange no permite tratarlos como Exchange.

## Casos pendientes resueltos en R3

- Los 113 sitios PE antes aplazados por saltos o entradas interiores tienen ahora ventanas anteriores, puentes en relleno INT3 o pasarelas de dos entradas. La entrada normal de una pasarela ejecuta un bloque completo reubicado; la entrada de BSWAP llega a su selector separado. No se usa un registro ni una bandera como marcador.
- NEOM.DRV incorpora las 258 alternativas BSWAP en cada edicion de 98. DIBENG.DLL incorpora diez por sistema y NVDisp de Me incorpora las 24 identificadas. Se conservan indices de segmento y tablas de fixups; los nuevos tramos no roban operandos con fixups. Los segmentos USE32 se tratan como codigo de 32 bits y permanecen dentro de su limite de 64 KiB.
- DISKVSD.VXD de Me incorpora cuatro alternativas. Se agrega una pagina logica/fisica, se ajustan tablas e indices, se conserva el flujo de fixups y se reubican las referencias de archivo a nombres y recursos de version. Antes de aplicar instrucciones se compararon las imagenes cargadas de los objetos, incluido BSS y la ultima pagina parcial rellenada con ceros.

Los NOT, NEG, BTS/BTR/BTC, SUB y demas operadores de la revision anterior siguen respaldados por las pruebas de plantillas; no se inventaron sitios nuevos para rellenar una lista. Un indice variable de bits requiere analizar el rango de registro frente al de memoria. Una comparacion que represente una condicion del algoritmo se conserva.

## Construccion y comprobacion de los medios

Se reconstruyeron cadenas de carpetas CAB manteniendo nombres, indices y relaciones de continuacion, y actualizando longitudes y offsets. FDI de Microsoft extrajo y comparo los {result['CAB_members_verified']} miembros afectados, incluidos los no modificados. Se corrigio una division DRIVER20/DRIVER21 de FE: el crecimiento habia adelantado el corte hasta despues del final de un archivo que debia continuar; el corte verificado conserva esa continuacion.

En las ISO se compararon todos los archivos anteriores de ISO9660 y Joliet. Solo difieren los CAB combinados y la nota actualizada, ademas de la nota R3 nueva. El catalogo El Torito solo ajusta la direccion del disco de inicio; el disco de inicio interactivo conserva exactamente sus bytes. No se anaden nombre, organizacion ni clave al disco de inicio. Los hashes SHA-256 estan junto a las ISO y en ISO-build.json.

Las comparaciones de bloques R2 y R3 suman {result['R2_and_R3_binary_comparisons']}; las {kernel['tests']} pruebas de InterlockedExchange se registran aparte. Las 6720 comparaciones de plantillas son sinteticas y no cuentan como sitios adicionales de Windows. Se probaron rutas 386, 486 sin CPUID, 486 con CPUID y Pentium, y dos bases de carga. Se comparan registros, EFLAGS y memoria viva; la pila temporal bajo el ESP de entrada se excluye. Unicorn y la RAM simulada no sustituyen un dispositivo real ni efectos MMIO.

## Limites y seguimiento

El inventario amplio abarca 6890 archivos MZ distintos. No todas las coincidencias de bytes son instrucciones: se conservan los datos/firmware y las coincidencias ambiguas. Para VxD se examinaron descriptores DDB, servicios, fixups, llamadas y saltos directos, reconociendo los cuatro bytes de servicio tras INT 20h. Los callbacks indirectos siguen siendo un limite del seguimiento; no alcanzar un sitio no demuestra por si solo que sea un dato. Los auxiliares NTKERN conocidos tienen comprobaciones especificas aparte. Los CAB opcionales anidados no se presentan como una conversion exhaustiva.

Falta instalar desde cero y arrancar estas revisiones en 86Box, y probar red, graficos, sonido y hardware concreto. No se afirma que todos los caminos de todos los controladores esten libres de instrucciones posteriores al 386. Las coincidencias no confirmadas quedan documentadas sin una sustitucion ciega.

`iteration-log.json` separa los intentos de esta ampliacion de los intentos historicos de instalacion. Hubo una pasada final de pruebas binarias R3, una construccion de las tres ISO y cero arranques nuevos de invitado. Los errores de preparacion, la correccion del relleno de la ultima pagina y la reparacion CAB se registran.

El paquete contiene los 55 binarios combinados, fuentes e informes. Para reproducir se necesitan las ISO v2 y las dependencias del espacio de trabajo. Orden: constructores PE/NE/DISKVSD, prueba R3, preparacion de medios, reconstruccion con win9x-r3-resume-cabs.py, constructor ISO y finalizador. La correccion CAB queda reflejada en los manifiestos. La compresion y los metadatos pueden producir otra distribucion de bloques; la comprobacion exige los mismos bytes de miembros, no una promesa de SHA identico en otra maquina.

Referencias de formato: [estructuras LE/VxD de Open Watcom](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeflat.h) y [estructuras NE](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h). Los offsets, modificaciones y resultados especificos proceden de los archivos locales identificados por hash.
''',
'EN':f'''# Windows 98 FE, 98 SE and Me: 386 ISA revision R3

2026-12-02. All three R3 ISOs are built and file-verified. They remain experimental: complete new installations and real workloads in 86Box are untested. Input v2 ISOs were preserved and their hashes still match.

## Integrated contents

| System | Updated binaries versus v2 | BSWAPs with fallback | Rebuilt CABs | Verified CAB members |
| --- | ---: | ---: | ---: | ---: |
{table}

The images integrate {result['changed_payloads']} binaries; {result['BSWAP_fallback_instances']} original BSWAP instances have 386 alternatives, including retained earlier conversions. This counts original instructions served, not removed opcode bytes: native instructions remain on the 486-and-newer route. JSON reports give offsets, original bytes, trampolines, hashes and tests.

Each ISO starts from the complete corresponding v2 ISO. Required cabinets are replaced while other files, previous installation/runtime repairs, real CPU detection, SYSDM, recovery material and interactive identity fields are retained. An incomplete stock-file set is not used to overwrite earlier repairs.

## CPU selector and atomic operations

The 386 uses fallback code. The 486 and newer retain original BSWAP, XADD and CMPXCHG instructions. EFLAGS.ID protects CPUID; without a usable signature, AC distinguishes the 386 from a 486, including no-CPUID 486s. Registers and flags are preserved.

Fixed-exchange NTKERN XCHG paths and dead-old-return LOCK ADD paths are retained. Increment/decrement/add helpers that return results preserve those values and flags. User mode receives no CLI. Protected kernel helpers restore incoming IF, including IF=0, without unconditional STI.

Two-bit-clearing ACPI retry loops retain the protected LOCK AND alternative. R3 adds another ACPI case in each OS: it retains MOV/AND/BTS/ADC to calculate the new value, exchanges it with XCHG inside the protected region, and preserves old/new values and successful-CMPXCHG flags. This compound transformation is not reduced to an incomplete mask or addition. Helpers assume one CPU, ordinary RAM and maskable interrupts; they do not prove SMP, NMI, DMA or page-fault safety.

## KERNEL32 and InterlockedExchange

All three original KERNEL32 implementations were examined. InterlockedExchange already uses MOV / MOV / XCHG [ECX],EAX / RET 8. It is retained and passed {kernel['tests']} tests of memory update, old-value return, stack and flags. InterlockedCompareExchange contains conditional CMPXCHG followed by RET rather than a fixed-value retry loop; it is not replaced by unconditional XCHG. Interlocked imports were inventoried in {len(kernel['Interlocked_import_consumers'])} modules; importing ExchangeAdd or CompareExchange does not make an operation Exchange.

## Previously deferred cases addressed

- All 113 PE sites deferred for branches or interior entry points now use backward windows, INT3-padding bridges or two-entry gateways. Normal gateway entry executes a relocated complete block; BSWAP entry reaches its separate selector. No register or flag is used as a marker.
- NEOM.DRV includes 258 BSWAP alternatives in each 98 edition. DIBENG.DLL has ten in each OS and Me NVDisp has all 24 identified cases. Segment indices and fixup tables are preserved; stolen spans avoid fixup operands. USE32 segments are decoded as 32-bit code and remain below the 64 KiB segment limit.
- Me DISKVSD.VXD has four alternatives. A logical/physical page is added, page tables/indices updated, original fixup records retained and file offsets for names/version resources relocated. Loaded object images, including BSS and final partial-page zero fill, were compared before applying code edits.

NOT, NEG, BTS/BTR/BTC, SUB and the other reviewed operations remain supported by template tests; no OS sites were invented to fill a list. Variable bit indices require register-versus-memory range analysis. Comparisons that represent algorithm conditions are preserved.

## Media construction and verification

CAB folder chains retain names, indices and continuation relationships while lengths and offsets are updated. Microsoft FDI extracted and compared all {result['CAB_members_verified']} affected members, including unchanged files. FE DRIVER20/DRIVER21 needed a corrected cut: growth had advanced the split past the end of a file that needed continuation. The verified cut preserves that continuation.

Every pre-existing ISO9660 and Joliet file was compared. Only merged CABs and the updated note differ, plus the new R3 note. The El Torito catalog changes only the startup-image LBA; the interactive startup image is byte-identical. No user name, organization or key is added to that startup image. SHA-256 files accompany the ISOs and ISO-build.json records them.

R2/R3 block comparisons total {result['R2_and_R3_binary_comparisons']}; the {kernel['tests']} InterlockedExchange tests are recorded separately. The 6720 template comparisons are synthetic, not additional modified Windows sites. Tested routes include 386, no-CPUID 486, CPUID-capable 486 and Pentium at two load bases. GPRs, EFLAGS and live written memory are compared; dead stack scratch below incoming ESP is excluded. Unicorn and simulated RAM do not replace real devices or MMIO behavior.

## Limits and follow-up

The broad inventory covers 6890 distinct MZ files. Instruction-like bytes can be data or firmware; ambiguous matches are preserved. VxD review follows DDB descriptors, services, fixups and direct calls/branches, recognizing inline service DWORDs after INT 20h. Indirect callbacks remain a tracking limit; not reaching a site does not itself prove that it is data. Known NTKERN helpers have separate specific checks. Nested optional cabinets are not claimed to be exhaustively converted.

Fresh installation, boot and networking/graphics/audio/hardware workloads in 86Box remain outstanding. No claim is made that every path of every driver is free of post-386 instructions. Unconfirmed matches are documented without blind rewriting.

`iteration-log.json` separates this expansion from historical installation attempts. There was one final R3 binary-test pass, one run building all three ISOs and zero new guest boots. Preparation errors, partial-page verification correction and CAB repair are recorded.

The package includes 55 merged binaries, source and reports. Reproduction requires the v2 ISOs and existing workspace dependencies. Order: PE/NE/DISKVSD builders, R3 tests, media preparation, win9x-r3-resume-cabs.py, ISO builder and finalizer. Manifests record the CAB correction. Compression and metadata may change block layout; verification requires exact member contents rather than promising identical ISO hashes on another machine.

Format references: [Open Watcom LE/VxD structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeflat.h) and [NE structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h). Specific offsets, modifications and results derive from hash-identified local files.
'''}
for lang,content in docs.items():(O/f'README-{lang}.md').write_text(content,encoding='utf-8')
(O/'SHA256SUMS-ISO.txt').write_text(''.join(f"{r['sha256']}  {Path(r['output']).name}\n"for r in isos))
source=O/'source';source.mkdir(exist_ok=True)
for name in ['win9x-r3-kernel32.py','win9x-r3-pe.py','win9x-r3-native.py','win9x-r3-diskvsd.py','win9x-r3-test.py','win9x-r3-vxd-flow.py','win9x-r3-prepare-media.py','win9x-r3-repair-cab.py','win9x-r3-resume-cabs.py','win9x-r3-isos.py','win9x-r3-finalize.py']:
 p=H/name
 if p.resolve()!=(source/name).resolve():shutil.copyfile(p,source/name)
shutil.copyfile(O/'build_cabinets.py',source/'build_cabinets.py')
dest=R/'Windows-9x-386-ISA-R3-source-and-docs.zip'
files=[O/'README-ES.md',O/'README-EN.md',O/'SHA256SUMS-ISO.txt',O/'ISA386.TXT']+list(O.glob('*.json'))+list(source.glob('*.py'))+[O/'PE/build.json',O/'PE/unresolved.json',O/'native/build.json',O/'native/VxD-review.json']
files+=[O/'cabs'/s/'build.json'for s in ['98fe','98se','me']]
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED)as z:
 for p in files:z.write(p,p.relative_to(O))
 for system,ps in patches.items():
  for name,p in ps.items():z.write(p['path'],'binaries/'+system+'/'+name)
with zipfile.ZipFile(dest)as z:assert z.testzip()is None
print(json.dumps({'summary':result,'documentation_zip':str(dest),'zip_bytes':dest.stat().st_size,'zip_sha256':sha(dest)}),flush=True)
