# 1394BUS.SYS en FE, SE y Me

Trabajé sobre los archivos PE USE32 extraídos de R6e. Verifiqué los tres SHA-256 contra el manifiesto de construcción y los tres originales contra R3. Las variantes se generaron y ejecutaron en RAM sintética. **Cero archivos PE o ISO publicados, cero bytes libres certificados y cero trampolines retirados de los entregables.** Los números de escenarios alternativos no se suman entre sí.

## Resultado de mayor interés para la operación frecuente

En el controlador original, FE en RVA `0xB7B` y SE en `0x1552` tienen `0F C8 25 FF FF 00 00`, que corresponde a `BSWAP EAX` seguido de `AND EAX,0xFFFF`. Los siete bytes de R6e son respectivamente `E9 20 88 00 00 90 90` y `E9 B9 94 00 00 90 90`. El salto lleva al selector antiguo. Los dos NOP posteriores quedan fuera del camino ejecutado. La búsqueda de la secuencia exacta en el original de Me y su inventario no encontró otro sitio. El ejemplo de SE en `0xB29` tiene SHR en vez de AND y queda rechazado para XCHG + MOVZX porque cambia CF con EAX=0 y CF inicial=1.

La propuesta de siete bytes `C1 E8 10 86 E0 85 C0` ejecuta `SHR EAX,16`, `XCHG AL,AH` y `TEST EAX,EAX`. La máscara conserva los dos bytes altos originales en orden inverso. El TEST final reproduce SF, ZF, PF, CF y OF. Si se elimina, EAX inicial 01000000h muestra una diferencia de paridad. Z3 dio UNSAT al buscar diferencias de resultado, de esos cinco flags, del MOV EBX,EAX y del JZ posteriores. AF queda indefinida en ambas formas, y el testigo SAT prohíbe asumir que su valor físico sea idéntico. Los dos saltos condicionales posteriores se verificaron por ejecución.

- En 768 pares con dos bases, 386, 486 sin y con CPUID y 586, la ruta sintética de 386 pasa de 42 instrucciones a 3 hasta la continuación original. Evita cinco transferencias tomadas, incluidas las de selección. Las rutas nativas probadas coinciden. Son recuentos locales de ejecución, sin medición de frecuencia en Windows.
- El modelo de publicación en carga reutiliza 25 de los 141 bytes potenciales de la variante densa por archivo. Quedan 116 condicionales. El prototipo queda **vetado para integración**. En ambos sistemas hay que escribir una página adicional sin atributo de escritura en el PE. Cuatro controles de permisos que permiten únicamente las páginas que ya toca R6e completan la carga previa y rechazan la escritura nueva. En cuatro controles se observa una imagen intermedia entre los dos stores. Esa imagen interpretaría parte del intercambio como una operación de memoria. No se ejecutó el código intermedio. Queda pendiente una publicación indivisible o un protocolo de aislamiento demostrado antes de permitir cualquier entrada, además de probar los permisos reales. En otros cuatro controles con pila de sólo lectura, la variante nueva omite un fallo del selector.
- Una segunda opción independiente modifica **sólo la copia de 386** en `0x8060` de FE o `0x9330` de SE, conserva el selector y evita escrituras nuevas durante la carga. El cuerpo y su JMP pasan de 19 a 12 bytes con un hueco teórico de 7 por archivo. En 512 pares reduce 42 a 39 instrucciones y 35 a 33 eventos de pila del modelo para 386. Los perfiles superiores coinciden. En 16 pares de pila protegida ambos recorridos fallan en el mismo primer acceso al selector. Sigue pendiente demostrar que el par PUSHFD/POPFD eliminado no resulta observable después del selector, además de la residencia, los accesos asíncronos y las referencias.
- En los grafos desde inicialización y exportaciones no se alcanzaron esas entradas. Al añadir raíces de relocaciones, FE llega desde `0x312` y SE desde `0x9E5`. Sólo se observaron entradas al inicio de los intervalos. Persisten 411 y 476 transferencias indirectas respectivamente en esos grafos ampliados. Las cinco coincidencias numéricas de FE corresponden en el grafo a dos desplazamientos CALL y tres PUSH de 80h. Es evidencia de código, pendiente de observación del controlador real.

Los detalles de ambos experimentos están en `inplace.json`, `static-helper.json` y `admission.json`.

## Compactación del inicializador

R6e ocupa 420 de 612 bytes reservados por sistema. En cada una de sus 18 redirecciones E9, el quinto byte que reescribe el inicializador ya tiene el valor previsto. Eliminar esa segunda escritura requiere que la imagen de partida sea correcta, que no haya escritores competidores, que la escritura dword y el byte omitido compartan el régimen de permisos y que nadie observe cada escritura. Se contrastaron los datos originales, destinos, relocaciones HIGHLOW, distancias, CFG local y checksums. Se conservaron los 18 destinos y anchuras de escritura dword.

