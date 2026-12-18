# Windows Me historial completo del parche y recuperación de ISO

La imagen de instalación conservada es **R6e experimental**. Esta guía reúne instrucciones, offsets, rutas de CPU, límites y recuperación hasta R9, al 3 de diciembre de 2026. Los informes históricos conservan sus afirmaciones y fechas originales; la retención actual se define en el informe de limpieza de esta carpeta.

## Medios conservados

ISO: `Windows Me - 386 ISA R6e experimental.iso`, 454100992 bytes. SHA-256: `d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a`.

Último HDD de pruebas instalado disponible: `C:\Users\user\Downloads\386-direct-kernel-lab\r6\bench\me-glustrict-1\disk.img` (528482304 bytes), SHA-256 `197984f9e1670e8771fc61397828e0a669f14b91a25509995f48292a484e7ad4`.

Me necesitó las reparaciones por etapas de VMM/NTKERN y componentes de usuario, comprobación AC real y nombre automático en SYSDM. Los fallos de MSINFO32 se investigaron como errores de componentes/instrucciones, no como problemas resueltos cambiando una etiqueta del registro. El HDD conservado es un clon de validación GLU y puede contener instrumentación diagnóstica.

La ISO no es el HDD. Regenerar el medio de instalación no recupera datos ni estados guardados de los discos antiguos borrados. Los discos FE/Me conservados no representan una instalación R6e nueva completa.

## Selección de CPU y semántica de compatibilidad

El fallback está destinado al 386. Se prueba y restaura EFLAGS.ID antes de ejecutar CPUID. La hoja 1 utilizable con familia 4 o superior selecciona las instrucciones nativas; sin CPUID o sin una firma utilizable, EFLAGS.AC distingue el 386 del 486. Un 486 sin CPUID utiliza la ruta nativa. La prueba temporal de AC alinea la pila y restaura ESP, registros y flags. Una etiqueta del registro con el nombre de CPU no decide la ruta.

Las instrucciones originales BSWAP, XADD y CMPXCHG siguen disponibles en las rutas compatibles del 486 y superiores. Esto no significa que todos los bytes de esas CPU sean originales: las sustituciones aritméticas portables de VGA se aplican sin selector. R6 lleva algunas decisiones frecuentes a la inicialización del módulo; no elimina todos los selectores por operación del sistema.

El fallback de BSWAP utiliza intercambios de bytes y rotaciones nativas del 386, conservando los flags necesarios; por ejemplo PUSHFD / XCHG byte bajo,byte alto / ROL registro,16 / XCHG byte bajo,byte alto / POPFD. Se usa un trampolín cuando los dos bytes originales no permiten alojar la secuencia. La igualdad final de registros no basta para fusionar BSWAP: un fallo intermedio de memoria puede revelar otro estado.

XADD solo se convierte en un LOCK ADD individual cuando se demuestra que no se utiliza el valor anterior devuelto. Un desplazamiento cero explícito permite ocupar el tamaño original: F0 0F C1 01 33 C0 pasa a F0 01 41 00 33 C0 en el retorno seleccionado de WBEM. Los demás casos reconstruyen el resultado antiguo/nuevo y los flags. En kernel, PUSHFD/CLI y su restauración conservan IF de entrada, también IF=0; no se utiliza STI incondicional. No se introduce CLI en modo usuario.

CMPXCHG es condicional. Un bucle de intercambio fijo solo admite XCHG cuando lo permiten el algoritmo completo, el valor devuelto, los flags de éxito y la concurrencia. Algunos bucles admiten LOCK INC/DEC/ADD/SUB/AND/OR después de analizarlos completos. KERNEL32 InterlockedExchange ya usa XCHG y se conserva. No se convierte la API general InterlockedCompareExchange en un intercambio incondicional. CMPXCHG8B conserva la semántica completa de 64 bits; INVLPG no recibe una nueva asignación de optimización R6–R9.

Los atajos protegidos del kernel tienen un contrato de un procesador y RAM ordinaria. Las pruebas no certifican NMI, DMA, MMIO, SMP ni manejadores arbitrarios de fallos de página. Los atajos RT con IF=0 no se suponen válidos con IF=1: esa ruta conserva las cargas y condiciones originales y protege cada actualización condicional. Estas condiciones también se mantienen en la investigación de máximo rendimiento.

## Etapas y recuentos con su alcance

