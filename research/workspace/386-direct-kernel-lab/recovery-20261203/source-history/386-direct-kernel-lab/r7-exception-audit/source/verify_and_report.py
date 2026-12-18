from bswap_checkpoints import *
import platform,statistics
def load(name):return json.loads((OUT/name).read_text())
boolean=load('boolean-summary.json');bswap=load('bswap-summary.json');machine=load('machine/boolean-checkpoint-proofs.json');debug=load('machine/boolean-debug-replays.json');bs_machine=load('machine/bswap-fault-replays.json');exact=load('exact-size-sites.json');movzx=load('movzx-summary.json');mov_machine=load('machine/movzx-boundary-tests.json');lemmas=load('movzx-pointwise-lemmas.json')
assert boolean['counts']['alternatives']==171703 and bswap['counts']['pairs']==697
assert bs_machine['counts']['counterexample_reproduced']==bswap['counts']['counterexample_at_intermediate_exception']
assert exact['site_count']==6 and not mov_machine['failures']and lemmas['site_references']==movzx['counts']['candidate_windows']
expected={}
def references(value):
 if isinstance(value,dict):
  if 'query_sha256'in value:
   result=value.get('defined_state_query',value.get('result'))
   if result in['sat','unsat']:
    h=value['query_sha256'];assert h not in expected or expected[h]==result;expected[h]=result
  for v in value.values():references(v)
 elif isinstance(value,list):
  for v in value:references(v)
for directory in['bswap','movzx-boundaries']:
 for path in(OUT/directory).glob('*.json'):references(json.loads(path.read_text()))
for name in['machine/boolean-checkpoint-proofs.json','exact-size-sites.json','movzx-pointwise-lemmas.json']:references(load(name))
checked=[]
for h,result in expected.items():
 p=OUT/'proofs'/(h+'.smt2');query=p.read_text();assert hashlib.sha256(query.encode()).hexdigest()==h;solver=z3.Solver();solver.set(timeout=10000);solver.from_string(query);observed=str(solver.check());assert observed==result,(h,result,observed);checked.append({'sha256':h,'expected':result,'rechecked':observed})
(OUT/'proof-verification.json').write_text(json.dumps({'referenced_queries':len(checked),'counts':dict(collections.Counter(r['rechecked']for r in checked)),'queries':checked,'failures':[],'solver':z3.get_full_version()},indent=2));print('Referenced SMT queries rechecked:',len(checked),flush=True)
# Source inventory totals and actual retirement boundary counts are separate.
fewer=0
for shape in debug['shapes']:
 old=list(reader.details[shape['mode']].disasm(bytes.fromhex(shape['old']),0));new=list(reader.details[shape['mode']].disasm(bytes.fromhex(shape['new']),0));assert len(new)<len(old);fewer+=1
timings=[]
for cpu in['386','dx2','dx4','am5x86']:
 r=load('movzx-timing/'+cpu+'/results.json');assert not r['host_window_visible'];timings.append({'cpu':cpu,'old_PIT_median':r['old_median'],'new_PIT_median':r['new_median'],'harness_time_reduction_percent':100*(1-r['new_median']/r['old_median']),'derived_interpreter_cycles_saved_per_call':(r['old_median']-r['new_median'])*r['info']['cpu_hz']/1193182/r['iterations'],'executable_sha256':r['binary_sha256']})
expected_iso={
 'Windows 98 FE - 386 ISA R6e experimental.iso':'6f0df62cde3bde0ad134bb4248d5696dae7861a466736fbbc11eaf2c23eeded1',
 'Windows 98 SE - 386 ISA R6e experimental.iso':'8aa173fea20f572198c4a3fbec4f28cfe8abd12f8aee724b7653821349c1a52d',
 'Windows Me - 386 ISA R6e experimental.iso':'d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a'}
iso=[]
for name,h in expected_iso.items():
 p=R/name
 with p.open('rb')as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
 assert actual==h,name;iso.append({'name':name,'sha256':actual,'unchanged':True})
