# Revisión 2: fallback únicamente para el 386

28 de noviembre de 2026. Aplicado a FE, SE y Me. La revisión 1 también
activaba fallback en un 486; la revisión 2 sustituye esa regla de selección.

| Procesador | Ruta elegida |
| --- | --- |
| 386 sin CPUID; AC no cambia | Fallback histórico del 386 |
| 486 sin CPUID; AC puede cambiar | Instrucciones originales nativas |
| 486 con CPUID, familia 4 | Instrucciones originales nativas |
| Familia 5 y posteriores | Instrucciones originales nativas |

Se comprueba y restaura ID (bit 21 de EFLAGS) antes de ejecutar CPUID. Si
existe la hoja 1, familia 4 o superior usa las instrucciones originales y
una familia antigua inferior a 4 usa el fallback. Si no hay CPUID o falta
la hoja 1, se intenta cambiar AC (bit 18) y después se restaura. AC inmutable
selecciona la ruta del 386; AC modificable identifica un juego de
instrucciones de 486 o posterior. No se usa una etiqueta del registro. Una
familia CPUID reservada/inválida inferior a 4 se trata prudentemente como
antigua; no se garantiza soporte para firmas inventadas o contradictorias.
Se mantiene el rechazo original del 286.

El selector guarda banderas y registros. Antes de probar AC, guarda ESP,
alinea la pila temporal a cuatro bytes y después restaura ESP. Así evita
accesos de pila dword desalineados mientras activa AC temporalmente en una
pila Win16 normalmente alineada a palabra. Se restauran registros, estados
AC/ID iniciales, pila activa y las banderas comprobadas antes de elegir la
ruta. Los casos de pila 2 módulo 4 parten de AC desactivado; con AC inicial
activado se usa una pila de entrada alineada.

La selección está dentro de los binarios, no solo en el instalador. Cambiar
la CPU emulada y reiniciar no exige reinstalar para elegir la otra ruta.
La ruta nativa ejecuta instrucciones originales reubicadas detrás del
selector, que añade trabajo. No cambian los cuerpos del fallback anterior.
Se conservan la identificación real y los campos editables de propietario
y organización vacíos. La detección real AC de Me sigue siendo común; no
es un fallback de las instrucciones atómicas.

| Sistema | Entradas con selector | CAB reconstruidos | Miembros de carpetas comparados |
| --- | ---: | ---: | ---: |
| 98fe | 3 | 1 | 187 |
| 98se | 28 | 9 | 178 |
| me | 75 | 9 | 671 |

FE incluye selección en instalador y SYSDM. SE incluye nueve DLL, instalador
y SYSDM. Me incluye los diez módulos PE, VMM, NTKERN, instalador y SYSDM,
con las catorce etapas históricas de ejecución. VMM y NTKERN de los medios
coinciden con las versiones diagnosticadas; solo cambian los objetos de
código pertinentes, sin controladores ajenos de un equipo instalado. SE
conserva el kit Java opcional FIX386 y los CAB Java originales.

Se conserva la estrategia de empaquetado de v1: código PE al final de la
última sección, actualizando tamaños, atributos, checksum y reubicaciones;
se reubican saltos y operandos absolutos nativos. Los segmentos NE se copian
a posiciones alineadas, conservando índices y tablas de reubicación. Los
selectores de núcleo caben en sus páginas. Los tamaños, desplazamientos,
bloques y continuaciones CAB reflejan el crecimiento. Microsoft FDI extrae
y compara todos los miembros de las carpetas afectadas. ISO9660/Joliet se
comparan contra su base o reemplazo exacto; se comprueban los campos de
arranque vacíos y la ausencia de claves. No se modifican discos instalados
ni originales de Drive. Las ISO v1 anteriores quedan conservadas aparte.

## Verificación

- 13.720 ejecuciones de selectores ensamblados de 32 bits en 98 entradas.
- 1.816 ejecuciones de selectores de 16 bits en ocho entradas, incluidos
  32 casos de pila alineada a palabra en un 486 sin CPUID.
- Doce perfiles CPU/características, estados AC/ID iniciales cuando son
  modificables, dos patrones de banderas aritméticas y dos bases de carga.
  Se modelan expresamente la escritura de AC/ID y CPUID en Unicorn.
- 1.566 comparaciones entre ejecución PE original y ruta nativa en 87
  entradas: 486 sin CPUID, 486 con CPUID y Pentium, dos bases y tres valores.
  Coinciden registros, banderas, salida del flujo, memoria y pila activa.
  VMM/NTKERN tienen pruebas de ruta e identidad con la distribución, pero
  no estas comparaciones PE adicionales.
- 1.036 miembros de carpetas comparados mediante Microsoft FDI.

Son verificaciones de ejecución de software y extracción. **Faltan una
instalación completa y arranques reales en 86Box con 386, 486 sin CPUID y
CPU posteriores para esta revisión.** No se afirma haber repetido todos
los ensayos históricos de los cuerpos del fallback. Conviene conservar
las imágenes que ya funcionaban hasta completar esa validación.

## ISO resultantes

- `Windows 98 FE - CPU family fallback v2.iso` — SHA-256 `337bb6b5d25f4056c7c3e9ce8efe13c1dde0e1dbbdac6abd0157fd7de3be69ef`.
- `Windows 98 SE - CPU family fallback v2.iso` — SHA-256 `ac0ad7c25c483a2f02046939481afb97ace7b31ab9c7cee73ef8e1902c8a9ea2`.
- `Windows Me - CPU family fallback v2.iso` — SHA-256 `530c662add4580c8e167b6dc08974a29fc996cb2cfa3aee8a5711cabc706af41`.

Los `.sha256.txt` acompañan las imágenes. La prueba actualizada es
`test_guards_v2.py`; `test_native.py` compara la ejecución nativa. El ZIP
contiene programas y evidencia JSON, excluyendo binarios Microsoft, ISO,
discos, copias de registro, claves y capturas de RAM.

Referencia de arquitectura: [Intel AP-485, identificación y CPUID](https://kib.kiev.ua/x86docs/Intel/AppNote485/241618-026.pdf),
incluida la distinción 386/486 mediante AC. Los recuentos proceden de las
pruebas ejecutables locales.
