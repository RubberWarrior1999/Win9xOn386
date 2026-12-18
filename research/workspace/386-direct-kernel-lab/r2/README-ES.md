# Windows 9x en 386: experimento ampliado R2

2026-12-02. Estado: **experimental**. Se prepararon y compararon los binarios; no se probaron arrancando Windows en 86Box ni se integraron en las ISO o discos actuales. No equivale a un parche completo de todos los controladores y componentes.

## Cambios preparados

| Sistema | Modulos nuevos | BSWAP nuevos | LOCK ADD directo | LOCK AND con CLI | XCHG de intercambio fijo |
| --- | ---: | ---: | ---: | ---: | ---: |
| 98fe | 13 + 1 NTKERN | 243 | 1 | 1 | 1 |
| 98se | 15 + 1 NTKERN | 332 | 1 | 1 | 1 |
| me | 16 + 1 NTKERN | 293 | 1 | 1 | 1 |

Son 47 modulos nuevos y 868 instancias originales de BSWAP con fallback nuevo. Las cifras de BSWAP cuentan instrucciones originales, no bytes ni stubs: algunos stubs contienen dos BSWAP. Las instrucciones originales siguen disponibles en la ruta nativa.

El paquete conserva tambien el TCPIP.SYS de la primera prueba de Me, con su LOCK ADD directo en RVA 0xF787 y las 15 conversiones BSWAP anteriores. Conserva los tres auxiliares de Me de incremento, decremento y suma de R1; ademas agrega la alternativa de suma con CLI y LOCK ADD a los auxiliares identificados de FE y SE. Las dos conversiones XCHG de MSJAVA.DLL en SE y Me ya estaban en v2 y se conservaron.

## Selector de procesador

El 386 usa las secuencias compatibles. El 486 y posteriores ejecutan las instrucciones originales del sitio seleccionado. Sin CPUID, EFLAGS.AC distingue un 386 de un 486. Se probaron rutas de 386, 486 sin CPUID, 486 con CPUID y Pentium. Los nuevos selectores de NTKERN comparten una rutina dentro del espacio libre verificado del objeto; se conservan sus tablas de paginas, fixups y otros objetos.

## Intercambios con XCHG

Se identifico un bucle de intercambio fijo en NTKERN de cada sistema. Su operando EDX permanece fijo y el salto vuelve al mismo CMPXCHG sin restablecer EAX a una constante ni recalcular una suma. La alternativa del 386 es:

```asm
mov eax,edx
xchg dword ptr [ecx],eax
cmp eax,eax
```

XCHG sobre memoria conserva la indivisibilidad del intercambio y devuelve el valor anterior. CMP reproduce las banderas del CMPXCHG exitoso. Este camino no necesita CLI. Las pruebas fuerzan tambien un primer intento fallido del bucle original: este reintenta, mientras XCHG produce el mismo resultado en un intercambio.

No se cambia un intercambio condicional aislado por XCHG. Tampoco un bucle que restablezca el valor esperado en cada intento, espere una condicion concreta o recalculase una transformacion con el valor actualizado. El test incluye un contraejemplo: con memoria=2, esperado=0 y deseado=7, CMPXCHG conserva 2 y un XCHG incorrecto escribiria 7.

## Operaciones aritmeticas y logicas

Se revisaron patrones canonicos para INC, DEC, ADD, SUB, AND, OR, XOR, NOT, NEG, BTS, BTR y BTC. El criterio es que la comparacion solo gestione los reintentos, que el destino sea el mismo y que se conserven las salidas y banderas requeridas. Los casos complejos o ambiguos quedan sin modificar.

En ACPI.SYS de cada sistema se encontro:

```asm
retry:
mov edx,eax
and edx,0xfffffffc
lock cmpxchg dword ptr [ecx],edx
jne retry
```

El codigo posterior utiliza un bit del EAX anterior. La alternativa mantiene EAX y EDX, protege la lectura/calculo con CLI, actualiza mediante LOCK AND y reproduce las banderas del intercambio exitoso. Restaura el IF de entrada, incluso IF=0. No usa STI incondicionalmente. Se asumen una sola CPU, memoria RAM ordinaria e interrupciones enmascarables; CLI no demuestra seguridad frente a SMP, NMI, DMA o fallos de pagina.

WBEMCOMN.DLL de cada sistema descarta el resultado antiguo de un LOCK XADD mediante una sobrescritura completa de EAX. Se usa LOCK ADD en esos tres sitios, sin CLI ni otro manejador en modo usuario. Los XADD con resultado utilizado o no demostrado se conservan.