| Sistema | Estable R2, bytes activos | Bytes condicionales | Stores de byte omitidos | Densa, bytes condicionales | Integrados |
|---|---:|---:|---:|---:|---:|
| FE | 336 | 84 | 12 | 141 | 0 |
| SE | 343 | 77 | 11 | 141 | 0 |
| Me | 336 | 84 | 12 | 141 | 0 |

La variante estable R2 conserva los PC de las escrituras restantes, el número de saltos y la ruta de 486+. Los 245 bytes son 35 fragmentos independientes de siete bytes. No se pueden tratar como una única reserva. En SE se restauró el store de `0xE7DE` que modifica `0x2F00`. Con base congruente con 100h módulo 4096, compatible con SectionAlignment pero sin asumir que Windows la use, el quinto byte cae en una página diferente. La variante densa de Me también tiene ese problema en `0x947C` con residuo B80h. El control local confirmó el acceso denegado de la escritura original en ambos casos. R2 superó 7.424 comprobaciones de residuos de base para las 35 omisiones, comparando la página del último byte del dword con la del byte omitido.

La alternativa densa elimina 18 stores y tres enlaces de inicialización por sistema, a costa de mover 17 de los 18 PC de escritura. El arranque sintético de esa rutina en 386 pasa de 70 a 49 instrucciones. La estable R2 queda en 58, 59 y 58. Las tres rutas superiores conservan 19 instrucciones. Los huecos contienen relleno inalcanzable por el camino probado. Los archivos conservan su tamaño.

En las dos variantes iniciales, 108 comprobaciones Z3 por ventana de cinco bytes dieron UNSAT bajo la precondición del byte alto. Al retirarla, 90 omisiones dieron SAT. Hubo 48 pares de inicialización y 76 reinicios de escritura modelados. La variante densa cambió el PC de fallo en 32 de sus 38 casos. La estable original lo conservó en los 38. Se preservaron 24 negativos de byte previo incorrecto o de interferencia. El ajuste estable R2 de SE añade ocho pares, catorce reinicios con PC conservado y cuatro negativos. FE y Me reutilizan la versión estable idéntica. Faltan validar permisos y aislamiento en el cargador, alias, observadores, entradas indirectas y realidad de las excepciones.

## Desvíos en rutas de BSWAP

Los 54 sitios de R6e ya redirigidos al cargar disponen de cinco bytes para MOV + BSWAP. El cuerpo 386 actual necesita doce con su carga, conservación de FLAGS y registros. Déficit local de siete por sitio. Son distintos de las dos ventanas de siete bytes descubiertas en el inventario R2.

Se encontraron 19 retornos que conducen a otro JMP y tres enlaces adicionales entre auxiliares. La reasignación del rel32 omite ocho transferencias potenciales en FE, siete en SE y siete en Me, sin liberar espacio. Z3 comprobó las 22 direcciones para cualquier base módulo 2³². Se ejecutaron 6.840 pares normales, 24 inicializaciones y 88 reinicios sintéticos de acceso a datos o pila. Se conservan seis negativos antes de inicializar. Omitir el segundo selector cambia 72 a 39 eventos del modelo en los tres enlaces. Se rechaza el cambio incondicional.

En 22 pruebas de disponibilidad del código se retiró acceso de ejecución a la página intermedia en RAM de laboratorio. En 17 pares cambia el PC de fetch y en cinco se omite el fallo. La primera versión con límite de ejecución exactamente en el destino suprimía la comprobación de fetch del destino. `fetch.json` queda inválido para esta comparación. `fetch-r2.json` usa un límite independiente y un observador al entrar en el destino. Las diferencias impiden aprobar la reescritura suponiendo sólo igualdad de registros finales.

## Coste y reproducción

El catálogo histórico local del Am386 atribuye cerca de 4,006 ciclos de intérprete a AND EAX,FFFFh, y cerca de 3,017 a SHR por 3 y ROL por 8 frente al control vacío. Estos dos inmediatos no son los 16 del candidato. No hay PIT nuevo para la secuencia completa y no se suman costes aislados. Se espera menor trabajo de despacho al evitar cinco transferencias y el selector completo, pendiente de PIT y frecuencia del dispositivo. Los contadores de Unicorn no miden ciclos.

Ejecutar en una carpeta de experimentación equivalente, conservando la jerarquía del laboratorio y los módulos locales de Python. Usar `python -B` con `scan.py`, `pairs.py`, `fetch_r2.py`, `init_compact.py`, `init_controls.py`, `stable_r2.py`, `inplace.py`, `static_helper.py` y `admission.py`. Los scripts leen material local y escriben JSON en su directorio. Los resultados originales están identificados por `manifest.json`. No se modificó el código de Windows guardado ni se abrió otra VM.
