# R10 — auditoría priorizada de rendimiento USE16

Esta revisión completa las mediciones y estudia la integración; **no constituye una nueva ISO de Windows**. Se priorizaron las 22 alternativas demostradas localmente, se midieron sus nueve secuencias distintas en USE16 protegido real y se obtuvieron frecuencias dentro de copias aisladas de FE y Me en el Am386 DX-40. Ninguna transformación R10 se ha promovido a un binario de Windows o una ISO. El usuario confirmó que no conserva el disco instalado de SE: sus mediciones de CPU están completas y sus frecuencias dentro de Windows siguen desconocidas.

## Catálogo y prioridades

- [candidates.csv](catalogue/candidates.csv): las 22 alternativas, ensamblado y bytes originales/nuevos, SHA-256, segmento:offset NE, offset en el archivo original, cinco deltas medidos por CPU, orden dentro de cada sitio y oportunidades ponderadas. Las fuentes compartidas FE/SE equivalen a 27 alternativas por sistema.
- [measurements.csv](catalogue/measurements.csv): 56 comparaciones PIT de secuencias completas: 45 del catálogo, diez de ambos caminos del bloque ampliado y la variante C7 rechazada. Se conservan las 16 muestras AB/BA de cada variante en los JSON.
- [frequencies.csv](catalogue/frequencies.csv): 170 filas de diez perfiles de Windows completados. Un módulo sin identificar conserva la frecuencia vacía; no se inventa un cero.
- [helper-queue.csv](catalogue/helper-queue.csv), [resources.csv](catalogue/resources.csv) y [allocation.csv](catalogue/allocation.csv): presupuestos exactos, propiedad del espacio por módulo y exclusiones del optimizador.

Mejores alternativas por sitio, en **ciclos aproximados del modelo de 86Box ahorrados por llamada**:

| Sitio NE | Bytes | Am386 DX-40 | 486DX2 | DX4 | Am5x86 133 | Am5x86 160 |
|---|---:|---:|---:|---:|---:|---:|
| 98fe:gdi.exe 11:0x23ac | 8→11 | 8.00 | 10.00 | 9.97 | 9.95 | 9.92 |
| 98fe:dibeng.dll 1:0x9c3 | 7→10 | 8.01 | 10.00 | 9.97 | 9.95 | 9.92 |
| 98fe:dibeng.dll 3:0x2194 | 17→16 | 1.98 | 0.00 | 0.00 | 0.00 | 0.00 |

En DIBENG 1:09C3, la mejor secuencia es `NEG AX; ADD AX,AX; LEA AX,[EAX+EAX*2]; ADD SI,AX`: pasa de 7 a 10 bytes. La LEA en USE16 usa su codificación real con 67h. La variante SHL ahorra aproximadamente siete ciclos del modelo con diez bytes; las dos variantes de dos LEA ocupan doce bytes y ahorran unos seis, por lo que tienen menor prioridad.

En GDI 11:23AC, la mejor secuencia es `LEA CX,[EDI+EDI*8]; ADD CX,DI; ADD AX,CX; SUB AX,30h`: pasa de 8 a 11 bytes. Las demás codificaciones ocupan 12, 13 o 15 bytes y ahorran unos seis ciclos del modelo en Am386. Se conservan las mitades superiores de los registros. El sitio analiza valores DPI decimales del registro; no es un bucle que dibuje píxeles. En el código anterior Capstone 5 denomina CWDE al byte 98h incluso en USE16; su interpretación arquitectónica es CBW. Esa instrucción no se modifica.

Las 22 alternativas superaron nueve comparaciones Z3 nuevas, sin restricciones sobre los ocho registros completos de 32 bits y CF/PF/AF/ZF/SF/OF, además de 2.304 ejecuciones emparejadas independientes en Unicorn USE16. Esto demuestra el estado aritmético local; no demuestra el cierre de entradas indirectas ni la seguridad de todo el sistema. Los CSV y JSON R9 originales permanecen intactos.

