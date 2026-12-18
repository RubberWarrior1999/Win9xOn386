from pathlib import Path
import collections, importlib.util, json, shutil, struct, zipfile

R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab';V=R/'386-cpuid-dispatch-v2'
build_source=Path(__file__).with_name('win9x-direct-atomics-lab.py')
if not build_source.exists():build_source=Path(__file__).with_name('build-lab.py')
spec=importlib.util.spec_from_file_location('lab',build_source)
lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)
report=json.loads((O/'build-report.json').read_text())

# Normal interrupt model: a context-preserving handler adds 7 to the same
# ordinary RAM counter. Requests made with IF=0 remain pending until IF=1.
# This models allowed instruction boundaries, not hardware IRQ delivery.
def with_irq(code,old,delta,flags,phase):
    at=0x100000;stop=0x110000;u=lab.engine(code,at,stop)
    requested=False;delivered=False;after_lock=False
    def hook(uc,address,size,_):
        nonlocal requested,delivered,after_lock
        op=bytes(uc.mem_read(address,size))
        if (phase=='before' and address==at) or (phase=='after' and after_lock):requested=True
        if requested and not delivered and uc.reg_read(lab.UC_X86_REG_EFLAGS)&0x200:
            p=uc.reg_read(lab.UC_X86_REG_ECX)
            value=struct.unpack('<I',uc.mem_read(p,4))[0]
            uc.mem_write(p,struct.pack('<I',(value+7)&0xffffffff));delivered=True
        if op.startswith(b'\xf0'):after_lock=True
    u.hook_add(lab.UC_HOOK_CODE,hook)
    result=lab.execute(u,at,stop,old,delta,delta,flags)
    assert requested
    assert delivered==bool(flags&0x200)
    return result,delivered

blocks=[('TCPIP dead EAX','f00fc101b8f72b0000','f00101b8f72b0000')]
for h in report['tests']['semantic']['helpers']:blocks.append((h['name'],h['native_hex'],h['replacement_hex']))
interrupt_tests=0
for name,native,replacement in blocks:
    a=bytes.fromhex(native);b=bytes.fromhex(replacement)
    if name.startswith('TCPIP'):
        a+=lab.jump(0x100000+len(a),0x110000);b+=lab.jump(0x100000+len(b),0x110000)
    for old in [0,1,0xf,0x10,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]:
        for delta in [0,1,0xffffffff]:
            for flags in [0x2,0x202]:
                for phase in ['before','after']:
                    x=with_irq(a,old,delta,flags,phase);y=with_irq(b,old,delta,flags,phase)
                    assert x==y,(name,old,delta,flags,phase,x,y)
                    interrupt_tests+=1
irq={'comparisons':interrupt_tests,'handler':'adds 7 to the same RAM counter and preserves registers/flags',
     'requested_phases':['before operation','after locked memory update'],
     'IF_0_requests_remain_pending':True,'IF_1_delayed_requests_deliver_after_restore':True,
     'limitations':'Instruction-boundary interleaving model in Unicorn. No real IRQ, NMI, DMA, SMP or page-fault test.'}
(O/'interrupt-model-tests.json').write_text(json.dumps(irq,indent=2))

# Verify preservation against the recorded v2 hashes, rather than relying only
# on the patch script's intentionally narrow write ranges.
unchanged=[]
for manifest in ['PE-build.json','NE-build.json','VMM-build.json']:
    for row in json.loads((V/manifest).read_text()):
        p=Path(row['output']);actual=lab.sha(p.read_bytes())
        assert actual==row['output_sha256'],str(p)
        unchanged.append({'file':str(p),'sha256':actual})
for row in json.loads((V/'media-VMM-build.json').read_text()):
    p=Path(row['path']);actual=lab.sha(p.read_bytes());assert actual==row['sha256']
    unchanged.append({'file':str(p),'sha256':actual})
report['tests']['interrupt_model']=irq
report['total_comparisons']=report['tests']['semantic']['total_comparisons']+report['tests']['artifacts']['comparisons']+interrupt_tests
report['preserved_v2_files_verified']=len(unchanged)
report['selector_policy']='386: fallback; 486 and newer: original instructions; no-CPUID 486 is distinguished from 386 with EFLAGS.AC.'
(O/'preserved-v2-inputs.json').write_text(json.dumps(unchanged,indent=2))
(O/'build-report.json').write_text(json.dumps(report,indent=2))

