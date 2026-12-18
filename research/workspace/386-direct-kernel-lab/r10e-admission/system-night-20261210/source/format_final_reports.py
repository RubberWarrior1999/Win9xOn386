"""Publish readable reports; preserve the first generated text byte for byte."""
from pathlib import Path
import json,hashlib,datetime
N=Path(__file__).resolve().parents[1]
def load(name):return json.loads((N/name).read_text())
close=load('SESSION-CLOSEOUT.json');storage=load('storage-closeout.json')
flags=load('FLAGS-PIT-analysis-snapshot-02.json');component=load(close['component_snapshot'])
draft=N/'report-drafts';draft.mkdir(exist_ok=True)
for lang in ['ES','EN']:
 src=N/f'FINAL-REPORT-{lang}.md';dest=draft/f'generated-report-{lang}.md'
 assert not dest.exists();dest.write_bytes(src.read_bytes())
cp=close['planned_final_checkpoint']
cpu_names={'386':'Am386 DX-40','dx2':'Intel 486DX2','dx4':'Intel DX4','am5x86':'AMD Am5x86 133','am5x86_160':'AMD Am5x86 160'}
cases=[('LAHF_AH_and_OF_dead','LAHF/SAHF; AH y OF muertos'),('no_save_CF_OF_dead','Sin guardado; contrato local'),
       ('LAHF_save_EAX_OF_dead','LAHF/SAHF salvando EAX'),('LAHF_SETO_full_arithmetic','LAHF/SETO, seis flags')]
ft='|Secuencia|Am386|DX2|DX4|Am5x86 133|Am5x86 160|\n|---|---:|---:|---:|---:|---:|\n'
for case,label in cases:
 values=[]
 for cpu in cpu_names:
  row=next(r for r in flags['ledger'] if r['cpu']==cpu and r['case']==case and r['unroll']==16)
  values.append(f"{row['old_minus_new_model_cycles']:.3f}")
 ft+='|'+label+'|'+'|'.join(values)+'|\n'
ct='|CPU, cohorte R3|Exacta32, EQ|Compacta30, EQ|NEQ|\n|---|---:|---:|---|\n'
for cpu in ['386','dx2','dx4']:
 rows=[r for r in component['ledger'] if r['bank']=='timing-Win32-Pareto-r3' and r['cpu']==cpu and r['unroll']==16]
 a=next(r for r in rows if r['case']=='AB_EQ_align0')['old_minus_new_model_cycles']
 b=next(r for r in rows if r['case']=='AB_EQ_compact30_align0')['old_minus_new_model_cycles']
 ct+=f"|{cpu_names[cpu]}|{a:.3f}|{b:.3f}|≈0, dentro de cuantización|\n"
