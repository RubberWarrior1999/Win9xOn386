# Windows 9x R10d: checkpoint de investigación, contratos y mediciones

Fecha de este checkpoint: 2026-12-06T09:28:51.099959+00:00. La sesión empezó el 6 de diciembre de 2026 a las 05:51:30 UTC. Se trabajó en copias privadas, sin ventanas visibles. Las tres ISO R6e continúan intactas. No se instaló una nueva superoptimización de Windows ni se promocionó una ISO.

## Resultados concretos y comparación con R10c

| Indicador | R10c conservado | R10d ejecutado |
|---|---:|---:|
| Fases gráficas de FE | 8 | 12 |
| Parejas de matriz anterior | 49 | 49, payload idéntico salvo UID |
| Nuevos casos de fases 9–12 | 0 | 80 |
| Comparación exacta nueva | No en esta campaña | 655.360 píxeles BGR, cero diferencias |
| Objetos generados en la referencia elegida | 417 | 573 en FE-A3; 575 en FE-A1/A2 |
| Formas completas distintas de CFG | 116 | 177; 61 nuevas |
| #PF generados y reintentos completados | 25.810 | 25.897 en FE-A3 |
| Captura de contexto | Muestras por grupos | Todos los 25.897 eventos, sin pérdidas |
| Prototipos DF=0 compactos | 157 | 195 sobre FE-A2; no instalados |
| Bytes potenciales acumulados entre generaciones | 1.024 | 1.214; no son espacio persistente |
| Nuevas integraciones certificadas en Windows | 0 | 0 |
| Nuevos auxiliares/trampolines eliminados en Windows | 0 | 0 |

FE-A1/A2/A3 son ejecuciones nuevas; los análisis repetidos de R10c no se cuentan como nuevos arranques. FE-A1 y A2 tienen 575 objetos y el mismo contenido de sus 1.150 flujos de objeto/bitmap. FE-A3 utiliza el comparador de píxeles y produce 573 objetos: no se confunden esas poblaciones ni se suman como formas únicas. Los 195 prototipos pertenecen al análisis de FE-A2; las 248 oportunidades locales ponderadas de FE-A3 son sitios/chunks, no 248 prototipos completos.

## Campaña gráfica y prueba del comparador

Configuración FE: Am386 DX-40, 32 MiB, Cirrus GD5422 ISA, 640×480×8. Se confirmaron la profundidad real y las entradas a CIRRUS.DRV y DIBENG; el nombre de la tarjeta en la configuración del emulador por sí solo no se usa como evidencia del controlador activo.

Las fases 1–8 anteriores se conservaron. La fase 9 agrega 49 combinaciones de anchuras 1, 3, 7, 16, 31, 33, 65 y operaciones/orientaciones; la 10 añade seis rellenos con recorte y tres comparaciones de texto; la 11 ejecuta 16 transferencias pantalla/superficie cerca de cuatro fronteras de 64 KiB; la 12 añade seis repintados de ventanas STATIC superpuestas. Los 77 casos no textuales tienen un oráculo escalar; los tres de texto comparan dos rutas GDI y no demuestran independientemente el rasterizador de fuentes. Son cargas sintéticas ampliadas, no una colección de videojuegos ni una medida de aplicaciones representativa de todos los usos.

FE-A3 comparó todos los píxeles de 80 superficies completas de 128×64. El comparador produjo controles `[0,1,0,0]`: igualdad, un bit BGR alterado, restauración y cambio sólo de alfa ignorado. Hubo cero errores de API y cero diferencias BGR. Las 49 parejas antiguas conservan su regresión de payload/hashes; no se convierten retrospectivamente en una comparación píxel a píxel.

Evidencia: [resultados gráficos](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/graphics-analysis.json>), [calificación de CFG](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/generated-code-qualification.json>).

## Excepciones y bancos: contratos nuevos con alcance delimitado

FE-A3 capturó 12.842 fallos error 4, 12.843 error 5, 143 error 6 y 69 error 7. Los 25.897 regresaron primero al sitio original y completaron el reintento; no quedaron profundidades pendientes ni eventos descartados. Se conservaron GPR, DF y las banderas aritméticas materializadas en esos retornos. Se capturó también la página del operando antes del fallo en cada evento. Esto describe los binarios originales; no certifica automáticamente una secuencia transformada.

