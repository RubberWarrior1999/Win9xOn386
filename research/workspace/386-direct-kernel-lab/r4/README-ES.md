# Windows 98 FE, 98 SE y Me: revisión ISA R4 para 386

2 de diciembre de 2026. R4 incorpora **13 alternativas nuevas de bucles CAS de controladores en cinco binarios**, además de todas las reparaciones de R3. Las tres ISO se construyeron y verificaron. **No se ha demostrado que todos los caminos CAS posibles estén agotados y no hubo arranques nuevos ni instalaciones completas en 86Box.**

## Cambios concretos

| Sistema | Archivo | Cabeza | Llamada CAS | Operación del fallback |
| --- | --- | --- | --- | --- |
| 98fe | acpi.sys | 0x592 | 0x59f | LOCK OR |
| 98se | acpi.sys | 0x60c | 0x619 | LOCK OR |
| me | acpi.sys | 0x5ea | 0x5f7 | LOCK OR |
| me | ks.sys | 0x35f6 | 0x3600 | LOCK SUB |
| me | ks.sys | 0x361a | 0x3624 | LOCK SUB |
| me | ks.sys | 0x3640 | 0x364d | LOCK SUB |
| me | ks.sys | 0x3667 | 0x3674 | LOCK SUB |
| me | ks.sys | 0x4377 | 0x4381 | LOCK ADD |
| me | ks.sys | 0x4397 | 0x43a1 | LOCK ADD |
| me | ks.sys | 0x4c2a | 0x4c34 (EDI) | LOCK SUB |
| me | ks.sys | 0x4c4f | 0x4c59 (EDI) | LOCK SUB |
| me | nic1394.sys | 0x657a | 0x6585 | LOCK OR |
| me | nic1394.sys | 0x65a1 | 0x65aa | LOCK AND |

Son cuatro LOCK OR, seis LOCK SUB, dos LOCK ADD y un LOCK AND. Dos restas de KS se descubrieron siguiendo el puntero importado a través de EDI; el inventario anterior de llamadas directas no las incluía.

Se modifica el sitio que llama al auxiliar y reintenta, sin convertir InterlockedCompareExchange en un intercambio incondicional. En un 386 la alternativa ejecuta la operación nativa de memoria dentro de una región protegida y reconstruye los registros con el valor anterior y el nuevo. También conserva la variable local de ACPI y las banderas de la comparación final exitosa. Por ejemplo, la suma de KS carga el valor anterior en EBP, usa LOCK ADD, calcula el valor nuevo de EDX y devuelve el anterior en EAX. No se supone que esos resultados estén muertos.

PUSHFD/CLI protege la lectura y actualización; POPFD restaura el IF de entrada, incluido IF=0. La comparación final reproduce las banderas originales. No hay STI incondicional. Solo se modifican archivos SYS de núcleo; no se introduce CLI en modo usuario.

El selector se conserva: 386 toma el fallback; 486 o superior conserva el bucle y auxiliar originales. EFLAGS.ID protege CPUID y EFLAGS.AC distingue el 386 del 486 sin CPUID. El destino nativo ejecuta las instrucciones desplazadas y vuelve al cuerpo original. Un reintento nativo puede volver a pasar por el selector; no se midió su rendimiento.

Las alternativas protegidas requieren un solo procesador, RAM ordinaria que no provoque fallos de página y destinos separados del espacio temporal de la pila. No se ha probado seguridad frente a SMP, NMI, MMIO, DMA ni fallos de página dentro de la región. Son límites del parche experimental, no resultados de las pruebas de instrucciones.

## Cantidades y trazabilidad

- Trece sitios de llamada/bucle actualizados, cinco archivos: ACPI de cada sistema, KS y NIC1394 de Me.
- Treinta y siete instrucciones originales desplazadas por las entradas de salto y conservadas en la ruta nativa.
- Ciento ocho instrucciones en los trece cuerpos originales de bucle, sin contar el cuerpo del auxiliar llamado ni repeticiones dinámicas.
- Seiscientas once instrucciones estáticas entre los trece selectores.
- Ciento cincuenta y una instrucciones estáticas en los fallbacks, incluidos sus trece saltos de salida. Cada uno contiene una operación LOCK de la tabla.

**No significa que se hayan eliminado trece opcodes CMPXCHG de los archivos.** Los llamadores comparten auxiliares NTKERN; sus instrucciones originales permanecen para las CPU compatibles y para otros consumidores. instruction-counts.json y build.json contienen el detalle por sitio, bytes, RVA, fuentes, hashes, reubicaciones y destinos.

La comparación binaria con el baseline R3 confirma que los demás bytes anteriores permanecen exactos. Solo cambian las entradas previstas y los campos PE necesarios para ampliar la sección, las reubicaciones y el checksum; el código nuevo se añade al final. binary-preservation.json contiene las comprobaciones de los cinco archivos.

## Validación y medios

Pasaron **106.496 comparaciones de los trece bucles originales frente a las imágenes PE R4**, hasta sus continuaciones originales. Se utilizó el cuerpo real del auxiliar fastcall NTKERN de cada sistema, verificado byte por byte: ECX es el puntero, EDX el deseado, el comparando va en la pila, EAX devuelve el anterior y RET 4 limpia el argumento. Los resultados comparados incluyen todos los registros generales, EFLAGS, destino, pila viva y la variable local de ACPI.