Primero se modificó la comprobación del instalador y después las instrucciones incompatibles y los fallos de registro de componentes. SYSDM recibió detección real, sustituyendo una etiqueta temporal del registro. Se corrigió la comprobación AC de Me para no fabricar un resultado 486. SE necesitó nueve DLL, reparaciones MSXML/MSJAVA y recuperación de paquetes Java tras fallos de copia SYSDM/CAB y de registro. Los informes históricos conservan los avisos, bytes, auxiliares e intentos registrados.

El inventario histórico de Me cuenta 72 instancias incompatibles: 41 CMPXCHG, 16 XADD y 15 BSWAP, incluida una preventiva de MSJAVA. Distingue las instrucciones originales de entrada, el instalador y el código auxiliar. Se registraron dos líneas de instalación nueva de Me y catorce etapas del sistema; no se inventa un total de reinicios manuales. Son recuentos históricos, no el total actual después de ampliar los controladores.

El selector CPUID v2 reemplazó al primero, que también enviaba al 486 al fallback. R2 amplió BSWAP y los casos de intercambio/suma seguros. R3 integró 55 binarios actualizados entre los tres sistemas y atendió 1.570 BSWAP originales, incluidas conversiones previas. R4 añadió trece alternativas de bucles del kernel en cinco binarios: cuatro LOCK OR, seis LOCK SUB, dos LOCK ADD y un LOCK AND. Son trece bucles; no trece opcodes CMPXCHG genéricos eliminados.

R5 añadió 63 sustituciones del mismo tamaño SHL registro,1 → ADD registro,registro en VGA.DRV por sistema, 189 en total, y cuatro caminos CAS en RT.SYS de Me. La prueba de VGA exige que todos los sucesores decodificados sobrescriban AF antes de observarlo; una sustitución arbitraria no cumple esa condición. Coinciden los flags definidos CF/OF/SF/ZF/PF y se conservan los accesos a memoria y puertos. Las variantes MINI del instalador no cambian. La referencia Intel ahorra un ciclo de ejecución por sustitución ejecutada; no demuestra un porcentaje de mejora gráfica global.

R6–R6e añadieron tres sitios GLU x5→LEA por sistema durante la carga, dieciocho desvíos de selector evitados en 1394BUS por sistema, una reintegración del cuerpo de ACPI por sistema y una reintegración WBEM mediante LOCK ADD del tamaño exacto por sistema. Entre los tres son seis reintegraciones y 54 selectores evitados: 72 aristas frecuentes menos. No son 72 cuerpos de trampolín borrados. La inicialización BSWAP/ACPI reutiliza 1.524 bytes del espacio reservado por su productor sin aumentar esos seis módulos. La compactación de imports recupera 24.576 bytes frente a prototipos R6 anteriores, no frente a los originales de Microsoft.

R6e retira dos propuestas GLU x3 por sistema porque sus flags podían observarse antes de un fallo de memoria; conserva solo los tres sitios x5. Se detectó que R6b contenía CAB de R6 sin actualizar y se sustituyó esa revisión. Sus imágenes anteriores son instantáneas de investigación identificables, no versiones recomendadas.

R7 auditó excepciones y depuración. R8 estudió LEA, MOV/MOVZX, 0x66/0x67 y cómo distinguir código de tablas de saltos. R9 añadió una línea independiente de máximo rendimiento, modelado de registros completos/parciales, síntesis acotada, caché normalizada de pruebas y mediciones PIT por CPU. R9 permite cambiar la traza TF/#DB original, pero mantiene las condiciones funcionales, atómicas, de memoria y de excepciones. Ninguna optimización nueva R7/R8/R9 se integró en las ISO R6e activas.

La pasada prioritaria acotada R9 revisó 13 hashes de módulos y obtuvo 124 alternativas únicas con prueba local UNSAT. Sus 229 filas de medición incluyen controles aislados, no rendimiento de Windows. El candidato USE16 de DIBENG reduce 17→16 bytes y ahorra unos 2,011 ciclos del intérprete por llamada en el Am386, con empate en DX2/DX4/Am5x86. Aún requiere entradas completas, reubicaciones, recuperación de lectura de instrucciones y validación dentro del sistema; no está aplicado a la ISO.

## Comprobaciones de arquitectura y medios

Cada dirección conserva su sistema de coordenadas: un RVA PE no es automáticamente un offset de archivo; segmento:offset NE no es un RVA plano; los offsets de objetos/páginas LE/VxD dependen del cargador. Solo se aplica un parche al SHA-256 y los bytes de entrada registrados. Se conservan reubicaciones, entradas directas/indirectas/compartidas, registros completos y parciales, flags necesarios, pila, segmentos y recuperación de excepciones. El catálogo central mantiene registros solapados de distintas etapas; sumarlos no da el número de instrucciones originales modificadas.