Las bases de DS/ES sí pueden cambiar legítimamente. El manejador empieza en `C00758C8h` en esta ejecución; calcula el banco a partir de CR2 y un inmediato mutable. En 25.875 eventos la rama de actualización satisface la relación observada. Los 22 restantes toman la salida de rango hacia el manejador anterior y mantienen las bases: entrar al encabezado de VFLATD no implica ejecutar su cambio de banco. El primer ensayo que impuso esa relación a todas las entradas quedó conservado como resultado negativo.

La ruta observada actualiza el inmediato de `SUB EAX,imm32` en `C00758D0h..C00758D3h`, escribe bytes de base de descriptor en `C0075E94h` y `C0075E97h`, recarga ES/DS y programa el puerto 3CEh, índice 9. Es código que se modifica a sí mismo: su inmediato es estado del selector y queda protegido contra propagación constante y reutilización como espacio libre. Estas direcciones son de esta captura, no offsets estáticos transferibles a otros sistemas.

Z3 demuestra separadamente la relación modular de apertura con base alineada a 64 KiB y sin desbordamiento lineal, y la codificación física de banco Cirrus bajo `bank<16`. Se conserva el contraejemplo banco 16: el campo de cuatro bits lo trunca. La cota matemática anterior de 4 MiB no constituye por sí sola un contrato físico de VRAM. Se mantiene el rechazo de ensanchar cuatro lecturas de byte a un DWORD que cruce una frontera de banco.

El archivo stock VFLATD tiene una plantilla candidata en objeto LE 1, offset 144h, archivo 744h..790h. Las instrucciones reales de los manejadores 4/5/7 están desensambladas a partir de sus ventanas ejecutadas. Falta demostrar toda la cadena de construcción/especialización y la propiedad del módulo dentro del VMM32 empaquetado; la semejanza con la plantilla no cierra esa obligación.

Evidencia: [todos los PF](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/full-PF-analysis.json>), [certificado finito de bancos](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/bank-event-certificate.json>), [rutas ejecutadas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/bank-contract/runtime-banked-handler-paths.json>), [relación condicional](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/banked-restart-contract.json>).

## Vida del objeto 19 y observadores de código

El observador v3 amplió la captura a todas las fases:519 cambios de ventanas iniciales y 3.900 operaciones REP de almacenamiento, sin descartes. Las 4.635 copias desde el objeto 19 tienen testigo de una de 209 limpiezas completas con la misma base y el mismo CR3 antes de la lectura. Se reprodujeron los dos teoremas compartidos sobre cobertura USE16 REP STOSD e independencia del código anterior; no se duplicaron sus archivos.

El cierre es local al instante de limpieza: los bytes escritos a cero dejan de depender de su contenido anterior. No demuestra todos los consumidores, alias, liberaciones, reentrada o caminos concurrentes posteriores. La versión v2 perdió 19 ventanas iniciales; v3 corrigió esa cobertura y preservó el resultado anterior. Ningún byte mutable se ha asignado a auxiliares persistentes.

Evidencia: [cobertura de las limpiezas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/zero-coverage-review.json>), [análisis temporal](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/runtime-buffer-contract-analysis.json>).

## SMT, modos y familias de cadenas

Se repitieron 246 consultas históricas con verificación separada de factibilidad: todos los dominios fueron SAT; 205 consultas de diferencia fueron UNSAT y 41 SAT, con los resultados anteriores reproducidos. Es una auditoría sobre evidencia histórica, no 246 nuevas pruebas de Windows. Los controles rechazan dominios contradictorios y prefijos LOCK/REP fuera de sus modelos específicos; el modelo distingue USE16/USE32 y overrides como FS.

El inventario R10d contiene 377 archivos SMT:326 UNSAT y 51 SAT en la reproducción final. Los SAT incluyen contraejemplos conservados; no son fallos que deban ocultarse. Los estados finales, las excepciones de operandos, la alcanzabilidad, los observadores y la concurrencia siguen siendo obligaciones distintas.