## Integración de DIBENG 3:2194

La reorganización de máscaras de 17 a 16 bytes ahorra unos 1,98 ciclos del modelo. Escribir solo dieciséis bytes en el espacio anterior sería incorrecto: se ejecutaría el último byte C0h que quedó. El byte sobrante no es espacio libre certificado hasta reparar la distribución y todas las referencias afectadas.

Se midió y rechazó una codificación de exactamente diecisiete bytes mediante `66 C7 C6 imm32`: pierde unos 2,01 ciclos en Am386. El mismo tamaño y el coste nominal de MOV en una tabla no garantizan el mismo coste total.

Una segunda alternativa reinvierte el byte en un desplazamiento disp16 explícito de la escritura existente. Ocupa los mismos 29 bytes del bloque original, conserva su final y no añade NOP, accesos a operandos, trampolines ni selectores de CPU por operación. Cambian direcciones individuales bajo el criterio Performance.

```asm
; Original: 29 bytes, NE 3:2194 .. 3:21B0
668BF0                MOV ESI,EAX
6681E6000000E0        AND ESI,0E0000000h
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_old
660D00000040          OR EAX,040000000h
668946E2   store_old:  MOV DWORD PTR [BP-1Eh],EAX

; Alternative: 29 bytes, identical end 3:21B1
66BE000000E0          MOV ESI,0E0000000h
6621C6                AND ESI,EAX
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_new
660D00000040          OR EAX,040000000h
668986E2FF store_new:  MOV DWORD PTR [BP-1Eh],EAX ; explicit disp16
```

El bloque completo ahorra unos **2,01 ciclos cuando JNE omite OR**. Cuando se ejecuta OR, la diferencia de 0,034 ciclos equivale a un tick PIT por muestra y no demuestra una ventaja reproducible. Ambos caminos dan ahorro cero en DX2, DX4 y las dos configuraciones Am5x86; se prefieren sus distribuciones nativas.

El prefijo reorganizado tiene una demostración UNSAT del estado completo. La instrucción OR se conserva y recibe el mismo estado por la misma condición. Su AF es arquitectónicamente indefinida: se conserva un ensayo conservador SAT que asignaba dos elecciones AF arbitrarias independientes, sin ocultarlo mediante una máscara de registros vivos. No constituye una diferencia concreta de la implementación OR que no cambia. La comparación independiente en máquina superó 507 pares aleatorios, incluyendo AF concreta, y cuatro pares de fallo de operando con recuperación.

La prueba autónoma del Am386 ejecutó doce recuperaciones reales #PF/IRETD: ambas distribuciones y ambos datos de entrada, con dos fronteras de página de instrucciones y una página de operando. Coinciden registros/banderas guardados, códigos de error, datos antes de escribir y resultado final. EIP de reinicio cambia un byte. CR2 de lectura de código también cambia un byte dentro de la misma página ausente (13002h→13001h o 13001h→13000h); CR2 del operando permanece en 8000h. El manejador de la prueba repara la página y continúa correctamente. Los selectores CS coinciden en sus 16 bits arquitectónicos; puede diferir el relleno superior no especificado de su espacio de 32 bits en la pila. Son **diferencias aceptadas en esa prueba por redistribuir código y por relleno indefinido, no una certificación del manejador de Windows**. Los callbacks de lectura de instrucciones de Unicorn anticipaban la traducción del bloque y exponían el estado anterior; se descartaron como prueba de un #PF arquitectónico.