tcp,nt=report['binaries']
docs={
'ES':f'''# Experimento de instrucciones compatibles con 80386 en Windows 9x

Fecha: 2026-12-02. Estado: binarios experimentales; falta validar el arranque de Windows en 86Box. Esta carpeta contiene dos copias nuevas para Me. Las ISO, discos y archivos de la version v2 se conservan; se verificaron {len(unchanged)} archivos de entrada contra sus hashes registrados.

## Selector conservado

El 386 usa el fallback. El 486 y posteriores conservan las instrucciones originales BSWAP, XADD y CMPXCHG de cada sitio seleccionado. La deteccion intenta CPUID solo cuando puede hacerlo; sin una firma util usa EFLAGS.AC para distinguir 386 de 486. Un 486 sin CPUID toma la ruta nativa. No se eliminaron las instrucciones originales del archivo: siguen disponibles para esa ruta.

Los bytes de todos los selectores y bloques nativos de los dos archivos modificados coinciden con v2. Se ejecutaron tambien las rutas reales de los cuatro sitios modificados, modelando 386, 486 sin CPUID, 486 con CPUID y Pentium.

## XADD cuyo resultado anterior no se usa

Se revisaron los nueve sitios LOCK XADD ya parcheados de TCPIP.SYS de Me. Siete utilizan el valor anterior de EAX, AX o AH. Uno llega a una llamada a ExfInterlockedAddUlong antes de una sobrescritura demostrada; se conserva hasta comprobar el contrato/cuerpo del destino. Uno permite la sustitucion directa: RVA 0xF787.

```asm
; Original, ruta del 486 o superior: se conserva
lock xadd dword ptr [ecx],eax
mov eax,0x2bf7

; Fallback experimental del 386
lock add dword ptr [ecx],eax
mov eax,0x2bf7
```

MOV descarta inmediatamente todo el valor anterior de EAX. Ambas sumas actualizan la misma memoria y las mismas banderas aritmeticas. El bloque nuevo no necesita CLI. Se sustituyo el stub existente en RVA 0x37017: pasa de 46 a 13 bytes utiles, con NOP en el espacio restante. Se conservan las reubicaciones y se recalcula el checksum PE. El diff cambia 48 bytes contando el checksum y el relleno; esto no equivale a 48 instrucciones.

## Auxiliares de NTKERN de Me

Se prepararon tres variantes adicionales del fallback, para incremento, decremento y suma con devolucion del valor anterior. Estos tres casos SI necesitan devolver un valor. Por ello no basta una sustitucion aislada por LOCK ADD: la lectura y el calculo del valor devuelto se protegen con CLI en un sistema de una sola CPU. Se restaura el IF de entrada, incluido IF=0; no se ejecuta STI incondicionalmente.

```asm
; Incremento: dentro del bloque que preserva IF y EDX
mov eax,[ecx]
add eax,1
lock inc dword ptr [ecx]

; Decremento: dentro del mismo tipo de bloque
mov eax,[ecx]
add eax,-1
lock dec dword ptr [ecx]

; ExchangeAdd: EDX contiene el sumando y se devuelve el valor anterior en EAX
mov eax,[ecx]
lock add dword ptr [ecx],edx
```

El ADD sobre EAX prepara CF para que coincida con el XADD original; INC/DEC conservan ese CF y producen las restantes banderas. La restauracion combina las banderas del resultado con el IF de entrada. En decremento, sustituir todo por ADD [mem],-1 y leer la memoria produce una diferencia real de AF; el test incluye ese contraejemplo. LOCK no protege por si solo la lectura separada que calcula el valor devuelto: la exclusion de interrupciones normales es necesaria en estas variantes.

Se uso el NTKERN.VXD de distribucion correspondiente a la ISO, no un VMM32 instalado de otra composicion. Los tres stubs se agregaron al espacio libre ya asignado del objeto 1: 64896 a 65012 bytes, dentro de sus 65536 bytes existentes. Sus entradas antiguas saltan a los stubs nuevos. Los selectores, rutas nativas, otros objetos, tablas de paginas y fixups se conservan. Es una variante de compatibilidad; no hay mediciones que demuestren una mejora de velocidad para estos auxiliares con LOCK y CLI.

## Revision de FE, SE, CMPXCHG y BSWAP

Se guardo un inventario de candidatos del VMM y NTKERN de FE, SE y Me, a partir de objetos ejecutables USE32 con paginas presentes en el archivo. Es desensamblado lineal: no demuestra por si solo limites de funcion ni ejecucion y puede interpretar datos como instrucciones.

En los auxiliares examinados de FE y SE, XADD devuelve EAX y no cumple el criterio de resultado descartado. Los bucles CMPXCHG de intercambio revisados escriben EDX; no calculan simplemente valor anterior + constante. Los cinco sitios inline de Me comprueban un intercambio condicional y devuelven exito; no son incrementos atomicos. Los CMPXCHG8B encontrados requieren estudiar una operacion de 64 bits/estructura completa; una suma de 32 bits no la sustituye. No se justifico una conversion nueva de esos sitios a LOCK INC/DEC/ADD.

Se conservaron las secuencias BSWAP compatibles ya existentes en TCPIP.SYS: PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Mantienen las banderas y usan un trampolin porque no caben en los dos bytes de BSWAP. No se anadio otro manejador de excepciones. Las DLL de modo usuario se mantienen como estaban; KERNEL32.DLL es modo usuario y no recibe CLI.

## Validacion y alcance

- 13824 comparaciones de semantica entre bloques originales y sustitutos, con valores limite y aleatorios, ambos estados de IF, banderas, registros, memoria y accesos no alineados en el caso directo de TCPIP.
- 320 comparaciones leyendo los binarios nuevos y ejecutando sus entradas y selectores reales, con AC/ID y CPUID modelados.
- {interrupt_tests} comparaciones con un modelo de interrupcion normal que suma 7 al mismo contador, antes/despues de la actualizacion atomica y con IF habilitado/deshabilitado.
- Total: {report['total_comparisons']} comparaciones satisfactorias. Los detalles estan en los JSON y el codigo reproducible.

Unicorn se usa como comprobador de semantica, no como prueba de un procesador 386 real. Las pruebas de interrupcion son un modelo de intercalacion en limites de instrucciones. Falta probar el arranque, red y carga real de Windows en 86Box. No se probaron SMP, NMI, DMA, fallos de pagina ni desenrollado de excepciones. Estos resultados no hacen seguro usar CLI en modo usuario ni generalizar las sustituciones a cualquier CMPXCHG/XADD.

## Archivos y reproduccion

Las copias son `me/TCPIP.SYS` y `me/NTKERN.VXD`. No se instalaron en un invitado ni se integraron en las ISO. Sus hashes estan en build-report.json y SHA256SUMS.txt. La revision anterior v2 sigue siendo el medio disponible para instalar.

Desde PowerShell, usando el mismo espacio de trabajo y sus dependencias:

```powershell
python .\\build-lab.py --out C:\\Users\\user\\Downloads\\386-direct-kernel-lab
python .\\finish-lab.py
```

Los offsets pertenecen solo a los archivos identificados por los hashes de entrada. No aplicar a otra version por coincidencia de nombre. El primer script comprueba bytes y hashes antes de construir; el segundo agrega pruebas y documentacion. El ZIP se crea fuera de la carpeta de salida.

Referencia de arquitectura: [manuales de Intel, volumen 2 para ADD, XADD, INC, DEC, BSWAP y CMPXCHG; volumen 3 para privilegios e interrupciones](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). La clasificacion de sitios y los resultados de pruebas proceden de los archivos locales listados en los informes.
''',
'EN':f'''# 80386-compatible instruction experiment for Windows 9x

Date: 2026-12-02. Status: experimental binaries; a Windows boot in 86Box remains untested. This directory contains two new Me copies. Existing v2 ISOs, disks and release files are preserved; {len(unchanged)} input files were checked against their recorded hashes.

## CPU selector preserved

The 386 uses fallback code. The 486 and newer processors retain the original BSWAP, XADD and CMPXCHG instructions at each selected site. Detection attempts CPUID only when available; without a usable signature it uses EFLAGS.AC to distinguish the 386 from a 486. A 486 without CPUID takes the native path. Original instructions remain in the files for this path.

All selector and native-block bytes in the two modified binaries match v2. Actual entries and dispatchers at the four changed sites were also executed with modeled 386, no-CPUID 486, CPUID-capable 486 and Pentium profiles.

## XADD with a dead old-value result

The nine previously patched LOCK XADD sites in Me TCPIP.SYS were checked. Seven read the old EAX, AX or AH value. One reaches ExfInterlockedAddUlong before a proved overwrite; it remains unchanged pending callee ABI/body proof. One permits direct replacement: RVA 0xF787.

```asm
; Original, preserved for the 486 and newer
lock xadd dword ptr [ecx],eax
mov eax,0x2bf7

; Experimental 386 fallback
lock add dword ptr [ecx],eax
mov eax,0x2bf7
```

MOV immediately discards the entire old EAX value. Both additions update the same memory and arithmetic flags. The new block needs no CLI. The existing fallback at RVA 0x37017 was replaced: 46 bytes become 13 useful bytes with NOP padding. Relocations are preserved and the PE checksum is recalculated. The diff changes 48 bytes including padding and checksum; this is not a count of changed instructions.

## Me NTKERN helpers

Three additional fallback variants were prepared for increment, decrement and exchange-add. These cases DO return a value, so an isolated LOCK ADD replacement is insufficient. Reading memory and calculating the return value are protected with CLI on a single-CPU system. The incoming IF state is restored, including IF=0; there is no unconditional STI.

```asm
; Increment, inside a block preserving IF and EDX
mov eax,[ecx]
add eax,1
lock inc dword ptr [ecx]

; Decrement, inside the same type of block
mov eax,[ecx]
add eax,-1
lock dec dword ptr [ecx]

; ExchangeAdd: EDX is the addend; EAX returns the old value
mov eax,[ecx]
lock add dword ptr [ecx],edx
```

ADD on EAX prepares CF to match the original XADD; INC/DEC preserve that CF and produce the other arithmetic flags. Restoration merges result flags with incoming IF. For decrement, simply using ADD [mem],-1 followed by a load causes an actual AF difference; the tests include that counterexample. LOCK alone does not protect the separate read used to calculate the returned value: normal interrupt exclusion remains necessary for these variants.

The matching distribution NTKERN.VXD was used, rather than a differently composed installed VMM32. Three new stubs occupy already allocated spare bytes in object 1, increasing its size from 64896 to 65012 within its existing 65536-byte capacity. Previous fallback entries jump to the new stubs. Selectors, native paths, other objects, page tables and fixups are unchanged. This is a compatibility experiment; no performance improvement has been measured for these CLI-plus-LOCK helpers.

## FE, SE, CMPXCHG and BSWAP review

A candidate inventory covers VMM and NTKERN in FE, SE and Me, scanning file-backed executable USE32 objects. Linear disassembly alone does not prove function boundaries or execution and can decode data as instructions.

The examined FE/SE XADD helpers return EAX and do not meet the dead-return criterion. Reviewed CMPXCHG exchange loops write EDX rather than simply computing old value plus a constant. Five inline Me sites perform conditional exchange and report success; they are not atomic increments. CMPXCHG8B candidates require analysis of the whole 64-bit/structured update; a 32-bit addition cannot replace it. No additional conversion of these sites to LOCK INC/DEC/ADD was justified.

Existing compatible TCPIP.SYS BSWAP sequences are retained: PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. They preserve flags and use trampolines because they cannot fit the two-byte BSWAP slot. No new exception handler was added. User-mode DLLs remain unchanged; KERNEL32.DLL is user mode and receives no CLI.

## Validation and limits

- 13824 comparisons of original and replacement instruction semantics, covering edge/random values, both IF states, flags, registers, memory and unaligned memory in the direct TCPIP case.
- 320 comparisons executing actual entries and selectors from re-read output binaries, with AC/ID mutability and CPUID explicitly modeled.
- {interrupt_tests} comparisons with a normal-interrupt model adding 7 to the same counter before/after the atomic update with IF enabled/disabled.
- Total: {report['total_comparisons']} successful comparisons. JSON reports and reproducible source provide the details.

Unicorn checks instruction semantics; it is not a real 386 hardware test. The interrupt tests model interleavings at instruction boundaries. Windows boot, networking and real workload tests in 86Box remain outstanding. SMP, NMI, DMA, page faults and exception unwinding were not tested. These results do not permit CLI in user mode or arbitrary CMPXCHG/XADD substitutions.

## Files and reproduction

The copies are `me/TCPIP.SYS` and `me/NTKERN.VXD`. They have not been installed in a guest or integrated into an ISO. Hashes are recorded in build-report.json and SHA256SUMS.txt. Existing v2 remains the available installation media.

From PowerShell in the same workspace with its existing dependencies:

```powershell
python .\\build-lab.py --out C:\\Users\\user\\Downloads\\386-direct-kernel-lab
python .\\finish-lab.py
```

Offsets apply only to the input hashes in the reports. A matching filename is insufficient. The first script verifies input bytes and hashes before building; the second adds tests and documentation. The ZIP is created outside the output directory.

Architecture reference: [Intel manuals, volume 2 for ADD, XADD, INC, DEC, BSWAP and CMPXCHG; volume 3 for privilege and interrupts](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Site classifications and test results derive from the local files identified in the reports.
'''}
for lang,content in docs.items():(O/f'README-{lang}.md').write_text(content,encoding='utf-8')

source=build_source
if source.resolve()!=O/'build-lab.py':shutil.copyfile(source,O/'build-lab.py')
finish=Path(__file__)
if finish.resolve()!=O/'finish-lab.py':shutil.copyfile(finish,O/'finish-lab.py')
files=[p for p in O.rglob('*')if p.is_file()and p.name!='SHA256SUMS.txt'and '__pycache__'not in p.parts]
(O/'SHA256SUMS.txt').write_text('\n'.join(f'{lab.sha(p.read_bytes())}  {p.relative_to(O).as_posix()}'for p in sorted(files))+'\n')
dest=R/'Windows-9x-386-direct-atomics-experimental.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED)as z:
    for p in O.rglob('*'):
        if p.is_file()and '__pycache__'not in p.parts:z.write(p,p.relative_to(O))
with zipfile.ZipFile(dest)as z:assert z.testzip()is None
print(json.dumps({'comparisons':report['total_comparisons'],'preserved_v2_files_verified':len(unchanged),'zip':str(dest),'zip_sha256':lab.sha(dest.read_bytes()),'bytes':dest.stat().st_size}),flush=True)
