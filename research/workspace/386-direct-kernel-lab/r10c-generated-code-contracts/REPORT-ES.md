# R10c: contratos de los bloques generados y recorridos inversos

Esta continuación conserva las ISO R6e, las referencias estrictas comprimidas, los discos retenidos después de la limpieza y los binarios de las revisiones anteriores. Se creó una única copia instalada de FE para el nuevo observador, sin ventana. Las nuevas transformaciones siguen siendo hipótesis/prototipos; no se aplicaron al código de Windows ni a las ISO.

## Resultado de la repetición

Las ocho fases terminaron con cero errores de API. El informe firmado de 49 parejas BitBlt/StretchBlt coincide byte a byte con la comparación corregida anterior, excluyendo sólo el identificador de ejecución. Se capturaron 417 bloques completos y 116 formas distintas de código. Su multiconjunto de instrucciones, bytes y destinos internos coincide con el anterior; no hubo instrucciones observadas fuera del CFG ni ventanas de búsqueda modificadas. El sondeo dirigido no observó BSWAP/XADD/CMPXCHG/CMPXCHG8B/INVLPG/CPUID en la ejecución Am386. No es una certificación de toda la ISA.

La ejecución pertenece a FE, Am386 DX-40, 32 MiB, Cirrus GD5422 ISA y 640×480×8. SE y Me sólo reciben las comprobaciones estructurales indicadas; no se inventan perfiles de Windows para ellos. No se comparan los tiempos globales de Windows como una mejora: el observador modifica el coste del anfitrión y la planificación puede variar.

[Runtime analysis](runtime-buffer-contract-analysis.json), [complete-code qualification](generated-code-repeat-qualification.json).

## Quién lee el búfer y cuándo

Los consumidores son `CIRRUS.DRV`, segmento 3, offsets `3065h` (`F3 67 A5`, REP MOVSW) y `306Ah` (`F3 67 A4`, REP MOVSB), en código USE16 con direcciones de 32 bits. Sus ventanas cargadas coinciden con el archivo instalado completo, SHA-256 `0e1db781c56d10477618922c95c03c29a8bc7d5e9b0d474d715e3a67530504b6`. El origen es el alias de datos del objeto 19 de DIBENG; el destino utiliza páginas físicas A1000h–A4000h de la apertura de vídeo. No se trata la VRAM como RAM ordinaria en las demostraciones.

Las 4.635 lecturas están precedidas por 209 limpiezas completas de DIBENG, segmento 4, `09ABh`: `F3 66 AB`, REP STOSD con **DI/CX de 16 bits**, EAX=0 y DF=0. Cada rango leído queda cubierto por una limpieza posterior a su generación y anterior a su copia. Se verifican finalización, límites sin envolvimiento y conservación de las mitades superiores de EDI/ECX.

Z3 demuestra que cada byte leído pertenece a una iteración de la limpieza y que su valor en ese límite es independiente tanto de la imagen antigua de código como de la compactada. Así quedan resueltas estas coincidencias de código como datos en la carga observada. Las 50 coincidencias anteriores que tocaban instrucciones eran un único byte `00`; no prueban una lectura semántica de código activo.

Se registraron 122 primeros cambios de una ventana de 64 bytes, sin desbordamiento del registro. Incluyen reescrituras normales del generador y limpiezas del búfer; no todos son el comienzo de una época de datos. El registro `previous_opcode_completed` significa que el callback no vio aborto; una porción REP no implica por sí sola la finalización completa. Para certificar limpiezas se utilizan los registros REP completos, no ese bit.

Esta prueba no autoriza almacenar auxiliares persistentes en los bytes recuperados: el objeto sigue siendo mutable y se sobrescribe. Tampoco cierra llamadores no ejecutados, todos los alias físicos ni flujos de datos intermedios arbitrarios. Los 609 bytes de ACPI/1394BUS siguen separados, sin recertificación global ni reutilización nueva.

[Qualified owner](copy-consumer-owners.json), [temporal/page evidence](copy-lifetime-page-provenance.json), [Z3 reset proof](zero-fill-code-observer-proof.json).

## Excepciones reales

Los 25.810 callbacks de opcode abortados de esta nueva ejecución coinciden exactamente con 25.810 #PF del código generado. Los 25.810 reingresos al sitio correspondiente completan su opcode, sin reintentos abortados ni registros pendientes reemplazados. Hay 50 grupos; los 50 pares de contexto conservados mantienen los ocho GPR y el CR3. Son muestras por grupo, no una captura completa de registros de cada fallo.

