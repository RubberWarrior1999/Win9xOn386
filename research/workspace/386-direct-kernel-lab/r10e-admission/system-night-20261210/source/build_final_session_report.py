"""Closeout report from immutable evidence; no new benchmarks or integration."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from effective_session import get_session
session=get_session();now=datetime.datetime.now(datetime.timezone.utc)
assert now>=datetime.datetime.fromisoformat(session['closing_window_UTC'])
def read(name):return json.loads((N/name).read_text())
integrity=read(sys.argv[1]);storage=read(sys.argv[2]);assert integrity['passed']
component_path=sorted(N.glob('component-PIT-analysis-snapshot-[0-9][0-9].json'))[-1]
component=read(component_path.name);flags=read('FLAGS-PIT-analysis-snapshot-02.json')
inventory=read('consolidated-contract-inventory.json')
state=read('component-PIT-recovery-state.json')
assert state['kind'] in ['queue_finished','queue_closed_budget']
assert not any(x['integration_approved'] for x in inventory['catalogue']+inventory['families'])
profile_count=len(component['profiles']);samples=sum(x['raw_samples'] for x in component['profiles'])
next_checkpoint=len(list((N/'checkpoints').glob('checkpoint-[0-9][0-9][0-9].json')))+1
manifest=dict(UTC=now.isoformat(),effective_session=session,coordinator_closed_state=state,
 protected_verification=sys.argv[1],storage_report=sys.argv[2],component_snapshot=component_path.name,
 native_component_profiles=profile_count,native_component_samples=samples,FLAGS_profiles=5,FLAGS_samples=1200,
 new_binary_admissions=0,applied_bytes_recovered=0,applied_trampolines_removed=0,Windows_dynamic_frequencies=None,
 Windows_integrated_speedup=None,new_Windows_boot_or_stability_campaign=False,
 ISO_or_Windows_disks_written=False,planned_final_checkpoint=f'checkpoints/checkpoint-{next_checkpoint:03d}.json',
 qualification='The authorized elapsed window includes an interruption of unknown cause documented in INTERRUPTIONS.md; it is not13hours of continuous CPU execution.')
sources=['consolidated-contract-inventory.json','FLAGS-PIT-analysis-snapshot-02.json',component_path.name,
 'CPU-guard-symbolic-stack-and-dispatch-proof.json','Me-ISO-public-Interlocked-CAS-NEQ-controls.json',
 'NIC4360-lifetime-order-controls.json','NIC4360-retriable-write-fault-controls-r2.json',
 'VMM-PageCommit-mask-variant-controls.json','VMM-PageCommit-actual-PageLock-controls.json',
 'VMM-PageLock-frame-projection-proof.json','VMM-PageLock-composed-lock-fields-proof.json',
 'Me11-PageLock-witness-identity.json',sys.argv[1],sys.argv[2]]
manifest['evidence']=[dict(path=x,SHA256=hashlib.sha256((N/x).read_bytes()).hexdigest()) for x in sources]
free_initial=storage['initial']['SSD_free_bytes']/1e9;free_final=storage['final']['SSD_free_bytes']/1e9
growth=storage['net_R10e_growth_during_this_session_bytes']/1e9
cumulative=storage['cumulative_R10e_growth_bytes']/1e9
peak=storage['maximum_sampled_R10e_allocated_bytes']/1e9
minimum=storage['minimum_sampled_SSD_free_bytes']/1e9
ft='|CPU|Caso|Ahorro de ciclos del modelo|\n|---|---|---:|\n'
for row in flags['ledger']:
 if row['unroll']==16:
  ft+=f"|{row['cpu']}|{row['case']}|{row['old_minus_new_model_cycles']:.4f}|\n"
ct='|Banco|CPU|Caso|Ahorro de ciclos del modelo|\n|---|---|---|---:|\n'
for row in component['ledger']:
 if row['unroll']==16 and not row['A_A_control']:
  ct+=f"|{row['bank']}|{row['cpu']}|{row['case']}|{row['old_minus_new_model_cycles']:.4f}|\n"
es=f'''# Sesión integral Windows9x/Me: informe de cierre

Se cerraron subcontratos, se corrigieron instrumentos de análisis y se obtuvieron mediciones ROM nuevas, pero **no se admitió ni integró ningún cambio nuevo en Windows**. Las ISO FE/SE/Me R6e, Strict, maestros y Me10/Me11 permanecen intactos, verificados por hashes. No se midió una aceleración global ni se ejecutaron juegos.

Inicio05:38:56UTC del10 de diciembre de 2026; extensión explícita de5 horas,13 horas de ventana autorizada. Cierre de experimentos18:08:56UTC y plazo final18:38:56UTC,14:38:56Caracas. `SESSION.json` original queda preservado. El intervalo de interrupción de causa desconocida registrado entre el último heartbeat09:08 y la recuperación11:37 no se presenta como trabajo continuo. Fecha de este informe:{now.isoformat()}.

## Contratos, bytes e instrucciones

El inventario conserva260 variantes aritméticas/booleanas/LEA:124 UNSAT locales,135 SAT y1 unknown, con22 alternativas prioritarias y11 registros de familias. Estos números corresponden al catálogo consolidado, no a una suma de todos los controles nuevos. Ninguna prueba de endpoint se convirtió automáticamente en certificado de integración. Se mantienen las condiciones Performance y Strict independientes.

Se auditaron las cinco API Interlocked en FE/SE/Me y el discoMe11. Exchange ya usaXCHG. FE/SE tienen KERNEL32 completo stock en la ISO; Me tiene cuatro detours a helpers de selección por operación. Me11 difiere8 bytes del stock y conserva otro estado de parche: no se mezclan esas identidades. El registro Win32 real usa101servicios y los workers59/5A/5B; la tabla DDB normal de54servicios no los identifica. Nueve workers pasaron1.728casos normales y12caminos SSA/UNSAT. Los gateways contienenSTI: no se presuponeIF0.

VWIN32 CompareExchange, objeto1:1B18h en FE/SE y1B20h en Me:

|Variante|Bytes del cuerpo|Código hexadecimal|
|---|---:|---|
|Original|32|`8b5424048b74240c8b5c24108b4c24148b063bc175048bc1891e89421cc21400`|
|Exacta|32|`8b5424048b74240c8b5c24108b4c24148b4426003bc17502891e89421cc21400`|
|Compacta|30|`8b5424048b74240c8b5c24108b4c24148b063bc17502891e89421cc21400`|

La exacta retira `MOV EAX,ECX` redundante y usa `MOV EAX,[ESI+0]` largo para conservar los PC de accesos yRET. Tiene51 UNSAT locales,51 de interferencia y1.224 pares de controles de memoria. La compacta conserva su propio certificado local y mapa de PC. Sus2 bytes son potenciales: **no son espacio libre certificado ni reducción aplicada del archivo**. Persisten entradas calculadas, fetch/residencia/colocación y recuperación real Windows. El protocolo original de lectura/comparación/escritura no se promociona como nueva primitivaLOCK.

Para KERNEL32Me quedaron dos frentes separados. La receta mínima restaura26 bytes en cuatroventanas y el checksum:28 valores byte cambian, sin variar secciones, permisos, tamaño, directorios ni auxiliares. La reversión completa enRAM reproduce stock y retiraría4096bytes, pero añade obligaciones de referencias y permisos de `.rsrc`. No se escribió ningunaDLL. Se cerraron12 UNSAT sobre seis caminos del guard CPU; los controles de APIs incluyen240 pares anteriores y60 nuevos de comparación desigual,48+12 negativos deflags CPU erróneas y4 negativos de pila privada. Doce controles nativosRO con comparación fallida mantienen el requisito de escritura. No se elimina el probe `ADD [ECX],0`:16 sitios protegidos y8 controles de permisos sustentan el veto.

NIC1394Me:4360h conserva en estudio la sustitución exacta7 B `5157e80d220000` por `f0094c27003bc9` (`LOCK OR [EDI+0],ECX; CMP ECX,ECX`). El payload activo de la ISO es idéntico a la referencia R4 comprobada. Hay384 pares con escritores abstractos y límites/alineación condicionales; no equivalen a escritores NMI reales. Los16 controles nuevos de CreateVc comprueban que publica el contexto antes de incrementar la referencia propia+3Ch. El callback suelta esa referencia después de 4360h yunlock4390h; el contador parent+8h es distinto. Falta NDISinitialize-before-dispatch, vida/propiedad del parent y recuperación. DieciséisparesRO con reinicio explícito confirman endpoint bajo un contrato artificial de permisos; los contextos de fallo distintos se conservan. El hook de reparación R1 produjo continuación sinstoreRMW enUnicorn: resultado negativo preservado, corregido en el fixtureR2, sin atribuirlo aWindows.

Los seis candidatosCAS genéricos deKS/NIC no se admiten. El barrido NMI actualizado incluye732 archivos,729 LE y3 miembros empaquetados, sin exclusiones restantes de formato. No se estableció un escritor stockMe sobre sus objetos; tampoco se cerraron hooks privados/alias/debugger y vida de los objetos. `CLI` no impideNMI y reintentar no prueba atomicidad.

## VMM, memoria y excepciones

Se resolvió la cadena real NDISAllocateMemoryWithTag→NDIS1:7D70→VMM1A7→VMM1:11326, el heap0 y su propagación de flags:20000080h→20060080h. Los primeros controles PageCommit posteriores al frame-in usaban un corte explícito de PageLock. Otros 48 controles nuevos componen ahora el cuerpo real 1:D288h con PageCommit: el helper traduce la página que contiene el puntero PTE recibido mediante la apertura FF800000h y actualiza su descriptor físico; PageCommit actualiza por separado el descriptor del marco de datos. Se prueban ambos marcos distintos, alias, saturación y presión con éxito/fallo. PageLock preserva ESI. Sólo el trabajador profundo E35Bh de presión continúa como respuesta simulada; el frame-in, la inicialización y la apertura también se suministran explícitamente. Esto retira un corte anterior sin certificar residencia Windows ni recuperación anidada.

La auditoría nueva separa la máscara188h en1:62D0 de80000188h en1:62D4. Quitar100h de la primera deja88h y conserva80h;48 controles nuevos y2UNSAT lo comprueban. La máscara preinicialización0 omite el bloqueo:SAT conservado. Los fixups de esas ventanas no prueban inicialización global antes del uso, ausencia de alias, residencia ni vida completa de una página. No se reparó artificialmente ningunaPTE deWindows.

El lectorLE se corrigió según VXDLDRoriginal:índices físicosBE24 y semántica de última página.45 módulos tienen auditoría reconciliada; las correcciones deIFSMGR afectan la identificación del servicio inline, no binariosWindows. Se conservaron los negativos y se reutilizaron los testigos idénticos sin repetirlos. Los informes históricos duplicados se guardaron en un pack sin pérdida, con10 miembros verificados.

La proyección de direcciones de PageLock tiene cuatro pruebas UNSAT: rango y alineación de la apertura, invariancia de los 12 bits bajos, dirección del descriptor y separación de campos con PFN distintos. La composición de actualizaciones añade dos UNSAT y un contraejemplo SAT: marcos distintos terminan con contadores 1/1; un marco compartido termina con 2. Un stub que sólo devuelve éxito no sustituye universalmente los efectos del helper. El SAT previo de direcciones era sólo un testigo de alias posible; el nuevo compara estados de memoria compuestos. Ninguno demuestra que el alias ocurra en Windows.

Cinco ventanas nuevas (PageCommit, PageLock, trabajador de presión, inicializadores y escrituras parciales de máscaras) son byte-idénticas, con fixups semánticos iguales, al VMM instalado de Me11. La extracción W4 se hizo sólo en RAM y el disco se abrió en lectura. Esta identidad instalada no acredita bases, permisos o residencia durante ejecución.

## FLAGS, IOS y medidas

Se clasificaron29 paresPUSHFD/POPFD:22 requieren restaurarIF,2 son diagnóstico deCPU,2 restauran contexto/pilaVMM y3 IOS quedan condicionados. No se eliminaron diagnósticos ni secciones críticas. IOS14 tiene `9c b801000000 9d` en1:1CDA/1CE3/20A3(FE/SE/Me), alternativas exacta7 B `8d042501000000` ycompacta5 B `b801000000`. Los archivosIOS completos extraídos de las ISO son stock. Se preservan32.768pares normales y la ampliaciónRF0/1 de12 UNSAT+1 SAT; faltan asincronía, observadores, memoria y recuperación. Los controlesRF/DR preparados no sustituyen una ejecución nativa.

FLAGS completó5 perfiles,1.200 muestras y25 controles funcionales. Tabla de despliegue16; positivo significa ahorro, negativo sobrecoste. El JSON incluyeABBA/BAAB, A/A, medianas, MAD, IQR, percentiles y muestras sin descartar:

{ft}
Intel documenta4+5ciclos paraPUSHFD/POPFD y2+3paraLAHF/SAHF en el386. El ejecutable de86Box empleado cobra3+3aLAHF/SAHF en los intérpretes enlazados relevantes, por eso su ahorro simple es≈3y no4. No se alteró el modeloCPU para aproximarlo a la tablaIntel. SalvarEAX oOF puede anular el ahorro, como muestran las filas negativas.

Los componentes cerrados hasta el último análisis suman{profile_count}perfiles y{samples}muestras, incluidas las provisionalesr2 delAm386. Estado final de la cola:`{state['kind']}`. Esta es la tabla de despliegue16A/B; losA/A y otros despliegues están en`{component_path.name}`:

{ct}
R3Am386 permite separar la alternativa compacta≈2ciclosEQ de la exacta≈0;DX2/DX4 muestran≈1cicloEQ paraambas cuando están disponibles. Los bancos restantes se identifican por sus filas reales: no se atribuyen medidas a bancos sólo preparados. No se supone que una codificación más larga tenga el mismo coste.

UnaVMajena apareció mientras se tenía el guard. El primer coordinador confundió disponibilidad global con cierre del PID propio; se preservó el fallo y se corrigió su alcance. La repeticiónR3 usa otroUID/directorio, con los mismos bytes medidos. Las comprobaciones al principio y al final no certifican exclusividad del intervalo. No se detuvo ni modificó ningunaVMajena. Todos estos resultados son del modelo de86Box, no hardware físico ni una mejora global Windows.

## Frecuencias, integración y estabilidad

El observadorUSE32 privado se cualificó por comparación COFF(74funciones/54datos) y control nativo de258.342retiros exactos. No se cambiaron los objetosCPU. El trabajo deWindows Me12 tiene16 fases sin juegos, pero no se ejecutó: su presupuesto mínimo de9000 s dejó de caber a las15:38:56UTC mientras el emulador compartido estaba ocupado. No se redujo ese presupuesto ni se movieron los discos cerrados para obtener un resultado parcial. No hay medios deWindows 95 en el corpus ni disco instalado deSE disponible. No se descargó ninguno. La línea x87 y el perfilado caliente deUSER/GDI no produjeron optimizaciones nuevas; siguen pendientes de frecuencia real en una carga de sistema.

**No hay frecuencias nuevas dentro deWindows, ni nueva validación de arranque/escritorio/aplicaciones/reinicio/apagado/estabilidad atribuible aMe12.** La integridadFAT inicial deMe11(3.311 archivos) ydatos8(2.569) pasó sin problemas nihuérfanos; el auditor pasó14controles de corrupción. Eso no sustituye una campaña funcional de la variante experimental.

Resultado aplicado:0 admisiones,0 bytes recuperados enWindows,0 trampolines eliminados,0 mejora integrada demostrada. El catálogo no se forzó a una selección entera no vacía: faltan elegibilidad completa y frecuencias para coeficientes reales. Las recetas4 KB/2B siguen siendo potenciales, no ganancias realizadas.

## Preservación y almacenamiento

La verificación de cierre`{sys.argv[1]}` pasó:{len(integrity['files'])}referencias dearchivo y{len(integrity['Strict_streams'])}streamsStrict; reutiliza hashes por identidad durante la lectura. No se creaRAW al verificar. Las bases,packs ydestinos actuales conservan la reconstrucción byte a byte aceptada al inicio.

SSD libre inicial:{free_initial:.3f}GB; último muestreo:{free_final:.3f}GB; mínimo muestreado:{minimum:.3f}GB. Máxima asignación R10e muestreada:{peak:.3f}GB. Crecimiento neto de esta sesión:{growth:.3f}GB; acumuladoR10e:{cumulative:.3f}GB, por debajo de5 GB. SonGBdecimales y extremos muestreados; no un máximo continuo. La caída total delSSD es compartida y no se atribuye toda aesteproyecto. Los20 archivos nuevos más grandes, tamaños lógicos/asignados y enlaces están en`{sys.argv[2]}`. El ejecutable observador nuevo ocupa56.158.221 bytes; losDLL enlazados no implican otra copia delpayload. No huboHDDWindows completo nuevo,ISO nueva ni descarga demedios.

Los resultados históricosMe10/Me11 y el contadorFPS se conservaron sin repetir juegos ni mezclar cohortes. Documentación de reproducción y puertas:`REPRODUCTION-AND-GATES-ES.md`. Próximocheckpointprevisto:`checkpoints/checkpoint-{next_checkpoint:03d}.json`; el archivo ypuntero ACTIVE-SYSTEM-NIGHT se comprobarán después de escribirlo. La verificación de cadena más reciente debe consultarse junto con él.

## Próximas acciones bajo una nueva autorización

1. Comprobar el último checkpoint, cierre del coordinador propio y ausencia deotrasVM; no relanzar por un estado histórico.
2. Completar sólo los perfiles/bancos que faltan, empezando por guardCPU eIOS/NIC según la cola, ycontrolesRF/decoder si procede. Conservar resultados aceptados y cualificaciones.
3. EjecutarMe12con presupuesto íntegro ydiscosprivadosexistentes, antes de convertir medicionesROM en prioridades por frecuencia.
4. Observar detecciónCPU/despacho ybindingNIC reales; cerrar recuperación, referencias yvida deobjetos. Después evaluar receta mínimaKERNEL32yfrenteParetoVWIN32 en una variante privada.
5. MantenerDIBENGyplantillas protegidas; no recuperar candidatos rechazados por memoria/atomicidad mediante el permiso de cambiar límitesTF. GenerarISO sólo tras admisión yregresión suficientes.
'''
en=f'''# Windows9x/Me integral session: closeout

No new Windows optimization was admitted or integrated. All three R6e ISOs, Strict references, masters and Me10/Me11 remain unchanged, with fresh hash verification. No game or new FPS test ran.

Authorized window:05:38:56–18:38:56UTC,10December2026, including the explicit five-hour extension. Experiment closeout18:08:56UTC. The interruption recorded in INTERRUPTIONS.md is not represented as continuous execution.

The consolidated catalogue retains260variants(124localUNSAT,135 SAT,1 unknown),22priorities and11family records. New work closes conditional subcontracts rather than overriding memory, atomicity, exception or initialization gates. See the full Spanish report and REPRODUCTION-AND-GATES-ES.md for offsets, exact bytes, source recipes and remaining obligations.

New results include the real Win32 service registration and9workers(1,728machine cases/12SSApaths), actual Me KERNEL32 helper and stock-body identities,12CPU-guard proofs,60new unequal-CAS pairs and12RO unequal-comparison controls. Write probes remain protected. The minimal KERNEL32 recipe changes26code-window bytes plus checksum(28byte values); helpers, permissions and file layout remain. A separate full inverse recipe would recover4 KB only after additional gates. Neither wrote a DLL.

VWIN32 CompareExchange retains original32 B, exact32 B and compact30 B alternatives. Native-model measurements distinguish≈2cyclesEQ benefit for compact30 onAm386 from≈0for exact32; availableDX2/DX4 results show≈1cycleEQ forboth. NEQ is approximately neutral. Two compact bytes remain potential, not certified reusable space. Exact data-fault PCs do not close instruction-fetch or Windows-handler recovery.

NIC1394:4360h has384writer pairs plus16new constructor-prefix controls. Its own reference is released after the candidate and unlock; parent reference is distinct. The output context is stored before its own reference initialization, so NDISinitialize-before-dispatch remains a gate, not a proven reachable Windows race. SixteennewRO explicit-restart pairs pass under a synthetic handler contract. R1Unicorn in-hook permission repair suppressed RMW stores; its negative is preserved and the fixture now restarts externally from recorded pre-instruction state. This is not a WindowsCOW proof.

VMM allocator flags propagate20000080h→20060080h under recorded conditions. New48mask controls and2UNSAT/1 SAT distinguish188h at1:62D0 from80000188h at1:62D4. Clearing100h preserves80h; uninitialized0does not requestPageLock. Another48controls execute the actualD288hPageLock body withPageCommit: the page containing the PTE pointer is tracked separately from the data frame, with distinct/alias, saturated-counter and memory-pressure cases. Only the deeperE35Bhpressure worker remains a return0/1cut. Initializer reachability/order, live aperture/frame-in, lifetime, nested faults andlaterunlock remain open. No WindowsPTE was repaired artificially. GenericCLI/CAS reintegration remains unadmitted:CLI doesnotexcludeNMI and no retry alone proves atomicity.

FLAGS completed5profiles/1,200raw samples. SimpleLAHF/SAHF saves≈3modelcycles, no-save≈9; savingEAX orOF can negate the gain. Intel386 documents4+5 versus2+3cycles, while the linked86Box handlers charge3+3forLAHF/SAHF. CPUmodel objects were not changed. The component analysis includes{profile_count}closedprofiles/{samples}samples. All statistics retainA/A,ABBA/BAAB,unrolls,rawsamples,MAD,IQRandquantization. Foreign-VM overlap and endpoint-only host checks remain explicit qualifications; no physical-hardware or Windows speedup is inferred.

Five newly reviewed VMM windows also match the closed Me11 installed bytes and semantic fixups, using read-only W4 reconstruction in RAM. This is on-disk identity, not live placement or residency.

The USE32observer passed74function/54data COFF comparisons and a native258,342retirement positive control. The16phase nongame Me12 workload was prepared but deferred when its9,000secondminimum no longer fit the remaining shared-VM budget. No new Windows frequencies, boot, desktop, applications, reboot, shutdown or prolonged-stability campaign was completed. Applied savings:0 bytes,0 trampolines,0integrated speedup demonstrated.

Fresh integrity result:`{sys.argv[1]}` passed. Storage:`{sys.argv[2]}`; initial/free latestSSD:{free_initial:.3f}/{free_final:.3f}GB, sampledminimum{minimum:.3f}GB; sampledmaximum R10eallocation{peak:.3f}GB; sessionnetgrowth{growth:.3f}GB,cumulative{cumulative:.3f}GB<5 GB. These are sampled values on a sharedSSD, not exclusive resource attribution. Largestnewfiles andhardlinks are recorded separately. No complete new Windows HDD, ISO or installation-media download.

Preserve all originals and negatives. A future authorized session should verify the final checkpoint/coordinator exit, complete only missing component profiles, then run the full Me12 workload and close actual Windows dispatch, callback lifetime and recovery before private integration or ISO generation. Planned final checkpoint:checkpoints/checkpoint-{next_checkpoint:03d}.json.
'''
for name,text in [('FINAL-REPORT-ES.md',es),('FINAL-REPORT-EN.md',en)]:
 p=N/name;assert not p.exists();p.write_text(text,encoding='utf-8')
p=N/'SESSION-CLOSEOUT.json';assert not p.exists();p.write_text(json.dumps(manifest,indent=2))
print(json.dumps(dict(reports=['FINAL-REPORT-ES.md','FINAL-REPORT-EN.md'],profiles=profile_count,component_samples=samples,admissions=0,planned_checkpoint=next_checkpoint)))
