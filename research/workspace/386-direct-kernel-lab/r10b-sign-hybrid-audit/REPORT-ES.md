<!-- latest-dibeng-audit -->
Actualización del 4 de diciembre de 2026: comparación gráfica corregida aprobada, auditoría de plantillas y familia independiente de recetas del 386. La superoptimización sigue en prototipos privados; no se modificaron las ISO R6e ni los discos estrictos.

[Superoptimization](SUPEROPT-ES.md) · [Templates and recovery](TEMPLATES-ES.md) · [Fastload and faults](FASTLOAD-ES.md) · [Memory investigation](MEMORY-ES.md)
<!-- end-latest-dibeng-audit -->

# R10b — signos, híbridos, NMI y Cirrus

Esta revisión es investigación privada para 98 FE, 98 SE y Me. No se ha creado ni promovido una ISO nueva. Se conservan la línea estricta, las ISO R6e y los binarios de referencia. Las pruebas se ejecutan sin ventanas visibles. No existe un disco instalado de SE: no se inventan frecuencias de Windows para ese sistema.

## Frente de Pareto: DIBENG.DLL, segmento 1:09C3

Original USE16: `F7 D8 6B C0 06 03 F0` (7 bytes).
Compact: `6B C0 FA 03 F0` (5 bytes).
Fast: `F7 D8 01 C0 67 8D 04 40 03 F0` (10 bytes).

```
NEG AX                  IMUL AX,AX,-6        NEG AX
IMUL AX,AX,6            ADD SI,AX            ADD AX,AX
ADD SI,AX                                   LEA AX,[EAX+EAX*2]
                                            ADD SI,AX
```

Se conservan las dos alternativas no dominadas: menor tamaño con IMUL -6 y menor coste medido con ADD+LEA. Z3 demuestra equivalencia de los ocho registros completos y CF/PF/AF/ZF/SF/OF finales para la compacta, sin restricciones sobre los operandos ni los bits superiores. ADD SI,AX produce las banderas finales y elimina la dependencia de las banderas intermedias de NEG/IMUL. Se verificaron 1024 pares independientes con Unicorn USE16, incluyendo AX=8000h. No se exige equivalencia TF/#DB intermedia en Performance.

Ahorro aproximado por ejecución, en ciclos del intérprete de 86Box, con PIT y CS.D=0 real:

| CPU | IMUL -6 | ADD+LEA |
|---|---:|---:|
| AMD Am386 DX-40 | 2.011 | 8.012 |
| Intel 486DX2-66 | 1.006 | 10.001 |
| Intel DX4-100 | 1.006 | 9.973 |
| AMD Am5x86-133 | 1.006 | 9.945 |
| AMD Am5x86-160 | 0.939 | 9.923 |

Son 16 muestras alternadas AB/BA de 1000 llamadas por alternativa. No son mediciones de hardware físico ni porcentajes de aceleración de Windows. Las cifras de Am5x86-160 muestran cuantización del PIT. Los ciclos de Intel se mantienen separados: el manual documenta NEG registro=2, ADD registro=2 e IMUL con inmediato8=9–14 con terminación anticipada. No se usa esa tabla como sustituto de medir la secuencia completa ni se omite el coste de 67h/SIB.

**Integración pendiente:** los 2 bytes ahorrados son brutos, no espacio reutilizable certificado. La compacta mueve ADD de09C8 a09C6 y termina en09C8; escribir sólo cinco bytes dejaría el ADD original en09C8 y lo ejecutaría de nuevo. Faltan el cierre de entradas indirectas, la disposición del bloque completo y la recuperación de excepciones de lectura del código. El multiplicador6 no solapa campos de fixup NE en las dos versiones fuente; se comprobaron las anchuras completas de los campos. Los perfiles nativos siguen intactos.

## Generalización y costes USE16

El inventario preservado comprende 5498 módulos por hash, 465852 coincidencias de multiplicación desensambladas y 73840 IMUL de registro con inmediato. No todas son instrucciones alcanzables demostradas. Se localizaron 96 ventanas de signo (36 NEG antes,22 después,38 productos consecutivos). El pase acotado obtuvo 42 alternativas locales UNSAT en NE (5 de fusión de signo y37 híbridas) y36 en el pase incremental PE32. Son alternativas, no78 parches integrados ni78 funciones únicas. El pase PE agotó350 consultas; no es una auditoría terminada de todos los binarios.