Se cubrieron 386, 486 sin CPUID, 486 con CPUID y Pentium; IF activado/desactivado; cuatro alineaciones; valores límite; interferencia de RAM y carga en las bases 0x10000 y 0x1000000. La interferencia representa un cambio de RAM que conserva el contexto: antes del CAS nativo o antes de CLI en la alternativa protegida, cuando IF=1. No es una simulación del planificador completo de Windows.

Se reconstruyeron cinco CAB y Microsoft FDI extrajo y comparó sus **242 miembros**, incluidos los no modificados. Cada ISO parte de la R3 completa. Se compararon todos los archivos anteriores en ISO9660 y Joliet: 5.134 en FE, 3.542 en SE y 956 en Me por espacio de nombres. Solo difieren los CAB previstos y las notas. La imagen interactiva El Torito se conserva byte por byte; no se añaden nombres, organización ni clave al arranque.

Las ISO finales son Windows 98 FE - 386 ISA R4.iso, Windows 98 SE - 386 ISA R4.iso y Windows Me - 386 ISA R4.iso, en Descargas. ISO-build.json y los archivos SHA256 adyacentes identifican exactamente los medios. No se modificaron discos invitados.

## Búsqueda ampliada

Se revisaron 4.165 PE y se resolvieron los imports CompareExchange con nombre o por ordinal de KERNEL32. No aparecieron imports CAS adicionales por ordinal. La propagación de punteros de importación encontró diez llamadas nuevas mediante registros; dos forman los nuevos bucles de resta de KS. Las otras ocho conservan comparaciones condicionales o de 64 bits.

Se hizo además un barrido por cada posición de bytes de 3.117 módulos de núcleo/segmentos. Quedaron 414 coincidencias tras excluir campos PE declarados; 369 no estaban en la lista lineal original. Ninguna de sus 24 nuevas vecindades con un salto hacia atrás tenía un cuerpo que decodificara completo hasta el CAS candidato. Se identificaron 18 coincidencias PE de núcleo dentro de operandos, ModRM o SIB de otras instrucciones. Son interpretaciones locales identificadas; no una prueba universal contra entradas solapadas arbitrarias.

Se contrastaron las 393 entradas CAS de las listas pendientes anteriores: 119 sin resolver y 274 con flujo por punteros tentativo. Se identificaron seis operandos PE adicionales. Se ampliaron las tablas de NE con índices limitados por máscaras pares, manteniendo esas entradas inferidas separadas del flujo confirmado desde exports. En WIN87EM, tres aparentes CMPXCHG son bytes que cruzan dos tablas de destinos. Pasaron **7.680 entradas de prueba ejecutando sus instrucciones originales de despacho de 16 bits**; se detuvo la ejecución tras el salto, sin ejecutar el manejador.

Se extrajeron recursivamente 34 CAB anidados y 1.786 miembros, incluidos nombres con subcarpetas. Para impedir que las rutas suministradas por los CAB salgan del directorio de trabajo, los miembros se guardan con nombres derivados de hash y sus nombres originales quedan en el informe. Se examinaron 52 instancias MZ, 34 ausentes del inventario exterior. No aparecieron candidatos CAS ni imports CompareExchange en ellas.

La búsqueda se amplió a CMPXCHG8B: seis coincidencias crudas, una sobre reubicación y otra dentro de CALL. OLED B32 de Me contiene dos bucles de 64 bits que comparan ambas mitades y actualizan un contador superior; TCPIP tiene un borrado de 64 bits condicionado al valor de la mitad baja. Una operación de 32 bits no preserva esos contratos. Otro caso de IMAGING sigue con límite código/datos sin resolver. No se sustituyeron.

## Pendientes y reproducción

No se cambiaron comparaciones que protegen límites de contador, publicación, estados o propiedad de objetos. Los descartes de usuario, XCHG, BTS/BTR/BTC/NOT y otras operaciones de los informes anteriores siguen vigentes. El inventario reconciliado no convierte una coincidencia desconocida en una rutina probada.

Siguen sin demostrarse todos los caminos indirectos, código generado o modificado al ejecutarse, límites en datos opacos y entradas solapadas. Tampoco se han descodificado exhaustivamente paquetes firmados ASN.1, fuentes externas de instalación o contenedores generados en el sistema instalado. La búsqueda produjo trece mejoras demostradas bajo las condiciones anteriores; no una certificación de compatibilidad completa.

Los informes detallados están en [completion-review](../completion-review/README-ES.md), además de tests.json, helper-source-proof.json, instruction-counts.json, binary-preservation.json y CAB-verification.json. source/ conserva los scripts. Para reproducir se necesitan los originales y el laboratorio existente; no se distribuye aquí una copia adicional de todos los originales extraídos. El orden principal es discovery/raw/NE/nested, build, tests, preservation, media-prepare, build_cabinets, isos y finalize. Las fuentes previas y sus hashes se conservan en el paquete R3 incluido como referencia.

iteration-log.json distingue las pasadas: primero once bucles y luego los dos indirectos; una ejecución inicial de pruebas se interrumpió por lecturas de archivos redundantes, sin fallo semántico. Se verificaron once bucles y después los trece finales. Las ISO preliminares de once bucles se reemplazaron por las finales de trece; solo se entregan las finales bajo el nombre R4.

Referencia primaria de las instrucciones: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf). Los sitios, resultados y hashes específicos proceden de los binarios locales.