Se ejecutaron 816 controles de MOVS/LODS/STOS/CMPS/SCAS, anchuras 1/2/4, modos y direcciones 16/32, DF0/1, REP/REPE/REPNE y cuentas cero/no cero, contra una referencia escalar independiente y Unicorn existente. Los 816 estados finales de RAM/GPR/flags coincidieron; 672 trazas ordenadas coincidieron. En 144 casos CMPS, Unicorn notificó lecturas ES antes de DS: el orden queda abierto y no se atribuye a Windows ni se generaliza a MMIO. Se demostraron 12 invariantes modulares de punteros; se conservan contraejemplos de mitades superiores, cuenta cero, ZF inicial y solapamiento. No se ejecutó un trabajo nuevo de QEMU.

Las siete parejas del modelo local incluyen cinco con igualdad de estado final y contexto de fallo de operandos, y dos sesgadas con igualdad final pero contraejemplo excepcional en EDI. El candidato inverso de diez bytes sigue rechazado bajo el contrato completo. Los 40 sitios DF=1 anteriores no se convierten en 40 sustituciones aprobadas.

Una ROM de 32 píxeles ejecutó los cuerpos completos original/STOS compacto en Am386 y DX2, bajo cuatro posiciones junto a una página ausente. En cada CPU hubo ocho fallos/reintentos emparejados, marcos completos iguales, 32 píxeles exactos y guardas intactas. Es Ring0/RAM: Ring3, MMIO, COW y Windows requieren sus propias pruebas. Las revisiones negativas r1/r2 del instrumental se conservaron; la r3 inicializa idénticamente la futura pila del marco de excepción.

Evidencia: [auditoría histórica](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/verifier-audit.json>), [modelo y controles](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/model-domain-review.json>), [cadenas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/string-family-contracts.json>), [ROM Am386](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/fault-boundary-r3/386/results.json>), [inventario SMT](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/proof-inventory.json>).

## DIBENG aritmético: bytes, offsets y Pareto

En los tres módulos stock, segmento NE 1:09C3h corresponde al offset de archivo 1003h; segmento3:2194h al 3B74h. Esos offsets de archivo sólo son válidos para los SHA enumerados en el manifiesto. No hay fixups solapados en las dos ventanas; esto no demuestra la ausencia de entradas indirectas ni observadores.

| Sitio/variante USE16 | Bytes | Longitud |
|---|---|---:|
| 1:09C3 original NEG/IMUL6/ADD | `F7D8 6BC006 03F0` | 7 |
| Compacta IMUL−6/ADD | `6BC0FA 03F0` | 5 |
| Rápida NEG/ADD/LEA/ADD | `F7D8 01C0 678D0440 03F0` | 10 |
| 3:2194 original MOV/AND/CMP | `668BF0 6681E6000000E0 6681FE000000C0` | 17 |
| Compacta MOVimm/AND/CMP | `66BE000000E0 6621C6 6681FE000000C0` | 16 |
| Exacta C7 MOVimm/AND/CMP | `66C7C6000000E0 6621C6 6681FE000000C0` | 17 |

Z3 demostró los registros completos y las banderas finales de las dos alternativas de 09C3 para todos los valores de entrada. La aritmética es módulo2^16; las mitades superiores se conservan y ADD SI, AX vuelve a definir las banderas finales. No se exige que EAX tenga su mitad superior a cero para la LEA truncada a AX. Escribir sólo cinco bytes sobre siete dejaría ejecutar el ADD antiguo restante: se necesita reconstrucción o compactación certificada, que no se ha instalado.

Las alternativas de 2194 también tienen igualdad final demostrada. La forma C7 conserva el final del bloque y la posición del CMP, aunque cambia una frontera interna. La flexibilización de TF/#DB del perfil Performance no elimina las obligaciones de entradas, lecturas de código o recuperación.

El manual Intel da9–14 ciclos para IMUL registro con inmediato8 y describe terminación anticipada; NEG/ADD/LEA tienen costes base separados. Para estas constantes, el cálculo documental base da13 ciclos al cuerpo original de 09C3, 11 al compacto y 8 al rápido, antes de costes adicionales de prefijos/búsqueda y del modelo de memoria. No se usa ese cálculo como medida física ni para sustituir la medición del cuerpo completo. [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm),[NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm),[ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm),[LEA](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LEA.htm).