En los 17 bytes originales no hay entrada declarada, origen/destino de reubicación ni destino directo conocido. Esto no basta para aprobarlos: hay 21 transferencias indirectas en el segmento 3 y no está demostrado su cierre global. Un valor numérico 219Eh del segmento 10 aparece en una tabla de contexto USE32; no debe tratarse automáticamente como un puntero al segmento 3. El bloque ampliado también mueve la escritura 21ADh a 21ACh. Faltan el cierre de referencias, la recuperación al leer código, posibles tablas de recuperación de Windows ligadas a EIP y la selección de carga por CPU. Véanse la [auditoría](DIBENG-2194-integration-audit.json), [prueba del bloque](block2194-proof.json) y [contextos #PF reales](block2194-fault-ROM-r4/386/results.json).

## Frecuencias dentro de Windows y beneficio acumulado

Todos los perfiles usan Am386 DX-40, 32 MiB, intérprete, VGA estándar y ventanas ocultas. Un programa Win32 de gráficos sustituye el shell en discos recién copiados. Es una carga acotada, no una mezcla representativa de Explorer y aplicaciones. Los discos conservados son anteriores a una instalación nueva completa de R6e; para estas pruebas solo se superpone la capa DIBENG de compatibilidad R3 ya incluida en R6e. No se instala ninguna optimización aritmética nueva.

El contador privado del host no accede a memoria invitada ni carga ciclos del modelo desde su hook. Cuenta primeras instrucciones retiradas en los sitios observados, separa intentos abortados y no introduce INT3/TF en Windows. La identificación utiliza descriptores CS y al menos 32 bytes próximos sin reubicaciones. La calibración contó exactamente 16.000 ejecuciones por variante; los 288 intervalos PIT difirieron como máximo en un tick. No se aprobó una afirmación de identidad perfecta de todos los ticks. Fuentes, compilación privada y calibración están en `emulator/` y `host-profiler-smoke-r2.json`.

- **FE:** la traza controlada de dos arranques tiene 16 entradas GDI identificadas, ocho por arranque; una repetición independiente da lo mismo. La mejor oportunidad condicional suma 127,93 ciclos del modelo en los dos arranques, unos 3,20 microsegundos a 40 MHz; aproximadamente 63,96 ciclos por arranque. Las fases observadas de texto, fuentes y cursor no ejecutan ese analizador.
- **Me:** el primer arranque no ejecuta el analizador elegible; tras escribir cuatro valores DPI privados como REG_SZ `96`, el siguiente lo ejecuta ocho veces. La repetición vuelve a dar ocho. Oportunidad condicional: 63,96 ciclos, aproximadamente 1,60 microsegundos en esa traza. Valores y marcadores solo existen en las copias de prueba.
- **DIBENG en FE y Me:** los perfiles DIB directos cuentan siete entradas identificadas en 2194h y ninguna en OR; las siete toman el camino que omite OR. Sin embargo, las ocho transferencias de 32 bits devuelven fallo: **esa fase se excluye de la ponderación de rendimiento válido**. Su proyección solo diagnóstica sería unos 14,08 ciclos para el bloque de 29 bytes; no acredita gráficos correctos más rápidos. En DIB8, fuentes y cursor, después de cargar el módulo y sin errores de API, los contadores de 09C3h y 2194h son cero. Esto solo describe VGA estándar y esta carga; un controlador basado en DIBENG podría tener frecuencias diferentes.
- **SE:** las secuencias USE16 idénticas tienen sus mediciones de CPU completas; falta el disco instalado. No se sustituyen sus frecuencias por las de FE o Me.

Los primeros dos intentos basados en CreateDIBSection quedan detenidos en ambas copias privadas. SetDIBitsToDevice permite completar las cargas, con el fallo de 32 bits indicado. No se atribuye su causa a la ISO activa sin una prueba independiente con el emulador/instalación original. Ningún perfil de referencia mide una aceleración de Windows parcheado. Las proyecciones multiplican entradas observadas por el delta de la microsecuencia, sujetas a que el bloque termine y se pueda integrar; no se descuentan ficticiamente costes de excepciones o inicialización.

## Asignación de recursos y prioridad de auxiliares

El modelo entero binario maximiza ciclos medidos ponderados por frecuencia; después desempata en el orden pedido **XADD, CMPXCHG, BSWAP** y minimiza espacio ocupado. Impone exclusión de ventanas, propiedad por módulo/segmento, tamaño contiguo, ubicaciones sin solapamiento y puertas de demostración/frecuencia. Excluye datos desconocidos. Superó ocho pruebas de restricciones y 48 comparaciones con enumeración exhaustiva. El modelo concreto está en [resource-model.smt2](resource-model.smt2).

Hay **609 bytes anteriormente certificados en 63 regiones pequeñas**: 192 en 1394BUS y 11 en ACPI por sistema. La certificación solo cubre las arenas generadas y los hashes exactos registrados. No constituyen una cueva única ni pueden prestarse a DIBENG/GDI. Ningún ahorro aritmético o booleano propuesto cuenta todavía como espacio certificado. El óptimo con las restricciones actuales selecciona cero cambios desplegables; esto no significa haber agotado todas las optimizaciones posibles.

Las tres reintegraciones XADD de WBEMCOMN y tres CAS de ACPI ya pertenecen a R6 y no se vuelven a contar. La revisión nueva identifica **seis posibles cargas CMPXCHG de tamaño exacto en Me: cuatro en KS.SYS y dos en NIC1394.SYS**. Cada una reinvierte un byte en el desplazamiento cero de la lectura MOV que ya existe, conservando dirección, segmento, anchura y orden de acceso. Otras cuatro cargas KS exceden presupuestos de 23/16 bytes. No se escribe ningún controlador: faltan propiedad de la inicialización, coste completo de desvío, frecuencias Ring0, contrato previo de RAM residente/IF y recuperación ante excepciones. BSWAP queda después; se conservan los auxiliares nativos/de fallo y el rechazo de fusiones que cruzan accesos a memoria sin demostrar equivalencia.

Bytes nuevos certificados recuperados/reutilizados: **0**. Auxiliares nuevos reintegrados: **0**. Trampolines nuevos eliminados: **0**. Reducción física o aumento medido del rendimiento de Windows atribuido a R10: **ninguno**. Se mantienen las exigencias funcionales, de atomicidad, COW, pila, aislamiento y selección de CPU del perfil Performance.

## Conservación y reproducción

[preservation-verification.json](preservation-verification.json) verifica las tres ISO R6e actuales, los dos HDD originales conservados, los catálogos R9 y los hashes del emulador/fuentes compartidos. R10 solo escribe copias privadas y sus evidencias. Las rutas nativas y los medios previos permanecen intactos. No se introduce trabajo con QEMU.

Bytes, cargador USE16, consultas Z3, programas, compilación privada y optimizador están en `source/`, `superopt/`, `catalogue/`, `USE16-timing/` y `windows-profiles/`. Las instrucciones de reproducción están en [RUNBOOK.md](RUNBOOK.md). Los discos privados anteriores pueden reconstruirse con las fuentes de preparación y los HDD originales; los registros de limpieza indican qué copias se eliminaron.

Para regenerar exactamente una ISO capturada anteriormente, se conserva la [guía de recuperación](../recovery-20261203/README-ES.md) y `../recovery-20261203/recover_iso.py`. Su almacén deduplicado contiene los datos y metadatos de 31 versiones. No existe una ISO R10 adicional que regenerar; los candidatos sin validar no deben superponerse silenciosamente a los medios activos.

## Referencias primarias de ciclos

La [tabla LEA del manual 80386](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm) indica dos ciclos de ejecución y explica las anchuras mixtas. La [referencia IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) describe sus tiempos variables; la [tabla MOV](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm) distingue familias de codificación. Son costes nominales distintos de medir prefijos, lectura de instrucciones, SIB y saltos completos. Los ahorros numéricos de esta revisión provienen del intérprete de 86Box fijado por hash; no son mediciones de un AMD/Intel físico.