La reconstrucción CAB conserva las cadenas completas de carpeta lógica, nombres, pertenencia, continuaciones, cortes de trama y offsets ajustados. La extracción completa anterior con FDI cubre 71 CAB MSCF/6.491 instancias de miembros en FE, 77/6.980 en SE y 24/6.670 en Me, compuesta con las comprobaciones posteriores de carpetas cambiadas. CATALOG.CAB de Me se conserva byte a byte y no es MSCF. Se comprobaron ISO9660/Joliet y el arranque El Torito interactivo. Los medios actuales no fijan nombre, organización ni clave de producto. Extraer correctamente o regenerar bytes no equivale a repetir Setup o probar todos los controladores.

Las instalaciones completadas históricamente por el usuario se distinguen de los medios posteriores. Los clones estrictos FE/Me arrancaron y comprobaron la carga de los tres sitios GLU seleccionados. No se certifican una instalación R6e nueva completa, todos los dispositivos, estabilidad prolongada ni una mejora reproducible de todo Windows. La ausencia del disco SE no se sustituye por afirmar que existe una instalación.


## Instrucciones y offsets exactos

Este sistema tiene 2032 registros indexados de etapas/pruebas/contextos, con versiones solapadas. `instructions-offsets.json` conserva bytes anteriores/nuevos completos, hashes de entrada/salida, auxiliares, selectores y la ruta JSON de cada fuente. `OFFSETS.md` proporciona el índice legible. `../instruction-offset-ledger.json` conserva además registros comunes o sin sistema resuelto. Estos totales no equivalen a un número global sumable de instrucciones cambiadas.

El productor VGA registra exactamente 63 sitios aceptados aquí, con segmento NE, offset de archivo y testigos de sobrescritura de AF en `r5/vga-review/build.json` preservado. El manifiesto de módulos R6e registra los siguientes cambios durante la carga; los bytes de inicializadores y metadatos completos están en su evidencia JSON.

| Module | Coordinate | Original | Replacement |
|---|---|---|---|
| GLU32.DLL | rva=0x13646; file_offset=0x13646 | `imul ecx, ecx, 5` | `lea ecx, [ecx + ecx*4]` |
| GLU32.DLL | rva=0x1364c; file_offset=0x1364c | `imul edi, edi, 5` | `lea edi, [edi + edi*4]` |
| GLU32.DLL | rva=0xf4ed; file_offset=0xf4ed | `imul eax, eax, 5` | `lea eax, [eax + eax*4]` |
| ACPI.SYS | entry_rva=0x5ea | `8bd0500bd3b9586601008945fcff15885e01003945fc75e8` | `9cfa8d0d586601008b0189c209daf009198945fc9d3945fc` |
| WBEMCOMN.DLL | rva=0x5f34 | `f00fc10133c0` | `f001410033c0` |
| 1394BUS.SYS | entry_rva=0x1c3f | `e93ce40000` | `e9c6e40000` |
| 1394BUS.SYS | entry_rva=0x224e | `e97ddf0000` | `e907e00000` |
| 1394BUS.SYS | entry_rva=0x2269 | `e902e00000` | `e98ce00000` |
| 1394BUS.SYS | entry_rva=0x22e7 | `e9d4e00000` | `e95ee10000` |
| 1394BUS.SYS | entry_rva=0x2341 | `e9cae10000` | `e954e20000` |
| 1394BUS.SYS | entry_rva=0x2385 | `e9e6e20000` | `e970e30000` |
| 1394BUS.SYS | entry_rva=0x349d | `e96ed20000` | `e9f8d20000` |
| 1394BUS.SYS | entry_rva=0x34ef | `e9bcd20000` | `e946d30000` |
| 1394BUS.SYS | entry_rva=0x58da | `e971af0000` | `e9fbaf0000` |
| 1394BUS.SYS | entry_rva=0x5928 | `e9c3af0000` | `e94db00000` |
| 1394BUS.SYS | entry_rva=0x76e4 | `e9a7920000` | `e931930000` |
| 1394BUS.SYS | entry_rva=0x78e1 | `e94a910000` | `e9d4910000` |
| 1394BUS.SYS | entry_rva=0x8c84 | `e9477e0000` | `e9d17e0000` |
| 1394BUS.SYS | entry_rva=0x8e41 | `e92a7d0000` | `e9b47d0000` |
| 1394BUS.SYS | entry_rva=0x9402 | `e909780000` | `e993780000` |
| 1394BUS.SYS | entry_rva=0x9412 | `e999780000` | `e923790000` |
| 1394BUS.SYS | entry_rva=0x9464 | `e9e7780000` | `e971790000` |
| 1394BUS.SYS | entry_rva=0x947c | `e96f790000` | `e9f9790000` |