Evidencia: [sitios de los tres sistemas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/arithmetic-sites-three-systems.json>), [IMUL/ADD+LEA](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/ADD-LEA-USE16-proof.json>), [alternativas2194](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/DIBENG-2194-encoding-proofs.json>).

## PIT: resultados de cinco perfiles independientes

La serie aceptada es `timing-common-caller-r2`. Conserva dirección y bytes del llamador entre variantes, alineación nativa0 para2194 y 3 para09C3, cuerpo USE16 real, preparación idéntica, controles A/A, órdenes ABBA/BAAB y desenrollados1/4/16. La captura y los controles funcionales quedan fuera del tiempo medido. Se mantienen todos los valores y rangos empíricos; no son intervalos de confianza estadísticos.

La tabla muestra ciclos ahorrados por operación con desenrollado16 en el intérprete de 86Box; un valor negativo indica regresión. No es rendimiento de hardware físico ni una mejora medida dentro de Windows.

| CPU | IMUL ×−6 compacto | ADD+LEA rápido | 2194 compacto16 | 2194 C7 exacto17 |
|---|---:|---:|---:|---:|
| Am386 DX-40 | 2.0011 | 6.1261 | 0.0000 | -1.9970 |
| Intel 486DX2-66 | 0.9958 | 9.9988 | 0.0000 | 0.0000 |
| Intel DX4-100 | 1.0026 | 10.0056 | 0.0000 | 0.0000 |
| Am5x86-133 | 1.0094 | 9.9851 | 0.0000 | 0.0000 |
| Am5x86-160 experimental | 1.0149 | 9.9851 | 0.0000 | 0.0000 |

La compacta IMUL−6 y la rápida ADD+LEA permanecen en Pareto: tamaño frente a velocidad. En Am386, la rápida varía aproximadamente6, 1–8 ciclos según desenrollado/contexto. La compacta2194 ahorra un byte potencial pero no ciclos reproducibles en la disposición corregida; C7 pierde aproximadamente dos ciclos en Am386. No se presenta ya como un ahorro Windows de dos ciclos.

Las series de cadenas confirmaron aproximadamente un ciclo favorable para LODS inverso en Am386 y una regresión de tres en 486. STOS inverso depende de alineación: con destino no alineado mejora en Am386 pero empeora en 486; alineado mejora en ambos. El candidato sesgado tiene ventajas locales de tiempo pero mantiene el veto excepcional. Las series exploratorias con preparación dentro del cuerpo, las disposiciones anteriores y el error de solapamiento captura/contador de la primera serie common-caller están conservados y separados de esta tabla.

No se encontró el código privado Server2003v64; se implementaron los controles solicitados usando las referencias disponibles. No se afirma haber ejecutado el instrumental exacto de esa otra investigación.

Evidencia: [catálogo90 filas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/cost-catalogue.json>), [datos Am386 aceptados](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/timing-common-caller-r2/386/results.json>).

## Frecuencias y selección de trabajo

FE-A3 registró 573 objetos, 3.541 copias, 1.189 copias de recetas, 575 entradas desde fuera del objeto y 12.065 entradas contando retrocesos del bucle. Los 2.341.152 intentos se reconcilian con 2.315.255 instrucciones/REP completados y 25.897 abortos; no hubo REP parciales pendientes. Los contadores de generación no se confunden con ejecuciones.

La forma más frecuente aporta456.980 completadas, aproximadamente19, 74% del total, y 25.640 abortos. Las oportunidades locales trasladadas mediante hashes de CFG completos suman12.898 comienzos STOS y 3.104 LODS completados. Esto prioriza el cierre de sus contratos, no autoriza multiplicar una ganancia ROM de otra forma por esos conteos.

El sitio DIBENG3:2194 tuvo523 entradas calificadas en FE-A3, 527 en FE-A2 y 285 en Me-A1. No se calificaron entradas1:09C3 en estas cargas; un cero de cobertura no demuestra que sea inalcanzable. Falta medir con precisión el coste de generación/compactación/selección y su amortización antes de instalar un optimizador dinámico.