(OUT/'unchanged-ISO-verification.json').write_text(json.dumps(iso,indent=2));(OUT/'movzx-timing-summary.json').write_text(json.dumps(timings,indent=2))
summary={'date_client':'2026-12-03','purpose':'Additional exception-equivalence audit, not a new Windows patch release','boolean_alternatives':boolean['counts']['alternatives'],'conditional_synchronous_boolean_alternatives':boolean['counts']['conditional_synchronous_state_gate_passed'],'conditional_strong_boundary_alternatives':boolean['counts']['conditional_gate_with_strong_boundary'],'BSWAP_pair_windows':bswap['counts']['pairs'],'BSWAP_endpoint_cancellation_counterexamples':bswap['counts']['counterexample_at_intermediate_exception'],'BSWAP_boundary_confirmed_counterexamples':bswap['counts']['confirmed_boundary_counterexamples'],'old_boolean_shapes_with_fewer_retirements':fewer,'old_boolean_first_TF_counterexamples':debug['counts']['first_debug_trap_state_differs'],'same_boundary_MOVZX_candidates':movzx['counts']['candidate_windows'],'MOVZX_strong_boundaries':movzx['counts']['strong_boundaries'],'MOVZX_machine_tests':mov_machine['counts'],'new_OS_binaries_or_ISO_modified':0,'new_Windows_boot_tests':0,'windows_visible_during_tests':False,'timing':timings,'Python':platform.python_version(),'z3':z3.get_full_version(),'capstone':capstone.__version__}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
attempts=[{'issue':'Duplicate PE section names','resolution':'MacroMix has two sections named MacroMix. Source selection uses name, RVA range and exact bytes, rather than a dict keyed only by section name. Initial assertion stopped the pass; it resumed after correction.'},{'issue':'First checkpoint sample included weak linear-decoding candidates','resolution':'Retained as machine/boolean-checkpoint-proofs-preliminary-linear.json; final independent sample requires a strong boundary, no known interior direct target and no fixup overlap.'},{'issue':'Premature instruction-page fetch by the Unicorn translator','resolution':'Fetch fixtures execute the first instruction in isolation with an unexecuted temporary guard page, then unmap it and inject the next architectural fetch fault. This is explicitly a controlled injection.'},{'issue':'Conservative flag masks and incomplete flat-mode fault fixtures','resolution':'135 final negative forms retain undefined/conservative-flag uncertainty, 21 SAT cases did not fault at the expected source instruction in the fixture, and one prefix remains unsupported. These are not counted as reproduced machine counterexamples.'},{'issue':'Initial BSWAP register model omitted shifts and bit operations','resolution':'Added immediate shifts and bit transforms. Final pass produces 628 SMT counterexamples, all reproduced in the flat 32-bit operand-memory fixture; 11 other prefixes remain unmodeled.'}]
(OUT/'audit-notes-and-attempts.json').write_text(json.dumps(attempts,indent=2))
tables={lang:'\n'.join('| '+r['cpu']+' | '+str(r['old_PIT_median'])+' | '+str(r['new_PIT_median'])+' | '+f"{r['harness_time_reduction_percent']:.3f}%"+' |'for r in timings)for lang in['EN','ES']}
es=f'''# Windows 98 FE, 98 SE y Me — auditoría adicional de excepciones R7

Fecha del cliente: 3 de diciembre de 2026. Esta es una auditoría; no modifica las ISO ni los binarios R6e. Se conservan las revisiones anteriores. Todas las pruebas se ejecutaron sin ventanas visibles.

## Resultado de las fusiones BSWAP

Se revisaron las 697 ventanas solapadas anteriores. Para la propuesta concreta de quitar los dos BSWAP de los extremos, Z3 encontró **628 contraejemplos** en el primer punto de excepción intermedio. Los 628 se reprodujeron con los bytes originales en Unicorn, en una referencia plana de 32 bits. **295** tienen evidencia previa del límite de instrucción; las demás coincidencias también pueden ser datos. No son 628 sitios de ejecución real confirmados.

La comparación comprueba el mismo EIP de la instrucción que falla, registros completos y banderas definidas. Incluye diferencias que ya son visibles antes de completar un acceso a memoria. No demuestra que toda posible fusión sea imposible: rechaza esa cancelación particular. Quedan 11 prefijos fuera del modelo simbólico, 50 pares de registros diferentes que no representan cancelación, cinco BSWAP de 16 bits con resultado indefinido, una cancelación con resultado normal diferente y dos equivalencias de resultado definido sin fallo de operando. Estas dos últimas son coincidencias sin frontera confirmada y con reubicaciones; no están aprobadas.

El clasificador ahora incluye instrucciones desconocidas, MMX/x87 y operaciones incompatibles. La semántica BSWAP nativa es una referencia del 486; un 386 requiere el auxiliar anterior. No se certifican retrospectivamente todos los fallos internos de ese auxiliar. Las regresiones sintéticas adicionales muestran dos diferencias ante fallos de búsqueda de código y 18 al compartir PUSHFD/POPFD a través de un acceso que falla: cambia ESP y puede cambiar EFLAGS.

## Simplificaciones booleanas anteriores

Se comprobaron los bytes originales de **171.703 alternativas** en 3.428 hashes con candidatos. Se reutilizan las demostraciones anteriores de datos y se añade una pasada conservadora de banderas hasta su observación, sobrescritura definida o posible excepción. **31.225** superan esta comprobación local condicionada; **701** tienen evidencia de frontera. Los recuentos incluyen alternativas y ventanas solapadas y no son sustituciones aprobadas ni ahorros acumulables.

Hay 69.056 alternativas con un posible fallo antes de igualar las banderas, 56.323 con observación de banderas antes de igualarlas, 4.933 con flujo de control sin resolver, 9.937 con continuación acotada sin resolver y 229 con un límite de página relativo antes de poder completar la prueba. Una bandera indefinida no se considera igual porque ambos caminos la dejen indefinida; requiere una sobrescritura definida, salvo cuando se conserva exactamente el mismo productor y el valor posterior, como en MOVZX.

La muestra independiente final exige frontera fuerte, ausencia de destino directo interior conocido y ausencia de reubicaciones. Z3 y **3.060 comparaciones** de fallos inyectados validaron 170 formas positivas. De 180 formas negativas, 23 reprodujeron una diferencia en el siguiente fallo real del código, 135 siguen conservadoras o dependen de banderas indefinidas, 21 no provocaron el fallo esperado en la configuración de prueba y una queda fuera del modelo. Los informes conservan estas limitaciones, sin convertirlas en aprobaciones o fallos de Windows.

Se probaron 27.367 formas binarias anteriores con TF activo: 16.247 difieren ya en el primer contexto de paso a paso; 9.350 coinciden inicialmente pero no están demostradas en los límites posteriores; 1.770 eliminan las instrucciones del caso identidad. Todas reducen el número de instrucciones retiradas. Las seis alternativas de tamaño exacto también pasaron 108 comparaciones de un fallo posterior con el mismo EIP, pero fallan la comparación de la primera parada de depuración. VDD además tiene un salto conocido al interior. NVDISP.DRV de Me, segmento 1, 0x41BD, es el único de esos seis con frontera fuerte: `83 e0 0f 83 e0 0f` → `81 e0 0f 00 00 00`, seguido del CMP original. Conserva seis bytes, pero pasa de dos paradas a una; no se integra.

## Alternativa MOVZX con los mismos límites

La técnica sugerida desde NT 4 sí encuentra casos aquí. La búsqueda acotada recorre los 5.498 hashes originales y encuentra **1.372 coincidencias**, de las que **siete** tienen frontera fuerte. Busca XOR/SUB de un registro completo a cero seguido inmediatamente de MOV de 16 bits entre registros en código USE32. Cambia solo `66 8b/89 ...` por `0f b7 ...`, tres bytes por tres bytes. Mantiene la instrucción de puesta a cero y cualquier tercera instrucción sin cambiar sus direcciones.

Por ejemplo: `XOR EDX,EDX; MOV DX,CX; AND EDX,0xf` puede usar `XOR EDX,EDX; MOVZX EDX,CX; AND EDX,0xf`. El registro superior ya es cero. MOV y MOVZX conservan las banderas producidas por el mismo XOR, incluido su valor real de AF, y tienen los mismos límites de instrucción. Los efectos automáticos comunes de RF y de entrada a la excepción también son iguales.

Las 44 formas distintas pasaron **792 comparaciones de trazas TF completas**, **792 de fallos posteriores**, **88 de fallos de búsqueda de código** y **126 usando la siguiente instrucción real de los siete sitios con frontera fuerte**. Las 44 demostraciones por instrucción son UNSAT bajo la condición de mitad superior cero; sin esa condición, las 44 consultas son SAT. Es necesaria la condición: contar instrucciones y conservar direcciones, por sí solo, no basta.

Los siete sitios están en SIBBRI.386, DIDD.386, DIMAINT.386, ATI_DRAA.DRV, dos lugares de VREDIR.VXD y ET6000.DRV. Los casos compartidos por FE/SE/Me se detallan en movzx-boundaries. Siguen pendientes todas las entradas indirectas/compartidas y la selección al cargar el módulo para preservar el camino nativo del 486. La prueba admite lectura y reanudación transparente del depurador; no modificaciones arbitrarias del contexto guardado que invaliden la condición de registro superior cero.

## Rendimiento de la calibración MOVZX

Se midió por separado la forma de tres instrucciones y mismos tamaños: `31 db 66 89 d3 83 e3 0f` frente a `31 db 0f b7 da 83 e3 0f`. PIT a 1.193.182 Hz, 1.000 llamadas por muestra, 16 muestras de cada forma, intérprete de 86Box, RAM ordinaria, paginación desactivada e IRQ enmascaradas. La llamada, RET y bucle son comunes. No es una medición dentro de Windows ni una prueba de un controlador gráfico instalado.

| CPU | Mediana PIT original | Mediana PIT MOVZX | Reducción del tiempo del ensayo |
|---|---:|---:|---:|
{tables['ES']}

La diferencia del Am386 equivale aproximadamente a 0,989 ciclos del intérprete por llamada, incluyendo la cuantización del PIT. Intel documenta MOV registro-registro con dos ciclos y MOVZX registro con tres bajo sus condiciones de tabla. Esa comparación de ejecución no incluye una garantía genérica de ahorro por quitar 66; el resultado del intérprete se informa por separado. No se afirma un ahorro de hardware Intel ni una aceleración global de Windows.

## Condiciones, reproducción y conservación

La comprobación de páginas usa RVA/desplazamientos del archivo. No se obtuvo la base lineal cargada de los segmentos NE/LE: debe demostrarse la alineación o comprobar las páginas lineales presentes y el límite de CS en el invitado. Una igualdad al final del bloque no resuelve un fallo de búsqueda anterior. Los ensayos de fallos de búsqueda retiran primero la instrucción anterior con una página auxiliar no ejecutada, la desmapean e inyectan el fallo en el límite siguiente para evitar anticipación del traductor de Unicorn.

Unicorn captura el estado previo al manejador mediante hooks de TF o memoria inválida. No entrega aquí una IDT completa, CR2/código de error ni todos los fallos #GP/#SS reales. Los puntos potenciales de memoria, pila, segmentos y privilegios son barreras conservadoras. El ensayo de pasos TF no certifica la llegada de NMI a una hora física determinada. No se ejecutó una nueva instalación o arranque de Windows en esta auditoría.

summary.json resume los resultados; proof-verification.json vuelve a resolver todas las consultas SMT referenciadas. source contiene los programas, machine las pruebas, boolean y bswap las decisiones por módulo y movzx-boundaries las propuestas con los mismos límites. Para reproducir se necesitan el árbol R6 y sus dependencias conservadas, Capstone/Unicorn y Z3 locales; el ZIP no es una distribución autónoma de Windows. unchanged-ISO-verification.json vuelve a comprobar los tres hashes R6e. No se modificaron los originales ni el trabajo de NT 4.

Referencias primarias: [manual Intel 80386, capítulos 9, 12 y 17 e instrucciones MOV/MOVZX](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [condiciones de depuración](https://www.scs.stanford.edu/nyu/04fa/lab/i386/s12_03.htm), [vectores de bits Z3](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/). audit-notes-and-attempts.json conserva las correcciones del procedimiento y distingue pruebas preliminares de finales.
'''
(OUT/'README-ES.md').write_text(es,encoding='utf-8')
en=f'''# Windows 98 FE / SE / Me — R7 exception-equivalence audit

Client date: December 3, 2026. This is an audit, not a new patch release. No R6e OS binary or ISO was changed. Previous versions remain intact; tests ran without visible windows.

## BSWAP pairs

All 697 earlier overlapping pair windows were reviewed. Deleting the endpoint BSWAPs has **628 SMT counterexamples** at the first intervening exception checkpoint, all reproduced using actual x86 bytes in the flat 32-bit Unicorn fixture. **295** have earlier instruction-boundary evidence. Raw matches may be data; these are not 628 confirmed executed sites. Identical fault EIP is insufficient when registers or defined flags differ.

This rejects the specific endpoint-cancellation proposal, not every conceivable fusion. Eleven prefixes remain unsupported; 50 pairs use different endpoint registers, five use undefined 16-bit BSWAP, one changes the normal result and two have equal defined normal state without an operand fault. Those two have unconfirmed boundaries and fixups and are not approved. Unknown/MMX/x87 operations are now conservative checkpoints. Native BSWAP is a 486 semantic reference; the prior 386 helper's complete fault behavior is not retrospectively certified. Two synthetic fetch regressions and 18 shared-PUSHFD stack regressions demonstrate further observable differences.

## Existing Boolean proposals

Original bytes were checked for **171,703 alternatives** in 3,428 source hashes with candidates. Prior data-equivalence certificates are reused; the new gate follows conservative changed/undefined flags until a defined overwrite, observer, control transfer or possible exception. **31,225** pass a conditional local synchronous-state gate, including **701** with strong boundary evidence. These overlapping alternatives are not approved patches or additive byte savings.

The remaining categories are 69,056 potential faults before the flag join, 56,323 flag observations, 4,933 unresolved control transfers, 9,937 bounded unresolved tails and 229 relative-page boundaries. Undefined status bits are not assumed equal merely because both producers leave them undefined.

The final independent sample requires strong boundaries, no known interior direct entry and no fixup overlap. Z3 plus **3,060 injected-fault comparisons** validated 170 positive shapes. Among 180 negative shapes, 23 reproduced a difference at the real next source fault, 135 retain undefined/conservative flag uncertainty, 21 did not fault at the expected instruction in this fixture and one prefix remains unmodeled. Preliminary weak-boundary results are retained separately.

All 27,367 prior binary shapes retire fewer instructions. Actual TF execution differs at the first event for 16,247; 9,350 match initially but later boundaries remain unproved; 1,770 remove the identity's instructions. All six exact-size proposals passed 108 physical equal-length post-join fault comparisons but change the first debug stop. VDD additionally has a known interior entry. Me NVDISP.DRV segment 1 at 0x41BD is the sole strong-boundary exact-size case: `83 e0 0f 83 e0 0f` → `81 e0 0f 00 00 00`, retaining the following CMP. Six bytes are preserved, but two retirement points become one, so it is not integrated.

## Same-boundary MOVZX alternative

The NT4-inspired technique finds **1,372 raw windows across 5,498 source hashes**, including **seven strong-boundary sites**. An unchanged full-register XOR/SUB-zero immediately precedes a three-byte USE32 operand-size-prefixed register MOV. Replacing only that MOV with three-byte MOVZX preserves every instruction start/end and any third instruction.

Example: `XOR EDX,EDX; MOV DX,CX; AND EDX,0xf` becomes `XOR EDX,EDX; MOVZX EDX,CX; AND EDX,0xf`. The upper destination half is already zero. Both MOV operations preserve the flags from the identical zeroing instruction, including its actual undefined AF value; common automatic RF and exception-entry behavior is unchanged. The 44 pointwise lemmas are UNSAT under the upper-zero invariant and SAT without it. Equal counts and addresses alone are not a proof.

All 44 encoding shapes passed **792 full TF-trace comparisons**, **792 post-window fault comparisons**, **88 instruction-fetch fault comparisons**, and **126 comparisons using the real next instruction of the seven strong-boundary sites**. These are SIBBRI.386, DIDD.386, DIMAINT.386, ATI_DRAA.DRV, two VREDIR.VXD sites and ET6000.DRV. Shared system aliases and addresses are recorded per module. Complete indirect/shared entries and load-time CPU selection remain pending. Transparent debug/fault resume is covered locally; arbitrary debugger/handler register edits can invalidate the invariant.

## Independent timing calibration

Measured three-instruction bytes: `31 db 66 89 d3 83 e3 0f` versus `31 db 0f b7 da 83 e3 0f`. PIT frequency 1,193,182 Hz; 1,000 calls/sample, 16 samples/variant, 86Box interpreter, ordinary RAM, paging disabled, IRQs masked and identical call/RET/loop overhead. This is not a Windows or installed graphics-driver benchmark.

| CPU | Original PIT median | MOVZX PIT median | Harness time reduction |
|---|---:|---:|---:|
{tables['EN']}

The Am386 difference corresponds to approximately 0.989 interpreter cycles per call with PIT quantization. Intel documents two execution clocks for register MOV and three for register MOVZX under its table assumptions. This does not itself establish a generic saving from removing 66; interpreter timing is reported separately. No Intel-hardware or whole-Windows speedup is claimed.

## Scope and reproduction

The page gate uses source RVAs/segment offsets, not observed loaded NE/LE linear bases. Loaded alignment or actual linear-page residency and CS limits must be verified separately. Fetch regressions retire the prior instruction using an unexecuted temporary translator guard page, then unmap it and inject the next architectural fetch fault. This avoids premature Unicorn translation fetch.

Unicorn hooks record pre-handler state, not complete real IDT/CR2/error-code or all #GP/#SS delivery. Memory, stack, segment and privilege operations are conservative barriers. TF matching does not certify NMI arrival at identical physical times. No new Windows boot or installation was performed. The 386 baseline helper is not fully recertified.

summary.json contains totals; proof-verification.json re-solves every referenced SMT query. source, machine, boolean, bswap and movzx-boundaries contain scripts, tests and per-module decisions. Reproduction requires the retained R6 source tree, originals and local Python Capstone/Unicorn/Z3 dependencies; the archive is not a standalone Windows distribution. unchanged-ISO-verification.json rechecks the three R6e media hashes. NT4 work was read only. audit-notes-and-attempts.json records corrected procedures and preliminary samples.

Primary references: [Intel 80386 manual, exceptions/debugging/encoding and MOV/MOVZX](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [debug exception conditions](https://www.scs.stanford.edu/nyu/04fa/lab/i386/s12_03.htm), [Z3 bit-vectors](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/).
'''
(OUT/'README-EN.md').write_text(en,encoding='utf-8');print(json.dumps(summary),flush=True)