## Regeneración exacta y vuelta a una revisión anterior

La recuperación local contiene **31 instantáneas deduplicadas de ISO** entre los tres sistemas: R3–R6e, medios anteriores de detección automática y selector v2. Los datos compartidos ocupan aproximadamente 1.795 GiB, más unos 29.3 MiB de disposición comprimida. Conserva la carpeta completa `iso-recovery` junto con el script; el almacén es compartido.

El manifiesto registra cada extensión de archivo y todos los demás bytes, incluidos directorios, Joliet, catálogo/imagen de arranque y relleno. La restauración utiliza la biblioteca estándar de Python, manifiestos, blobs y disposición comprimida. **No lee la ISO de origen borrada**, no depende de un constructor temporal antiguo y no cambia las decisiones del parche. No se ocultan ISO o HDD viejos completos bajo otro nombre de imagen.

```powershell
$recoveryScript = 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py'
python $recoveryScript list --system me
python $recoveryScript restore --release windows-me-386-isa-r6e-experimental --output 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\regenerated\me-R6e-restored.iso'
Get-FileHash -LiteralPath 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\regenerated\me-R6e-restored.iso' -Algorithm SHA256
```


Usa una ruta de salida nueva: la herramienta se niega a sobrescribir archivos. El SHA-256 esperado es el de la ISO conservada indicado arriba. Se verificó una escritura nueva de la ISO actual de cada sistema y la reconstrucción virtual exacta de las 31 instantáneas. Después de borrar las ISO originales antiguas, se escribieron y comprobaron también las R5 de los tres sistemas; esas copias de validación se eliminaron después. Las 31 revisiones se volvieron a verificar tras la limpieza. Evidencias: `../ISO-actual-regeneration-tests.json`, `../ISO-capture-verification.json` y `../post-cleanup-verification.json`.

Para investigar una regresión, lista las revisiones de este sistema, selecciona una instantánea anterior adecuada —por ejemplo R5 o selector v2— y restáurala con otro nombre de prueba. Conserva la ISO activa hasta comprobar el hash y las pruebas pertinentes de instalación/arranque/componentes del reemplazo. R6b fue sustituida y los prototipos GLU de cinco sitios retirados; no se eligen como referencia solo por su nombre.

Restaurar una instantánea reproduce una revisión existente. Crear una revisión nueva es otro proceso: partir de los hashes originales exactos, usar sus fuentes/manifiestos, conservar rutas y reubicaciones, reconstruir las cadenas completas de carpeta CAB, comparar todos los miembros afectados mediante FDI, mantener ambos espacios de nombres de ISO y el arranque interactivo, comprobar los binarios realmente extraídos y después probar el invitado. Las fuentes archivadas documentan esos productores, pero los constructores antiguos pueden exigir nombres de ISO borrados o scripts temporales históricos. No basta con ejecutar ciegamente el último constructor antiguo: para regenerar una revisión existente se utiliza el comando probado de arriba.

## Evidencias y alcance de la limpieza

`../source-evidence.json` identifica los originales y las copias conservadas por hash. `../history` reúne informes históricos en inglés/español e inventarios JSON; `../source-history` conserva productores y pruebas. Las copias de texto registran cualquier omisión de clave de producto; los originales quedan en su ubicación. Los recuentos aplicados y los intentos documentados mantienen sus definiciones, sin sumar reejecuciones.

La limpieza elimina ISO anteriores del proyecto, HDD de pruebas anteriores y disquetes microbenchmark generados que pueden reproducirse. Conserva el HDD más reciente disponible, la ISO R6e, entradas de arranque/fuentes necesarias para reproducción histórica, originales extraídos, binarios parcheados, CAB, scripts, manifiestos, resultados y el almacén deduplicado. Otros proyectos de Windows y Google Drive quedan fuera de esta limpieza local. `../cleanup-plan.json` y `../cleanup-report.json` registran las rutas y cantidades exactas.