El generador busca IMUL+LEA, dos LEA, desplazamientos y descomposiciones k=a*b+c usando los multiplicadores encontrados, con codificación real según USE16/USE32. Incluye costes de tamaño de66h/67h y no supone registros auxiliares libres. Las pruebas completas rechazan registros o flags distintos, aunque el producto final aislado coincida. No se sustituyen productos de doble anchura sin equivalencia completa.

Se midieron cuatro ventanas USE16 y dos ejemplos metodológicos híbridos en los cinco perfiles: **las30 comparaciones corregidas resultaron más lentas**. No se integran. El primer intento de medición se conserva pero se excluye: utilizaba EDI como contador aunque algunas secuencias modificaban DI, y no reinicializaba ECX/EDX. La repetición usa contador en RAM privada y reinicia los siete registros no ESP y las banderas en cada iteración. Las mediciones obligatorias de la compacta y ADD+LEA no dependían de ese error.

## Los seis CMPXCHG de Windows Me

KS.SYS: RVA35F6/361A (LOCK SUB),4377/4397 (LOCK ADD). NIC1394.SYS:657A (LOCK OR),65A1 (LOCK AND). `kernel-contracts.json` conserva bytes completos, entradas/salidas, relocalizaciones y720 casos normales comparados entre el bucle original, el auxiliar R4 y el candidato, con todos los GPR, flags,IF,pila viva y destino. No constituye una demostración completa de concurrencia, COW o recuperación de fallos.

Los16 contraejemplos obtenidos al inyectar un escritor externo son **un modelo adversarial genérico**. No ejecutan un manejador NMI real de Me. Cuatro cambian también el operando de KS y producen diferencias en memoria final; otros sólo muestran registros distintos que requieren análisis de vivacidad posterior. No se afirma que esas escrituras sean alcanzables en Windows Me. CLI no bloquea NMI; reintentar por sí solo tampoco prueba atomicidad.

La investigación de las rutas reales no encontró importación de registro NMI en los dos PE ni llamada INT20 en los límites alcanzables del análisis directo. Se inventariaron52 llamadas de registro/inicialización/sincronización en KS y6 en NIC, principalmente interfaces WDM/NDIS, DPC, temporizadores y trabajo diferido. NTKERN de Me no contiene los nombres KeRegisterNmiCallback/KeDeregisterNmiCallback; esto es evidencia de nombres, no prueba de ausencia de interfaces privadas u ordinales. El cierre de las entradas indirectas de los seis bucles sigue abierto; no se atribuye una función por proximidad a un export.

El contrato histórico del DDK VMM distingue el manejador NMI crudo del evento diferido y restringe el primero a datos locales bloqueados, sin llamadas a servicios. No autoriza inferir un escritor sobre estructuras WDM ajenas. **No se ha identificado un escritor NMI real sobre las seis ubicaciones.** Tampoco se ha probado exhaustivamente su ausencia en todas las cadenas VxD, depuradores, controladores ajenos o DMA. Los candidatos continúan pendientes por contratos de objetos/memoria, inicialización, IF y excepciones; no se rechazan por un escritor NMI de Me supuestamente demostrado.

## Cirrus y validez de las frecuencias

`cirrus-pair/preparation.json` y `mode8-pair/preparation.json` certifican discos inicialmente idénticos entre Am386 DX-40 y Cx486DLC a40MHz en la misma placa ISA, RAM, ROM y CL-GD5422. El segundo par solicita640x480x8 mediante EnumDisplaySettingsA/ChangeDisplaySettingsA tras la instalación compatible mediante SetupAPI. Los primeros ensayos no idénticos se conservan como exploración, no como comparación causal de CPU. El ensayo forzado con dos procesos sobre el mismo disco fue invalidado explícitamente y no se usa.

La instalación SetupAPI previa devolvió éxito, pero GetDeviceCaps dio BITSPIXEL=1 y PLANES=4: **640x480x4**, no8bpp. La configuración y la presencia de Cirrus no prueban que sea el controlador activo. `display-watchpoints.json` define entradas de Cirrus, VGA y los tres sitios DIBENG, con máscaras de fixups y validación posterior de al menos32 bytes no reubicados. Cero coincidencias calificadas no demuestra que el módulo esté ausente.