ct+='|Am5x86 133 y 160|Pendiente|Pendiente|Pendiente|\n'
original='8b5424048b74240c8b5c24108b4c24148b063bc175048bc1891e89421cc21400'
exact='8b5424048b74240c8b5c24108b4c24148b4426003bc17502891e89421cc21400'
compact='8b5424048b74240c8b5c24108b4c24148b063bc17502891e89421cc21400'
initial=storage['initial']['SSD_free_bytes']/1e9;final=storage['final']['SSD_free_bytes']/1e9
minimum=storage['minimum_sampled_SSD_free_bytes']/1e9;peak=storage['maximum_sampled_R10e_allocated_bytes']/1e9
growth=storage['net_R10e_growth_during_this_session_bytes']/1e9;cumulative=storage['cumulative_R10e_growth_bytes']/1e9
es=f'''# Windows 9x/Me sobre 386: informe de la sesión integral

Se cerraron subcontratos y se obtuvieron mediciones nuevas, pero **no se admitió ni integró ninguna optimización nueva en Windows**. No se ha demostrado todavía una aceleración global. Las tres ISO R6e, Strict, los maestros y las referencias Me10/Me11 se conservaron.

La ventana autorizada comenzó el **10 de diciembre de 2026 a las 05:38:56 UTC**. La extensión explícita de cinco horas fijó el cierre de experimentos a las **18:08:56 UTC** y el plazo final a las **18:38:56 UTC —14:38:56 en Caracas—**. `SESSION.json` conserva el plazo original; `SESSION-EXTENSION-01.json` y `source/effective_session.py` contienen el efectivo. La interrupción de causa desconocida registrada entre el último heartbeat de las 09:08 y la recuperación de las 11:37 se conserva en `INTERRUPTIONS.md`: la ventana de trece horas no se presenta como trece horas de ejecución continua.

## Contratos y alternativas

El inventario consolidado conserva **260 variantes**, con 124 resultados locales UNSAT, 135 SAT y uno unknown; incluye las 22 alternativas prioritarias y once registros adicionales de familias. Son cifras del catálogo, no una suma de los controles posteriores. Se conservaron los contraejemplos y las obligaciones de memoria, entradas, fixups, excepciones y concurrencia. La flexibilización de TF no elimina esos requisitos.

Se auditaron las cinco API Interlocked —Increment, Decrement, Exchange, ExchangeAdd y CompareExchange— en FE, SE, Me y el disco Me11. Exchange ya utiliza XCHG. Las ISO FE/SE conservan KERNEL32 completo stock; Me contiene cuatro desvíos a selectores por operación. **Me11 es otro binario**: difiere ocho bytes del stock y no equivale al parche de la ISO. No se mezclaron esas identidades.

El registro Win32 de VWIN32 tiene 101 servicios. Los índices 59h/5Ah/5Bh identifican sus trabajadores Interlocked; no se obtienen indexando la tabla DDB normal de 54 servicios. Nueve trabajadores pasaron 1.728 casos normales y doce caminos SSA/UNSAT. Los gateways contienen STI: no se infiere IF=0 ni atomicidad completa de su protocolo de lectura/comparación/escritura.

### VWIN32 CompareExchange

El cuerpo está en objeto 1:1B18h de FE/SE y 1:1B20h de Me. Se mantienen ambos frentes:

|Variante|Longitud|Bytes|
|---|---:|---|
|Original|32|`{original}`|
|Exacta|32|`{exact}`|
|Compacta|30|`{compact}`|

La exacta elimina el `MOV EAX,ECX` redundante del camino EQ y utiliza una carga más larga `MOV EAX,[ESI+0]` para conservar los PC de accesos a datos y RET. Tiene 51 UNSAT locales, 51 de interferencia y 1.224 pares de controles de memoria. La compacta conserva su propia prueba y mapa de PC. **Sus dos bytes no son aún espacio libre certificado ni una reducción aplicada del archivo.** Faltan entradas calculadas, fetch/residencia, colocación real y recuperación Windows.

### KERNEL32 de Me

La receta mínima restaura **26 bytes en cuatro ventanas y recalcula el checksum**: cambian 28 valores de byte. Conserva longitud, secciones, permisos, directorios y auxiliares. La receta inversa completa reproduce stock en RAM y retiraría 4.096 bytes, pero añade obligaciones sobre referencias y permisos de `.rsrc`. Ninguna escribió una DLL. Los offsets y bytes individuales están en `Me-KERNEL32-minimal-native-window-recipe.json`, `Me-KERNEL32-complete-delta-and-inverse-recipe.json` y los addenda ES/EN.

El guard CPU tiene doce UNSAT sobre seis caminos. Los controles de API incluyen 240 pares anteriores y 60 nuevos con comparación desigual; se conservan 48+12 negativos de flags CPU erróneas y cuatro de pila privada. Doce controles RO nativos con comparación fallida siguen exigiendo escritura. Es una observación del modelo Unicorn, no una prueba de COW Windows. Se mantiene el veto a retirar `ADD [ECX],0`: sus 16 sitios y ocho controles de permisos muestran por qué la identidad del valor no basta.

### NIC1394 y los seis candidatos CAS

En Me, RVA 4360h sigue en estudio la sustitución exacta de siete bytes `5157e80d220000` por `f0094c27003bc9`: `LOCK OR [EDI+0],ECX; CMP ECX,ECX`. El payload de la ISO coincide con la referencia R4. Hay 384 pares con escritores abstractos y contratos condicionales de máscara, destino, alineación y límites.

Los 16 controles nuevos del prefijo CreateVc observan que publica el contexto en 42A7h antes de incrementar su referencia propia +3Ch mediante 59D4h. El callback libera esa referencia después de 4360h, de la liberación del parent en 4382h y del unlock en 4390h. El contador del parent +8h es distinto. **No se demostró una carrera alcanzable en Me**: falta establecer el contrato NDIS de inicialización antes del despacho y la vida del parent/bloqueo compartido.

Dieciséis pares RO con reinicio explícito pasan bajo un contrato artificial de reparación de permisos. Se retienen las diferencias de contexto de fallo. El primer fixture descubrió que devolver True desde el hook Unicorn después de conceder escritura podía continuar sin efectuar el store RMW. Ese negativo se conserva; R2 repara fuera del hook y reinicia desde los registros y flags anteriores. No representa al manejador Windows ni prueba asignación COW, fallos parciales o recuperación real.

Los seis candidatos genéricos CAS con CLI de KS/NIC siguen sin admitirse. El barrido NMI reconciliado cubre 732 archivos —729 LE y tres miembros empaquetados—, sin exclusiones restantes de formato. No se estableció un escritor stock Me sobre los objetos afectados; tampoco se cerraron todos los hooks privados, alias, depuradores y contratos de vida. CLI no excluye NMI y reintentar no demuestra atomicidad.

## VMM, PageCommit y PageLock

Se resolvió la cadena original NdisAllocateMemoryWithTag → NDIS 1:7D70 → VMM 1A7h → VMM 1:11326. El camino documentado de heap0 propaga flags 20000080h → 20060080h. Las máscaras vecinas son diferentes: 188h se escribe en 1:62D0; 80000188h en 1:62D4. Quitar el bit 100h de la primera deja 88h y conserva 80h. Cuarenta y ocho controles nuevos, dos UNSAT y un SAT mantienen el negativo de máscara preinicialización cero. No se infiere inicialización global antes del uso.

Se retiró un corte anterior del modelo: otros **48 controles ejecutan el helper PageLock original 1:D288h**, llamado desde PageCommit 7:15F1h. PageLock traduce la página que contiene el puntero PTE recibido mediante la apertura FF800000h y actualiza su descriptor físico. PageCommit actualiza por separado el marco de datos. Se comprueban marcos distintos, alias, saturación y presión con éxito/fallo. El helper preserva ESI. El trabajador profundo E35Bh de presión sigue siendo una respuesta simulada 0/1; también se suministran explícitamente frame-in, inicialización y apertura.

La proyección de direcciones tiene cuatro UNSAT. La composición de campos añade dos UNSAT y un SAT: con contadores inicialmente cero y éxito, los marcos distintos terminan 1/1; un descriptor compartido termina 2. Un retorno de éxito sin efectos de memoria no modela universalmente el helper. El primer SAT era sólo un testigo de alias posible; el segundo compara los estados compuestos. Ninguno establece que el alias ocurra en Windows.

Cinco ventanas nuevas y sus fixups semánticos coinciden con el VMM instalado de Me11. W4 se decodificó sólo en RAM, abriendo el disco en lectura. Esto acredita identidad instalada, **no bases, permisos ni residencia en ejecución**. No se reparó ninguna PDE/PTE real. Véase `PAGELOCK-COMPOSITION-ADDENDUM.md` y los JSON `VMM-PageCommit-actual-PageLock-controls`, `VMM-PageLock-frame-projection-proof`, `VMM-PageLock-composed-lock-fields-proof` y `Me11-PageLock-witness-identity`.

También se corrigió el lector LE contra VXDLDR original: índices físicos BE24 y última página. Se reconciliaron 45 módulos, reutilizando testigos iguales. Las correcciones de IFSMGR modifican la identificación de datos de servicio del auditor, no Windows. Diez informes históricos se conservaron en un pack sin pérdida e integridad verificada.

## FLAGS, IOS y rendimiento medido

De 29 pares PUSHFD/POPFD: 22 necesitan restaurar IF, dos son diagnóstico CPU, dos restauran contexto/pila VMM y tres IOS conservan un contrato local condicionado. No se retiraron diagnósticos ni secciones críticas.

IOS14 contiene `9c b801000000 9d` en 1:1CDAh/1CE3h/20A3h de FE/SE/Me. Se estudian la alternativa exacta de siete bytes `8d042501000000` y la compacta de cinco `b801000000`. Los archivos IOS completos de las tres ISO son stock. Se conservan 32.768 pares normales y la ampliación RF0/1 de doce UNSAT y un SAT. Persisten obligaciones de entradas, observadores, pila, asincronía, excepciones y temporización. Los controles RF/DR preparados todavía no se ejecutaron nativamente.

FLAGS completó **cinco perfiles, 1.200 muestras y 25 controles funcionales**. La tabla usa despliegue 16 y la diferencia de medianas de ticks convertida a ciclos del modelo. Positivo significa ahorro; negativo, sobrecoste. Los JSON conservan A/A, ABBA/BAAB, despliegues 1/4/16, muestras, MAD, IQR, percentiles, diferencias emparejadas y cuantización:

{ft}
Intel documenta 4+5 ciclos para PUSHFD/POPFD y 2+3 para LAHF/SAHF en el 386. Los intérpretes enlazados relevantes del ejecutable 86Box cobran 3+3 a LAHF/SAHF; por eso su ahorro simple ronda tres ciclos. No se modificó el modelo CPU. Salvar EAX o preservar OF puede anular el ahorro. Las filas son contratos locales, no sustituciones universales admitidas.

CompareExchange tiene **3.072 muestras en cuatro cohortes de 768**: R2 Am386 provisional y R3 Am386/DX2/DX4. No son cuatro CPU distintas ni se mezclaron las cohortes. La tabla siguiente usa R3, alineación 0 y despliegue 16; la alineación 8, los controles y distribuciones están en `{close['component_snapshot']}`:

{ct}
La variante compacta ahorra aproximadamente dos ciclos EQ en el Am386; la exacta es aproximadamente neutra. DX2/DX4 muestran alrededor de uno para ambas. NEQ queda dentro de la cuantización observada. **Son mediciones del modelo de 86Box, no hardware físico ni aceleración de Windows.** No se presume coste idéntico de codificaciones distintas.

Una VM ajena fue observada mientras se tenía el guard. El primer coordinador confundió disponibilidad global con cierre propio. Se preservó el resultado R2 como provisional y se corrigió el coordinador para comprobar su PID por separado. R3 usa UID/directorio nuevo y los mismos bytes medidos. Los controles extremos del anfitrión no prueban exclusividad durante todo el intervalo. No se detuvo ninguna VM ajena. La cola propia salió con código cero por presupuesto a las 18:04:03 UTC; las diez identidades de procesos propios no aparecen en el inventario final de emuladores activos.

## Frecuencias, integración y pruebas pendientes

El observador USE32 privado pasó la comparación COFF de 74 funciones/54 datos y un control nativo de **258.342 retiros exactos**, sin overflow ni abortos. Los objetos CPU permanecen intactos. Sus hashes finales y los del ejecutable original coinciden.

La carga Me12 de 16 fases sin juegos quedó preparada, pero **no se ejecutó**. Su mínimo de 9.000 segundos dejó de caber a las 15:38:56 UTC mientras el emulador estaba ocupado. No se redujo el presupuesto ni se movieron los discos cerrados. No hay frecuencias Windows nuevas, ni nueva campaña de arranque, escritorio, aplicaciones, reinicio, persistencia, apagado o estabilidad prolongada atribuible a esa carga.

La FAT inicial de Me11 —3.311 archivos— y datos8 —2.569— pasó sin problemas ni huérfanos; el auditor superó 14 controles de corrupción. No sustituye la regresión funcional de una variante nueva. No había medios Windows 95 ni disco instalado SE disponible y no se descargaron medios. Las líneas x87 y USER/GDI no produjeron nuevas optimizaciones; necesitan frecuencias reales.

Resultado aplicado: **cero admisiones, cero bytes recuperados en Windows, cero trampolines retirados y ninguna mejora integrada demostrada**. Los 4 KB y dos bytes anteriores son potenciales. No se inventaron frecuencias o coeficientes para forzar una selección entera no vacía. Se conservaron DIBENG, sus plantillas protegidas, ambos frentes IMUL y los demás vetos pendientes.

## Integridad, almacenamiento y continuación

`protected-integrity-closeout.json` pasó con **63 referencias de archivo y dos streams Strict**. Bases, packs y destinos conservan los hashes que sustentan la reconstrucción byte a byte aceptada al inicio; no se creó otro RAW. Además, `Me10-preservation-closeout.json` verifica el delta histórico y su base: su RAW ya no existe y no se regeneró. `instrument-executables-closeout-integrity.json` verifica ambos ejecutables de medición. El FPS histórico se conservó sin repetir juegos ni mezclar Me10 y Me11 como una comparación A/B.

|Medida, GB decimales|Valor|
|---|---:|
|SSD libre inicial|{initial:.3f}|
|SSD libre en el muestreo de cierre|{final:.3f}|
|Mínimo libre muestreado|{minimum:.3f}|
|Máxima asignación R10e muestreada|{peak:.3f}|
|Crecimiento neto durante esta sesión|{growth:.3f}|
|Crecimiento acumulado R10e|{cumulative:.3f}|

Se mantuvo el límite acumulado de 5 GB. Los extremos son muestreados, no continuos. La caída total del SSD compartido no se atribuye a este proyecto. `storage-closeout.json` conserva los veinte archivos nuevos más grandes, tamaños lógicos/asignados y enlaces físicos. El observador nuevo tiene 56.158.221 bytes; los DLL enlazados no suponen otra copia del payload. No se creó un HDD Windows completo, ISO o descarga de instalación.

La documentación de reproducción está en `REPRODUCTION-AND-GATES-ES.md`. El checkpoint final previsto es `{cp}`; su verificación posterior y el puntero `ACTIVE-SYSTEM-NIGHT.json` acreditarán el cierre. No relanzar por un estado histórico.

En una próxima sesión expresamente autorizada: verificar el checkpoint y el coordinador; completar sólo los perfiles/bancos pendientes; ejecutar Me12 con presupuesto íntegro y discos privados existentes; observar despacho CPU y binding NIC reales; cerrar referencias, recuperación y vida de objetos; probar después la receta mínima KERNEL32 y el frente Pareto VWIN32 en una variante privada. Generar ISO únicamente tras admisión y regresión suficientes.
'''
en=f'''# Windows 9x/Me on386: integral session closeout

**No new Windows optimization was admitted or integrated.** Conditional contracts and new measurements advanced; no whole-system speedup was demonstrated. The FE/SE/Me R6e ISOs, Strict references, masters and Me10/Me11 evidence remain preserved.

The authorized window began on10December2026 at05:38:56UTC. The explicit five-hour extension set experiment closeout to18:08:56UTC and the final deadline to18:38:56UTC. The interruption of unknown cause between the09:08heartbeat and11:37recovery is preserved; this is not thirteen hours of continuous execution.

## Contracts and bytes

The consolidated catalogue retains260variants:124localUNSAT,135SAT and one unknown, including22priorities and11family records. These totals are not a sum of all subsequent controls. Memory, concurrency, fixup, entry and recovery gates remain mandatory.

All five public Interlocked APIs were reviewed in FE/SE/Me and Me11. Exchange already uses XCHG. FE/SE ISO KERNEL32 files are stock; Me ISO has four per-operation helper detours. Me11 is a different identity with eight changed stock bytes. The actual VWIN32 Win32 registration has101services; its workers59h/5Ah/5Bh are not selected through the54entry normal DDB table. Nine workers passed1,728normal cases and twelve SSApaths. The gateways contain STI; IF=0and full atomicity are not inferred.

CompareExchange remains original32B, exact32B and compact30B at object1:1B18h(FE/SE) or1:1B20h(Me). Exact32 removes a redundant MOV and expands the load to preserve data-access PCs/RET. It has51local and51interferenceUNSAT results plus1,224paired memory controls. Compact30 retains its separate PC map. Its two potential bytes are not certified reusable space. Computed entries, instruction fetch/residency, live placement and Windows recovery remain open. Exact bytes are in the full Spanish report and source certificates.

The minimal Me KERNEL32 recipe restores26code-window bytes plus checksum(28byte values differ), preserving helpers, size, permissions and layout. The full inverse recipe reproduces stock in RAM and would remove4KB only after additional reference/permission gates. Neither wrote a DLL. Twelve guard-path proofs,240prior API pairs,60new unequal-CAS pairs, wrong-CPU-flag negatives and stack negatives remain conditional. Twelve native-model RO unequal comparisons still require write permission. The sixteen ADD[ECX],0write probes remain protected.

NIC1394:4360h retains its seven-byte LOCK OR/CMP alternative. Its active ISO identity matchesR4. There are384abstract-writer pairs. Sixteen new CreateVc-prefix controls show publication before own-reference initialization; callback release ordering and the distinct parent counter are explicit. No premature callback race was proved reachable in Me. SixteenRO explicit-restart pairs pass under a synthetic permission-handler contract; different fault contexts remain preserved. R1Unicorn in-hook repair suppressed RMW stores; its negative is preserved andR2restarts externally from recorded pre-instruction state. This is not WindowsCOW recovery.

The six generic KS/NIC CLI/CAS candidates remain unadmitted. The reconciled NMI scan covers732files with no remaining format exclusions. No actual stock Me writer to the candidate objects was established, but global private hooks/aliases/debugger and lifetime are not excluded. CLI does not block NMI; retry alone does not prove atomicity.

## VMM composition

The real NDIS allocator chain and heap0flags20000080h→20060080h were resolved. Mask188h at1:62D0 and80000188h at1:62D4 are separate cells. Forty-eight new mask controls and twoUNSAT/oneSAT preserve the uninitialized-zero negative.

Another48controls execute the actual PageLock1:D288hbody with PageCommit. The helper resolves the page containing the PTE pointer through the supplied FF800000haperture; PageCommit separately updates its data-frame descriptor. Distinct/aliased frames, saturation and pressure success/failure were tested. The deeper E35Bhpressure worker remains a0/1cut, with frame-in, initialization and aperture supplied explicitly. Four address-projection UNSAT results and two composed-update UNSAT results support the local model. A composed-memory SAT distinguishes a no-side-effect success stub: distinct initially-zero frames end1/1, an aliased descriptor ends2. This does not prove such an alias occurs in Windows.

Five newly reviewed windows and semantic fixups match the closed Me11 installed VMM, using read-only W4 decoding in RAM. Live placement, permissions and residency are not inferred. No actual Windows PTE was repaired. The LE reader correction/reconciliation covers45modules; ten historical reports were preserved in a verified lossless pack.

## Measurements and limits

FLAGS completed five profiles,1,200samples and25functional controls. Simple LAHF/SAHF saves approximately3model cycles; no-save approximately9. Saving EAX costs about3extra cycles on Am386, and full OF preservation about9extra. Intel386documents4+5cycles versus2+3; the relevant linked86Boxhandlers charge3+3for LAHF/SAHF. CPUmodel objects were not changed. Detailed tables and all distributions are in the Spanish report and FLAGSsnapshot02.

CompareExchange has3,072samples in four768sample cohorts: provisionalR2Am386 andR3Am386/DX2/DX4. Compact30 saves approximately2EQcycles onAm386 while exact32 is neutral; DX2/DX4 show approximately1for both. NEQ is within observed quantization. AMDprofiles remain pending. All raw samples,A/A,ABBA/BAAB,unrolls,MAD,IQR,paired differences and host qualifications remain. These are86Boxmodel results, not physical hardware or Windows throughput.

A foreign VM appeared while the guard was held. The first coordinator confused host availability with own-process exit; its failure and provisional data were preserved. Recovery checked its own PID separately. Endpoint host checks do not prove interval exclusivity. No foreign VM was stopped. The sole coordinator exited0on launch-budget exhaustion at18:04:03UTC; the final active-VM inventory contains none of the ten own recorded processIDs.

The USE32observer passed74function/54dataCOFF comparisons and a258,342retirement native positive control. The16phase nongame Me12workload was prepared but not run: its9,000secondminimum no longer fitted after15:38:56UTC while the shared emulator was occupied. No budgets were reduced or closed disks moved. There are no new Windows frequencies, boot/desktop/application/reboot/shutdown/persistence or prolonged-stability results from Me12. No Windows95media or installedSEdisk was available; none was downloaded. x87and USER/GDIhot paths remain unoptimized pending real frequencies.

Applied results:zero new admissions,zero Windows bytes recovered,zero trampolines removed and no integrated speedup demonstrated. Potential4KB/two-byte recoveries remain conditional; frequencies or ILPcoefficients were not invented.

## Preservation and continuation

Fresh verification passed63file references and twoStrictstreams. Base/pack/target hashes preserve the initially accepted full reconstruction without creating RAWfiles. Separate fresh checks verify the Me10delta/base and both measurement executables; the absent historical Me10RAWwas not regenerated. Historical FPS evidence remains without a new game test.

SSDfree initial/latest:{initial:.3f}/{final:.3f}GB; sampledminimum:{minimum:.3f}GB. Sampledmaximum R10eallocation:{peak:.3f}GB; sessionnetgrowth:{growth:.3f}GB; cumulative:{cumulative:.3f}GB<5GB. These are decimalGB,sampled extrema on a sharedSSD, not exclusive attribution. Largestnewfiles, allocated/logical sizes and hardlinks are in storage-closeout.json. No new complete Windows HDD, ISO or installation-media download was created.

Reproduction and gates:REPRODUCTION-AND-GATES-ES.md. Planned final checkpoint:{cp}; consult its subsequent chain verification and ACTIVE-SYSTEM-NIGHTpointer. A future explicitly authorized session should verify closure, complete only missing native banks, run the full nongame Me12workload, close actual Windows dispatch/lifetime/recovery, and only then test private integration before considering ISO generation.
'''
for lang,text in [('ES',es),('EN',en)]:
 (N/f'FINAL-REPORT-{lang}.md').write_text(text,encoding='utf-8')
certificate=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=str(Path(__file__).relative_to(N)),
 raw_drafts_preserved={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in draft.glob('*.md')},
 final_reports={f'FINAL-REPORT-{lang}.md':hashlib.sha256((N/f'FINAL-REPORT-{lang}.md').read_bytes()).hexdigest() for lang in ['ES','EN']},
 no_measurement_or_admission_changed=True)
out=N/'final-report-editorial-publication.json';assert not out.exists();out.write_text(json.dumps(certificate,indent=2))
print(json.dumps(dict(reports_published=2,raw_drafts_preserved=2,no_measurement_changed=True)))