Evidencia: [prioridades dinámicas](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/generated-frequency-priorities.json>), [sitios calificados](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/qualified-site-frequencies.json>).

## FE, SE y Me: resultados separados

Los tres constructores que seleccionan DIBENG stock se revalidaron por hash, 21 segmentos, tablas de entradas, fixups y coherencia fastload. FE/SE usan SHA `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`; Me `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`. Se conservan los 1.580 bytes de cola, 58.784 de fastload y 251.072 de diferencia de archivo como categorías estructurales anteriores, no como RAM ahorrada ni reducción comprimida de ISO medida.

FE completó la campaña indicada. Me-A1 arrancó con DIBENG stock y completó12 fases y 80 hashes, cero errores API, pero en VGA640×480×4 bpp. Se calificaron907 entradas VGA.DRV y 285 DIBENG3:2194; el capturador de generación dependiente del cargador FE no registró objetos en Me y eso no significa que DIBENG no se ejecute.

Me-A2 falló en DIF_INSTALLDEVICE con error 2. Me-A3 falló al abrir la clave del dispositivo con error 13. Me-A4 creó esa clave mediante SetupDiCreateDevRegKeyA, aplicó la sección original del INF y reinició; el registro guardó modo 8 pero la pantalla continuó4 bpp. Me-A5 reintentó la instalación de clase después de esa creación y volvió a error 2; la clave de software anterior fue retirada por el instalador fallido. Se conservan logs, árboles CREG vivos y checkpoints de cada estado. No se declaró fallo de Windows ni se vaciaron arbitrariamente ConfigFlags, PTE o políticas de firma. La causa exacta del archivo/estado ausente sigue abierta; el aviso certclas.inf no demuestra por sí solo ser la causa.

SE no tiene disco instalado retenido disponible; el usuario confirmó que no lo conserva. Recibe auditoría estructural y de bytes, no una prueba de arranque inventada. No se descargaron medios ni se reconstruyó una instalación histórica. Los cierres de emulador no se presentan como apagados limpios de Windows ni como estabilidad prolongada de una variante nueva.

Evidencia: [auditoríaNE](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/stock-NE-constructor-audit.json>), [Me VGA](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/me-A1/results.json>), [último intento Me](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/me-A5/results.json>), [configuración Me](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/me-A5/configuration-audit/live-display-registry.json>).

## Instrumental, conservación y libros de espacio

Se crearon tres observadores privados cambiando sólo su unidad automation.c; se enlazaron los objetos disponibles, sin editar núcleos de CPU. v1 guardaba flags aritméticos lazy sin materializar y no se usa para certificarlos; v2 añadió lectura pura materializada y páginas previas; v3 amplió la vida observada del búfer a todas las fases. Cada ejecución conserva el hash del ejecutable. Los UID únicos y el buzón firmado se comprueban independientemente del CR3 actual; las fases diagnósticas98/99 no constituyen por sí mismas prueba de actividad del invitado. La comunicación del ensayo escribe sólo sus comandos de buzón; no se alteraron manejadores, PTE ni código Windows para suprimir fallos.

La caché por contenido redujo el análisis de 573 objetos de 8.687 s a 2.150 s medianos, aceleración 4.04× en ABBA/BAAB con concurrencia anfitriona registrada. Redujo decodificaciones573→307 y comprobó el resultado completo idéntico, con 707 aciertos de contenido en el control operativo. Modo, raíces, base, presupuesto y versión del decodificador forman la clave. Se conservan hashes por objeto y todas las comprobaciones de entradas; no se cacheó una aprobación SMT eliminando obligaciones.

Los 1.214 bytes acumulados de prototipos dinámicos no son1.214 bytes residentes libres. Se mantienen independientes de los 609 bytes anteriores protegidos de ACPI/1394BUS y de las expansiones de DIBENG. Hay cero bytes persistentes nuevos certificados, cero asignados, cero auxiliares reintegrados y cero trampolines eliminados en Windows durante R10d. La asignación de XADD y CMPXCHG, seguida de BSWAP, carece todavía de destinos persistentes certificados; los bytes de otros módulos o generaciones no son recursos intercambiables. Las seis reintegraciones CMPXCHG anteriores de KS/NIC1394 mantienen sus obligaciones de escritores, NMI, atomicidad y recuperación; no recibieron una nueva certificación global en esta sesión.