NOT, NEG, BTS, BTR, BTC y SUB se incluyeron en el clasificador y en pruebas de plantillas. No se encontraron sitios adicionales confirmados de esos tipos en el conjunto revisado. No se inventaron sustituciones para completar una lista. Las mascaras constantes de un bit pueden convertirse en BTS/BTR/BTC en las plantillas; un indice variable requiere estudiar la diferencia entre el rango de bits de un registro y el de memoria, por lo que se rechaza la sustitucion directa. CF y las otras salidas se comprueban antes de aceptar una conversion.

## BSWAP y alcance pendiente

Las secuencias de 386 preservan las banderas y los registros auxiliares. Para EAX se usa PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Los registros sin mitades de ocho bits usan temporalmente EAX, preservandolo. Los trampolines mantienen el codigo nativo para el 486. No se convierten coincidencias de BSWAP ESP ni bytes ambiguos por busqueda ciega.

Se inventariaron 6890 archivos MZ distintos de las distribuciones principales. Se extrajeron los miembros de los CAB MSCF presentes y se revisaron los archivos MZ directos. CATALOG.CAB de Me es un contenedor ASN.1 SignedData, no un CAB MSCF; se registro como tal. Los segmentos NE USE32 se decodificaron como 32 bits.

El seguimiento de flujo PE empieza en entradas, exportaciones, llamadas/saltos directos y ciertos punteros reubicados a funciones. Es conservador e incompleto ante flujo indirecto; no prueba ejecucion real. El desensamblado lineal tambien encuentra tablas de datos con bytes que parecen instrucciones. Se aplazan los tramos con entradas interiores, llamadas/retornos que no se puedan reubicar con seguridad, instrucciones ambiguas y otras dificultades. Los NE/LE generales requieren tratamiento adicional; solo se modificaron los auxiliares NTKERN identificados. Los CAB anidados y contenedores instalados generados posteriormente no estan cubiertos por una afirmacion exhaustiva.

## Pruebas

- 65184 comparaciones sobre los binarios R2 reales, incluidas rutas de CPU y reubicacion PE en dos bases de carga. Se comparan registros, EFLAGS y memoria viva escrita; se excluye el espacio temporal de pila situado bajo el ESP de entrada.
- 6720 comparaciones de plantillas sinteticas para los doce operadores. Estas NO son instancias adicionales parcheadas en Windows.
- Tres ejemplos inseguros rechazados: CAS condicional, valor esperado restablecido y bits con indice variable no normalizado.
- 28 binarios de entrada v2 comprobados contra sus hashes registrados y conservados.

Las pruebas usan Unicorn y un modelo explicito de AC/ID/CPUID. La RAM creada para los operandos de prueba no representa dispositivos ni efectos MMIO. Falta validar arranque, instalacion, red, multimedia y controladores reales en 86Box. No se afirma una mejora de rendimiento medida ni compatibilidad integral de cada modulo con todas las demas instrucciones del 386.

`iteration-log.json` registra esta ampliacion: dos ejecuciones del constructor NTKERN, tres del constructor PE, tres del comprobador PE y cero intentos de arranque del invitado. La primera construccion NTKERN se detuvo ante datos que no eran espacio libre; el primer comprobador PE tuvo errores del entorno simulado que se corrigieron. No se mezclan estos recuentos con intentos historicos de instalacion.

## Archivos y uso

`98fe/NTKERN.VXD`, `98se/NTKERN.VXD`, `me/NTKERN.VXD` y `me/TCPIP.SYS` son las copias de laboratorio. Los componentes PE adicionales estan en `PE/<sistema>/`. Los JSON contienen hashes, bytes originales/nuevos, offsets, clasificacion y pruebas. `PE/deferred.json` explica los casos aplazados, incluidos algunos ya cubiertos por v2. La documentacion y los informes se incluyen en el ZIP sin los archivos originales extraidos.

Estos NTKERN son componentes de distribucion. Un Windows instalado que incluya NTKERN dentro de VMM32 necesita un tratamiento acorde con su contenedor; copiar este archivo suelto no constituye una actualizacion verificada. La integracion en CAB/ISO y las pruebas de invitado quedan pendientes.

El codigo de `source/` reproduce el trabajo en el mismo espacio de trabajo, con los originales y dependencias existentes. Orden: construir R1 con `build-lab.py`, ejecutar la auditoria completa, refinar/clasificar y actualizar operadores, construir `win9x-exchange-r2.py`, construir/probar los PE y ejecutar las pruebas de plantillas. Los offsets solo valen para los hashes registrados. Las ISO v2 siguen siendo los medios actuales.

Referencia: [manuales de Intel, volumen 2 para las instrucciones y volumen 3 para privilegios/interrupciones](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Los hallazgos concretos y las cifras proceden de los archivos locales identificados en los JSON.
