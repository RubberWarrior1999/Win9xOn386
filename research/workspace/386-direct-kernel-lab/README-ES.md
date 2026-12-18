# Experimento de instrucciones compatibles con 80386 en Windows 9x

Fecha: 2026-12-02. Estado: binarios experimentales; falta validar el arranque de Windows en 86Box. Esta carpeta contiene dos copias nuevas para Me. Las ISO, discos y archivos de la version v2 se conservan; se verificaron 28 archivos de entrada contra sus hashes registrados.

## Selector conservado

El 386 usa el fallback. El 486 y posteriores conservan las instrucciones originales BSWAP, XADD y CMPXCHG de cada sitio seleccionado. La deteccion intenta CPUID solo cuando puede hacerlo; sin una firma util usa EFLAGS.AC para distinguir 386 de 486. Un 486 sin CPUID toma la ruta nativa. No se eliminaron las instrucciones originales del archivo: siguen disponibles para esa ruta.

Los bytes de todos los selectores y bloques nativos de los dos archivos modificados coinciden con v2. Se ejecutaron tambien las rutas reales de los cuatro sitios modificados, modelando 386, 486 sin CPUID, 486 con CPUID y Pentium.

## XADD cuyo resultado anterior no se usa

Se revisaron los nueve sitios LOCK XADD ya parcheados de TCPIP.SYS de Me. Siete utilizan el valor anterior de EAX, AX o AH. Uno llega a una llamada a ExfInterlockedAddUlong antes de una sobrescritura demostrada; se conserva hasta comprobar el contrato/cuerpo del destino. Uno permite la sustitucion directa: RVA 0xF787.

```asm
; Original, ruta del 486 o superior: se conserva
lock xadd dword ptr [ecx],eax
mov eax,0x2bf7

; Fallback experimental del 386
lock add dword ptr [ecx],eax
mov eax,0x2bf7
```

MOV descarta inmediatamente todo el valor anterior de EAX. Ambas sumas actualizan la misma memoria y las mismas banderas aritmeticas. El bloque nuevo no necesita CLI. Se sustituyo el stub existente en RVA 0x37017: pasa de 46 a 13 bytes utiles, con NOP en el espacio restante. Se conservan las reubicaciones y se recalcula el checksum PE. El diff cambia 48 bytes contando el checksum y el relleno; esto no equivale a 48 instrucciones.

## Auxiliares de NTKERN de Me

Se prepararon tres variantes adicionales del fallback, para incremento, decremento y suma con devolucion del valor anterior. Estos tres casos SI necesitan devolver un valor. Por ello no basta una sustitucion aislada por LOCK ADD: la lectura y el calculo del valor devuelto se protegen con CLI en un sistema de una sola CPU. Se restaura el IF de entrada, incluido IF=0; no se ejecuta STI incondicionalmente.

```asm
; Incremento: dentro del bloque que preserva IF y EDX
mov eax,[ecx]
add eax,1
lock inc dword ptr [ecx]

; Decremento: dentro del mismo tipo de bloque
mov eax,[ecx]
add eax,-1
lock dec dword ptr [ecx]

; ExchangeAdd: EDX contiene el sumando y se devuelve el valor anterior en EAX
mov eax,[ecx]
lock add dword ptr [ecx],edx
```

El ADD sobre EAX prepara CF para que coincida con el XADD original; INC/DEC conservan ese CF y producen las restantes banderas. La restauracion combina las banderas del resultado con el IF de entrada. En decremento, sustituir todo por ADD [mem],-1 y leer la memoria produce una diferencia real de AF; el test incluye ese contraejemplo. LOCK no protege por si solo la lectura separada que calcula el valor devuelto: la exclusion de interrupciones normales es necesaria en estas variantes.

Se uso el NTKERN.VXD de distribucion correspondiente a la ISO, no un VMM32 instalado de otra composicion. Los tres stubs se agregaron al espacio libre ya asignado del objeto 1: 64896 a 65012 bytes, dentro de sus 65536 bytes existentes. Sus entradas antiguas saltan a los stubs nuevos. Los selectores, rutas nativas, otros objetos, tablas de paginas y fixups se conservan. Es una variante de compatibilidad; no hay mediciones que demuestren una mejora de velocidad para estos auxiliares con LOCK y CLI.

## Revision de FE, SE, CMPXCHG y BSWAP

Se guardo un inventario de candidatos del VMM y NTKERN de FE, SE y Me, a partir de objetos ejecutables USE32 con paginas presentes en el archivo. Es desensamblado lineal: no demuestra por si solo limites de funcion ni ejecucion y puede interpretar datos como instrucciones.

En los auxiliares examinados de FE y SE, XADD devuelve EAX y no cumple el criterio de resultado descartado. Los bucles CMPXCHG de intercambio revisados escriben EDX; no calculan simplemente valor anterior + constante. Los cinco sitios inline de Me comprueban un intercambio condicional y devuelven exito; no son incrementos atomicos. Los CMPXCHG8B encontrados requieren estudiar una operacion de 64 bits/estructura completa; una suma de 32 bits no la sustituye. No se justifico una conversion nueva de esos sitios a LOCK INC/DEC/ADD.

Se conservaron las secuencias BSWAP compatibles ya existentes en TCPIP.SYS: PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Mantienen las banderas y usan un trampolin porque no caben en los dos bytes de BSWAP. No se anadio otro manejador de excepciones. Las DLL de modo usuario se mantienen como estaban; KERNEL32.DLL es modo usuario y no recibe CLI.

## Validacion y alcance

- 13824 comparaciones de semantica entre bloques originales y sustitutos, con valores limite y aleatorios, ambos estados de IF, banderas, registros, memoria y accesos no alineados en el caso directo de TCPIP.
- 320 comparaciones leyendo los binarios nuevos y ejecutando sus entradas y selectores reales, con AC/ID y CPUID modelados.
- 384 comparaciones con un modelo de interrupcion normal que suma 7 al mismo contador, antes/despues de la actualizacion atomica y con IF habilitado/deshabilitado.
- Total: 14528 comparaciones satisfactorias. Los detalles estan en los JSON y el codigo reproducible.

Unicorn se usa como comprobador de semantica, no como prueba de un procesador 386 real. Las pruebas de interrupcion son un modelo de intercalacion en limites de instrucciones. Falta probar el arranque, red y carga real de Windows en 86Box. No se probaron SMP, NMI, DMA, fallos de pagina ni desenrollado de excepciones. Estos resultados no hacen seguro usar CLI en modo usuario ni generalizar las sustituciones a cualquier CMPXCHG/XADD.

## Archivos y reproduccion

Las copias son `me/TCPIP.SYS` y `me/NTKERN.VXD`. No se instalaron en un invitado ni se integraron en las ISO. Sus hashes estan en build-report.json y SHA256SUMS.txt. La revision anterior v2 sigue siendo el medio disponible para instalar.

Desde PowerShell, usando el mismo espacio de trabajo y sus dependencias:

```powershell
python .\build-lab.py --out C:\Users\user\Downloads\386-direct-kernel-lab
python .\finish-lab.py
```

Los offsets pertenecen solo a los archivos identificados por los hashes de entrada. No aplicar a otra version por coincidencia de nombre. El primer script comprueba bytes y hashes antes de construir; el segundo agrega pruebas y documentacion. El ZIP se crea fuera de la carpeta de salida.

Referencia de arquitectura: [manuales de Intel, volumen 2 para ADD, XADD, INC, DEC, BSWAP y CMPXCHG; volumen 3 para privilegios e interrupciones](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). La clasificacion de sitios y los resultados de pruebas proceden de los archivos locales listados en los informes.
