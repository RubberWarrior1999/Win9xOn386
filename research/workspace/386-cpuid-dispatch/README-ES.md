# Selección por familia de CPU para Windows 98 FE, 98 SE y Me

Revisión: 28 de noviembre de 2026. ISO experimentales; no se modificó ningún disco instalado ni las imágenes originales de Drive.

El selector comprueba primero si puede cambiar EFLAGS.ID (bit 21) y restaura las banderas originales. Solo entonces puede ejecutar CPUID. Verifica que exista la hoja básica 1 antes de leer la firma. Una familia base 5 o superior ejecuta las instrucciones originales copiadas; una familia 4 o inferior usa la rutina de compatibilidad anterior. Un 486 con CPUID también usa deliberadamente el fallback. Si no hay CPUID o falta la hoja 1, se elige el fallback por prudencia. La familia extendida solo corresponde a familia base 15, que ya supera el umbral. Antes de entrar a cualquiera de las rutas se restauran registros, banderas y pila activa del llamador. El selector está en las entradas parcheadas de Windows y del instalador; cambiar la CPU emulada no requiere reinstalar para elegir la ruta. El selector añade trabajo incluso en la ruta nativa; no se promete el rendimiento del binario sin modificar.

Los instaladores comprueban sus banderas antiguas de CPU antes de alcanzar instrucciones exclusivas del 386, conservando el rechazo original del 286. No se ofrece soporte para 286. Se mantiene la identificación real, sin un nombre fijo en el registro, y los campos de propietario/organización siguen vacíos. La corrección AC de Me continúa como detección común; no emula las instrucciones atómicas parcheadas.

| Sistema | Binarios modificados, incluido instalador | Entradas con selector | CAB reconstruidos | Miembros de carpetas verificados |
| --- | ---: | ---: | ---: | ---: |
| 98fe | 2 | 3 | 1 | 187 |
| 98se | 11 | 28 | 9 | 178 |
| me | 14 | 75 | 9 | 671 |

FE recibe selección en instalador y SYSDM. SE recibe las nueve DLL, instalador y SYSDM con selección. Me recibe sus diez módulos PE históricos, el código de VMM y NTKERN, instalador y SYSDM, conservando la detección automática. La ISO anterior de Me solo contenía cambios del instalador/detección; esta revisión también integra las catorce etapas históricas de ejecución. VMM32 de los medios contiene únicamente el VMM de distribución de la misma versión; NTKERN se modifica en su propio archivo de distribución. No se trasplanta el conjunto completo de controladores de un sistema instalado.

En PE se añaden los selectores al final de la última sección. Se actualizan tamaños, atributos, tamaño de imagen, checksum y directorio de reubicaciones. Las instrucciones originales copiadas conservan destinos de saltos y operandos absolutos reubicados. Importaciones y exportaciones conservan sus RVA. Los selectores de VMM/NTKERN caben en las páginas existentes; se conservan cantidades de páginas, código ajeno y fixups. En NE se copia el segmento modificado a una posición alineada al final, conservando índice, desplazamientos originales y tabla de reubicaciones; cambian posición de archivo, longitud y asignación. Se conservan las dos rutas de saltos condicionales.

Los miembros CAB crecieron. Se actualizan tamaños y desplazamientos dentro de carpetas; las cadenas completas afectadas se recomprimen como MSZIP. Las continuaciones entre CAB se desplazan según el crecimiento. Se conservan nombres, índices de carpetas y enlaces entre CAB; cambian recuentos de bloques y tablas para reflejar los datos nuevos. Microsoft FDI extrajo y comparó los 1.036 miembros de las carpetas afectadas, incluidos archivos sin cambios. La comparación ISO9660/Joliet verifica todos los archivos previos contra su original o reemplazo previsto. Los arranques incorporados tienen identidad vacía y editable y no contienen clave. Se mantiene el kit Java opcional FIX386 de SE.

## Verificación y límites

- 3.136 ejecuciones de selectores de 32 bits en 98 entradas PE/VxD, ocho perfiles CPU/CPUID modelados expresamente, dos bases de carga y dos estados de banderas.
- 268 ejecuciones de selectores de 16 bits en ocho entradas NE, incluido el rechazo original del 286 sin instrucciones del 386, 386/486 sin CPUID, 486 con CPUID, Pentium, P6, familia extendida y hoja 1 ausente.
- 522 comparaciones entre ejecución original y ruta nativa PE con selector, a dos bases: registros, banderas, memoria, pila activa y salida del flujo. Cubren 87 entradas PE. VMM/NTKERN tienen pruebas de ruta/registros/banderas e identidad con la distribución, pero no estas comparaciones PE adicionales.
- Se conservaron las rutinas y destinos del fallback. Los ensayos semánticos anteriores son evidencia histórica; no se afirma haber repetido una comparación completa de cada cuerpo de fallback en esta revisión.
- **Faltan una instalación nueva completa y arranques en 86Box tanto en 386 como en familia 5 o superior.** Se modelan explícitamente ID y CPUID en Unicorn; no es una prueba en hardware. Se conservan las ISO de Drive y los discos instalados que ya funcionaban.

## Archivos

- `Windows 98 FE - CPU family fallback v1.iso` — SHA-256 `be6bd9f9d7b9214d994a0162c4d46a24f641ceb4d4a461edfe36fa67ea9e5c7f`.
- `Windows 98 SE - CPU family fallback v1.iso` — SHA-256 `a0beefaa64ec423abd0d5954f74672f411c299b8efb0c7cd6ee32961ed09e6f1`.
- `Windows Me - CPU family fallback v1.iso` — SHA-256 `c2403212b0768140d2bf4a63ee6250678ac637f0b55b6d04822a0e4052c2edca`.

Los `.sha256.txt` contienen los hashes. Esta carpeta contiene programas de construcción y evidencia JSON. El ZIP de fuentes/verificación excluye deliberadamente binarios Microsoft, ISO, discos, copias de registro, claves y capturas de memoria.

Referencia de arquitectura: [manual Intel IA-32, CPUID y EFLAGS.ID](https://cdrdv2-public.intel.com/843827/253665-sdm-vol-1-dec-24.pdf). Los recuentos de validación proceden de las pruebas locales.