Se preservaron contraejemplos, resultados negativos y referencias. La verificación final comparó15 archivos de referencia, incluidas las tres ISO y los discos fuente, y dos archivos Strict comprimidos, que se descomprimieron incrementalmente sólo hacia SHA-256. Todos coinciden; no se restauraron imágenes Strict eliminadas. No se reconstruyeron cadenas CAB/ISO en R10d: su verificación histórica no se cuenta como una extracción nueva.

Evidencia: [medición del instrumental](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/tool-cache-benchmark.json>), [control operativo](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/windows/fe-A3/cached-qualification-control.json>), [conservación](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/reference-preservation.json>), [biblioteca17 contratos y SCC](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/contract-library.json>).

## Almacenamiento y coordinación

GB son10^9 bytes. Espacio SSD inicial:68.772 GB; final de este checkpoint:82.635 GB; mínimo observado:68.772 GB. Crecimiento neto del proyecto:1.432 GB; máximo observado por muestreo:1.805 GB. El aumento del espacio libre global refleja también otros proyectos y no se atribuye a una limpieza propia.

Se aplicaron guardas antes de imágenes/capturas y periódicamente durante las VM: reserva10 GB, presupuesto5 GB, prohibición de nuevas imágenes/trazas extensas por debajo de 35 GB y análisis de bajo consumo a 25 GB. Diez controles de frontera pasaron sin asignar imágenes de prueba. Por debajo de la reserva se permite únicamente análisis sin crecimiento; no se obliga a detener las matemáticas por actividad externa.

Se mantuvo como máximo una VM Windows y dos ROM pequeñas de manera simultánea, a prioridad baja. Sólo quedan dos discos privados completos de esta sesión, FE-A3 y Me-A5. Los estados previos se conservan como deltas zlib de 64 KiB contra fuentes congeladas; cada reconstrucción se comparó byte a byte y por hash antes de reutilizar el archivo privado. Los objetos y bitmaps repetidos se almacenan por contenido con verificación de todos los flujos. No se creó un ZIP de documentación con imágenes o RAM duplicadas.

| Archivos nuevos mayores | Bytes asignados |
|---|---:|
| `windows\fe-A3\disk.img` | 511,115,264 |
| `windows\me-A5\disk.img` | 509,607,936 |
| `emulator-v2\app\86Box-win9x-profiler.exe` | 56,156,160 |
| `emulator-v3\app\86Box-win9x-profiler.exe` | 56,156,160 |
| `emulator\app\86Box-win9x-profiler.exe` | 56,152,064 |
| `emulator\app\libicudt78.dll` | 33,124,352 |
| `windows\fe-A3\buffer-rep-stores.json` | 9,768,960 |
| `emulator\app\Qt5Gui.dll` | 7,274,496 |

Los tamaños finales exactos, el pico muestreado y su fecha están en [consumo](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/storage-summary.json>); no se afirma un máximo continuo no observado.

## Cola y decisiones restantes

Se cerraron las regresiones finitas de FE, los retornos originales capturados, la relación de banco por rama, los límites estructurales de tres NE, la aritmética local y los controles indicados. La biblioteca distingue contratos locales, condicionales, finitos y globales abiertos; una SCC no es una prueba.

Siguen abiertos: propiedad/construcción completa de VFLATD, consumidores y alias globales del objeto 19, todas las entradas indirectas, concurrencia/reentrada, recuperación Ring3 de cada variante, selección nativa486 de una integración nueva, coste de generación, Me con Cirrus y SE en ejecución. El cierre de esas obligaciones precede a instalar un candidato. No se promocionaron los 195 prototipos ni se atribuyó estabilidad de los originales a ellos. La mejora de rendimiento Windows de la nueva variante permanece sin medir.

La cola y los checkpoints conservan hipótesis, resultados, cierres y bloqueos. [Cola persistente](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/queue.json>), [recetas de reproducción](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/REPRODUCTION.md>).