`cirrus-pair/*/trace-results.json`, `mode8-pair/*/trace-results.json` y las capturas contienen la evidencia de excepciones. El registrador conserva las primeras128 ubicaciones distintas de #UD/#GP/#DF y el #PF dirigido a14F9, con ocho estados de instrucciones previas; los desbordamientos se declaran. No es una traza completa de todas las instrucciones ni de todos los #PF. Las diferencias de arranque deben distinguirse de una primera divergencia causal dentro del controlador. Véase `Cirrus-findings.json` para el estado final de controles y conclusiones, sin convertir un log truncado en una demostración exhaustiva.

Hasta acreditar controlador activo, profundidad, llamadas exitosas y ejecución DIBENG real, la frecuencia ponderable de09C3 es **desconocida**. Las ocho transferencias16bpp que fallaron en los ensayos VGA, los contadores sin correspondencia y los controles Cx486DLC no se convierten en beneficio del Am386. No se publica mejora global de Windows.

## Vetos y espacio

Se incorporó el veto de finalidad diagnóstica: una sustitución nominalmente UNSAT puede borrar la detección de un MUL defectuoso. La prueba de inyección se conserva en `veto-regressions.json`; es una reproducción metodológica de v56, no una rutina atribuida falsamente a Win9x. El análisis NE trata constantes reubicadas como desconocidas salvo vínculo/proveedor certificado. KRNL386 ordinal114=8 se verificó en los tres sistemas; no se asume AH=0 por los bytes sin cargar. No aparecieron casos del ejemplo concreto MOV AH,0 reubicado en las946 cachés revisadas. Los29871 contextos próximos a fixups y213 próximos a diagnóstico del inventario son vetos conservadores para revisión, no incidencias confirmadas.

No hay bytes nuevos reutilizables certificados, auxiliares reintegrados ni trampolines eliminados en R10b. Se mantiene XADD→CMPXCHG→BSWAP para la asignación posterior. El espacio de DIBENG NE no puede asignarse a KS/NIC PE. No se emplean frecuencias desconocidas como ceros ni como aprobaciones.

## Evidencia y reproducción

- `compact-proof.json`, `Pareto-DIBENG-09C3.json`: bytes, límites, demostración y cinco perfiles.
- `discovery.json`, `arithmetic-search.json`, `PE-hybrid-search.json`: inventario, propuestas, SMT, rechazos y alcance.
- `USE16-timing/*/results.json`, `hybrid-timing-r2/*/results.json`: PIT válido; `hybrid-timing/INVALID-MEASUREMENTS.json` excluye el intento defectuoso.
- `NMI-reachability.json`, `driver-writer-paths.json`, `kernel-contracts.json`: separación de evidencia real y modelo adversarial.
- `Cirrus-findings.json`, subcarpetas de pruebas y controles: discos iniciales, excepciones, capturas y aptitud de las frecuencias.
- `FINAL-VERIFICATION.json`: hashes de las tres ISO R6e, los dos HDD fuente y referencias R10.

Los scripts están en `source/`; requieren los paquetes preservados y rutas locales indicadas en `lab.py`. `compact_proof.py`, `veto_regressions.py`, `nmi_reachability.py` y `driver_writer_paths.py` regeneran pruebas locales. Los medidores rechazan sobrescribir resultados existentes; utilice una carpeta de revisión nueva y adapte O en una copia del código. Los lanzadores usan QT_QPA_PLATFORM=offscreen y CREATE_NO_WINDOW. Nunca ejecute dos instancias contra el mismo disco.

R10b no contiene una ISO modificada que regenerar. Para recuperar una R6e exactamente, use el almacén preservado sin reconstruir los CAB: `python recovery-20261203/recover_iso.py list --system 98fe` (o98se/me), después `restore --release <id exacto de la lista> --output <ruta nueva.iso>` y `verify --release <id>`. El restaurador conserva extents y metadata de arranque y comprueba el SHA256; no escriba sobre las ISO de referencia. Mantenga el almacén de blobs y layouts junto al script.

Fuentes primarias: [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm), [NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm), [ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm), [DDK VMM: NMI](https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/), INF y binarios originales identificados por hash en los informes. El DDK histórico establece el contrato; no reemplaza la validación de la implementación Me.