| #PF error | Events |
|---|---:|
| 4 | 12820 |
| 5 | 12821 |
| 6 | 112 |
| 7 | 57 |

Los errores incluyen páginas ausentes y protección de lectura/escritura en modo usuario. Las PTE antes/después y las instrucciones están en el JSON. Los reingresos no se presuponen universalmente la primera vuelta desde el manejador; el contador y los pares preservados apoyan la recuperación observada. No se etiqueta automáticamente un fallo de protección como COW ni se afirma haber identificado todo el código del manejador.

El diseño de VFLATD para vídeo por bancos es una explicación compatible con los cambios de mapeo observados. Microsoft documenta que un acceso que atraviesa dos bancos mutuamente excluyentes puede provocar fallos repetidos; por ello no se fusionan accesos de byte en una lectura desalineada de DWORD sólo porque coincidan los valores en RAM. [Fuente de Microsoft](https://devblogs.microsoft.com/oldnewthing/20040827-00/?p=38033).

El registro anterior contenía 25.806 abortos y filtraba la mayoría de #PF. No se cambian retrospectivamente esos resultados: la nueva ejecución tiene cuatro fallos más, el mismo total de 1.798.228 opcodes completados y el mismo multiconjunto de bloques.

## Recorridos inversos y nuevo candidato

La búsqueda se amplió a MOV+SUB con DF=1, conservando las pruebas de estado completo y puntos de fallo de operandos. Los 157 prototipos previos siguen teniendo DF=0 y no contienen cambios síncronos de DF ni llamadas opacas en su CFG. No aparecen aprobaciones nuevas al sustituir directamente las variantes de dirección inversa.

Hay 40 escrituras en 20 bloques DF=1 con `ES:[EDI-3]` seguido de `SUB EDI,4`. STOSD escribe en `ES:[EDI]`, de modo que hace falta un ajuste del puntero y una prueba del bloque completo. La igualdad de valores de cuatro cargas de byte con un DWORD sí se demuestra; se rechaza su fusión porque cambia anchura, orden y comportamiento ante fronteras de bancos.

Hipótesis de tamaño exacto, en un contexto donde el ADD final establece las banderas:

```asm
; original: 10 bytes
MOV ES:[EDI-3],EAX   ; 26 89 47 FD
SUB EDI,4            ; 83 EF 04
ADD ESI,8            ; 83 C6 08

; alternative: 10 bytes, DF=1
LEA EDI,[EDI-3]      ; 8D 7F FD
STOSD                ; AB
LEA EDI,[EDI+3]      ; 8D 7F 03
ADD ESI,8            ; 83 C6 08
```

Z3 da UNSAT para la diferencia a la salida normal y SAT para la igualdad estricta del contexto de fallo: EDI está sesgado en -3 al escribir. La dirección efectiva, segmento y anchura del operando son iguales. Otra prueba demuestra la relación de reinicio **si** el manejador preserva el estado y es transparente respecto al EDI temporal y al opcode. Las muestras de Windows no demuestran esa propiedad para todos sus caminos. La variante sigue sin aprobarse; también faltan observadores de código y fallos de búsqueda de instrucciones.

Los 40 sitios son hipótesis para ajuste de punteros, no 40 aplicaciones listas de esta secuencia exacta: no se ha probado que todos tengan el ADD de cierre requerido. No se añaden CLD/STD ni selectores por operación. La ruta nativa del 486 permanece intacta.

[Directional catalogue](directional-superopt/directional-analysis.json), [reverse sites](reverse-direction-candidates.json), [exact10 proof](biased-store-exact10-proof.json), [conditional restart relation](biased-restart-relational-proof.json).

## Medidas independientes por CPU

Ciclos aproximados ahorrados en el modelo de 86Box; positivos favorecen la alternativa. Dieciséis muestras alternadas AB/BA de 1.000 llamadas por secuencia, USE32, DF=1. Los ejemplos con cambio de flags se miden como costes, sin aprobar su sustitución aislada. La variante de 10 bytes usa EDI=82003h para que ambas escrituras tengan la dirección alineada 82000h. Las primeras medidas de 13 bytes incluían una LEA común; la repetición de 10 bytes elimina esa preparación del cuerpo y confirma la diferencia.

| CPU profile | Reverse LODS32 | Reverse STOS | Exact10 biased store |
|---|---:|---:|---:|
| 386 (40.00 MHz) | 1.01 | 5.97 | 1.99 |
| dx2 (66.67 MHz) | -2.96 | 1.96 | 0.00 |
| dx4 (100.00 MHz) | -3.02 | 1.93 | 0.00 |
| am5x86 (133.33 MHz) | -3.02 | 2.01 | 0.00 |
| am5x86_160 (160.00 MHz) | -3.08 | 2.01 | 0.00 |

El candidato exacto pasa de 2236 a 2176,5 ticks PIT medianos por muestra en Am386: aproximadamente dos ciclos por llamada. No ofrece ahorro medido en los perfiles 486. El coste base predecodificado documentado del 386 es 6 frente a 10 ciclos para este cuerpo, excluyendo búsqueda, prefijos y sistema de memoria; no se presenta el ahorro del intérprete como un resultado del manual ni de hardware físico. No hay una mejora nueva medida de Windows.

[PIT results](measurements-summary.json); [Intel MOVS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOVS.htm), [Intel exception/restart rules](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s09_08.htm).

## Constructor de DIBENG y espacio

Para FE, SE y Me, el DIBENG privado reconstruido conserva todos los payloads originales, tablas de fixups y tabla de entradas. Sólo mantiene la expansión vetada y metadatos de carga. Comparado con elegir el archivo original completo, conserva 1.580 bytes de cola en el segmento 5, 58.784 bytes adicionales de área fastload y 251.072 bytes más de archivo. Son tamaños estructurales respecto a la copia privada reconstruida; no son ahorros medidos de RAM residente ni del tamaño comprimido de una ISO.

Se prepararon tres candidatos de constructor que seleccionan el archivo original byte a byte, conservando sus rutas 386 y BSWAP nativas. El candidato FE coincide con el módulo de esta prueba y con referencias anteriores. SE/Me sólo tienen validación estructural. No se certifica con ello que cualquier llamada indirecta o consulta del límite ampliado sea irrelevante: no se reutiliza la cola ni se promociona una ISO.

[Payload/fixup comparison](retired-DIBENG-helper-expansion.json), [constructor candidates](constructor-candidates.json).

## Reproducibilidad, instrumental y límites

El primer lanzamiento dentro del entorno restringido no creó el servidor de automatización. El disco privado conservaba su SHA-256 inicial. Se guardó la evidencia y se preparó otro identificador; el lanzamiento fuera de ese aislamiento terminó la prueba. Es un intento inválido del instrumental, no un fallo de Windows; no se atribuye una causa de arranque más específica sin pruebas.

Los generadores y ROM de `source/` producen las capturas y medidas. `prepare_contract_trial.py` clona el FE retenido, cambia el identificador del benchmark, limpia su archivo de resultados y copia CFG/NVR. `build_contract_observer.py` recompila sólo automatización privada con los mismos objetos de CPU/excepciones. `contract_controls.py original-am386` ejecuta ocho fases ocultas. Las comprobaciones se reproducen con los analizadores, `prove_zeroed_buffer_epochs.py`, `check_prototype_preconditions.py`, `prove_biased_store.py`, `prove_biased_restart_relation.py` y `qualify_new_generated_code.py`. Para las medidas: `directional_recipe_timing.py CPU` y `bare_biased_store_timing.py CPU`, con CPU `386`, `dx2`, `dx4`, `am5x86` o `am5x86_160`.

Los scripts rechazan reutilizar ensayos; para una repetición, utilice otra carpeta raíz privada y adapte la constante O en sus copias. Requieren el árbol de trabajo conservado, Python, las dependencias Z3/Capstone y el compilador/86Box ya existentes; el ZIP documental no contiene instalaciones de Windows, emuladores ni discos. Las ROM son pruebas sin HDD de Windows. No se volvieron a crear las 114 imágenes borradas: sólo una nueva copia instalada y los pequeños disquetes de estos bancos.

Las referencias históricas contienen 14 comprobaciones pero una repite el ejecutable: son 13 contenidos históricos únicos. La verificación actual elimina esa duplicación y comprueba también los medios retenidos, utilizando las referencias estrictas descomprimidas en memoria. El informe actual prevalece sobre expectativas de rutas borradas de los informes antiguos.

Quedan por cerrar: todas las entradas indirectas y llamadores no ejecutados; el contrato completo del manejador para estados relacionados; fallos de búsqueda y COW de la variante optimizada; coste de generación; aplicación, instalación y estabilidad de las variantes en los tres sistemas. Los perfiles del 486 conservan sus originales cuando no hay mejora.

[Preserved references](reference-preservation.json), [cleanup and exact recovery](../cleanup-20261204/README-ES.md), [prior family](../r10b-sign-hybrid-audit/SUPEROPT-ES.md).
