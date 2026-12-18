Actualización: véase [la auditoría final de recetas](SUPEROPT-ES.md) para la comparación corregida, los conteos de ejecución y los límites actuales de integración. La auditoría NE con procedencia corregida está en [este informe](NE-fastload-project-audit-classified.json).

El texto siguiente conserva etapas históricas de la investigación; las notas de pruebas pendientes de esas etapas no sustituyen el estado final enlazado. La igualdad posterior a fixups se refiere a la longitud común original de los segmentos comparados, no a todos los auxiliares añadidos.

# R10b: investigación diferencial de XBTS, #PF y fastload

La excepción de lectura en `801EAFF0h` se debe a una copia del cargador NE cuyo origen queda fuera del área fastload declarada de DIBENG R3. La misma firma se reproduce en Am386 DX-40 y Cx486DLC. No se reparó artificialmente ninguna PTE ni se suprimió una excepción. El problema posterior de inicialización sigue separado y no se ha promovido una ISO.

## Reproducción y alcance

Pruebas privadas ocultas con 86Box 7.0, intérprete, ASUS ISA-386C, 32 MB, Cirrus GD5422 ISA y el mismo disco semilla. Las imágenes por ejecución tienen una firma única; no son los discos estrictos. La semilla es la instalación FE parcial estricta anterior con DIBENG R3 superpuesto; no se presenta como una instalación completa de R6e. No hay disco instalado de SE.

| Variante | CPU / vídeo | PF de copia observados | Reanudados en el mismo contexto | Carga gráfica |
|---|---|---:|---:|---|
| DIBENG original | Cx486DLC / Cirrus | 123 | 123 | 8 fases, 0 errores de API; 640×480×8 |
| DIBENG R3 | Cx486DLC / Cirrus | 71 | 70 | Excepción observada |
| DIBENG R3 | Am386 / Cirrus | 73 | 72 | Excepción observada |
| DIBENG R3 | Am386 / VGA | 73 | 73 | 8 fases; 4 bpp; 8 errores en la fase DIB de 16 bpp |

Las primeras 70 firmas de fallo de copia del control Cirrus/Cx486DLC coinciden en CS, base, IP, CR2, CR3 y código de error y se recuperan. La divergencia siguiente es una escritura recuperable al destino en el original frente a la lectura inválida del origen en R3. Este es un registro de los PF de la rutina de copia, no una traza exhaustiva de cada instrucción ni de todos los PF del sistema. Que VGA termine no demuestra que una lectura fuera del búfer sea válida: su ubicación y ocupación de memoria cambian.

## Instrucción, puntero y propietario

`013F:14F9`, CS.base=`000087A0h`, límite=`0000D1FFh`, USE16; lineal=`00009C99h`. Bytes `F3 66 A5`: `REP MOVSD`, operandos de 32 bits y direcciones de 16 bits. Coincide con KRNL386.EXE original, segmento 1:14F9. AX=`E51Ch`, CX=`3947h`, ESI=`1A000000h`, EDI=0: la dirección usa **SI=0**, no el ESI completo. DS.base=`801EAFF0h`, ES.base=`80181000h`.

La traza de origen confirma que el cargador lee el sector `3183h` del segmento 5 y NE:32h=4; en `0147:1588/158A` ejecuta cuatro iteraciones SHL BX/RCL DX y obtiene `00031830h`. En `0147:158E/1591` resta `00000620h`, produciendo `00031210h`, y entrega ese desplazamiento a `013F:52DB`. `013F:14E4` carga DS con el selector de origen; `14E6` muestra ya su base `801EAFF0h`; `14EC/14EE` ponen SI/DI a cero.

Tres ventanas independientes de 64 bytes en offsets 0, 100h y 7020h confirman el búfer de DIBENG en `801B9DE0h`. Su rango declarado es `[801B9DE0h,801DA760h)`. La suma `801B9DE0h + (31830h−620h)` produce exactamente `801EAFF0h`, **10890h bytes después del final**. El propietario del búfer pretendido es la carga rápida de DIBENG; la página erróneamente referenciada no forma parte de ese búfer. No se asigna un propietario residente a partir de los bits software de una PTE no presente.

La primera lectura abarca `801EAFF0h..801EAFF3h`: no cruza `801EB000h`. Esa frontera no explica el primer fallo.

## Tablas y vida de la PTE

| Campo | Antes / entrada de #PF | Tras la ruta observada / captura final |
|---|---|---|
| CR2 | `801EAFF0` | La PTE se sigue consultando con el CR3 de origen |
| CR3 | `006B7000` | `006B7000` |
| Error | `00000004` — usuario, lectura, no presente | No se reanuda la copia |
| PDE física | `006B7800` | Igual |
| PDE completa | `0101D267` | `0101D267` |
| PTE física | `0101D7A8` | Igual |
| PTE completa | `0006A000` | `0006A000` |
| PTE vecinas E9 / EB | `0006A000` / `0006A000` | Iguales |

Con P=0, los demás bits están disponibles para el sistema operativo: `0006A000h` **no** acredita un marco físico en `0006A000h`. [Intel, traducción de páginas](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s05_02.htm).

El observador físico vio estas transiciones. Rol 1 exige que la PDE activa apunte a la página de tablas esperada; rol 0 es RAM sin esa calificación. El reinicio separa dos épocas: la asignación del primer arranque no es el propietario del segundo.

| Serial | Entrada completa | Rol | Instrucción anterior observada |
|---:|---|---:|---|
| 230422470 | `00000000` → `0006A000` | 1 | `0028:C024A52C f3ab rep stosd dword ptr es:[edi], eax` |
| 251932971 | `0006A000` → `00FB9206` | 1 | `0028:C02405EE 8902 mov dword ptr [edx], eax` |
| 251961671 | `00FB9206` → `00367227` | 1 | `0028:C0006844 8902 mov dword ptr [edx], eax` |
| 251962218 | `00367227` → `00367267` | 1 | `013F:000015BA f3ab rep stosw word ptr es:[di], ax` |
| 289661533 | `00367267` → `00000000` | 0 | `0030:0000A9EC f3ab rep stosw word ptr es:[di], ax` |
| 440942962 | `00000000` → `0006A000` | 1 | `0028:C024A52C f3ab rep stosd dword ptr es:[edi], eax` |

En el arranque que falla, la inicialización masiva `C024A52C: REP STOSD` escribe `0006A000h` y no se observa una transición posterior a presente en esa celda antes del fallo ni durante su tratamiento. El borrado con paginación desactivada del arranque previo no se clasifica como una invalidación de Windows. Los cambios A/D se distinguen de las escrituras software; la instrucción anterior de una operación REP puede cubrir varias celdas.

## Decisión del manejador

IDT[14] contiene DWORDs `00281408 C0008E00`: entrada `0028:C0001408`. El marco de error conserva `4,14F9h,013Fh,EFLAGS,SP,SS`. El despacho llega a `C0009718`, que lee CR2, y a `C000635A`.

En `C00063A5` se lee la PTE a través de `FFA007A8h`; `C00063A7` aplica máscara `A01h`, `63AD` compara con `200h`, y `63B3` toma la salida porque el resultado es cero. `C0009746` vuelve a leer `0006A000h`; `974B` no toma la ruta del bit 800h; `979F/97A5` repiten el examen A01h/200h. La devolución a la cadena en `C00535B8` examina `47h`, no obtiene 5 y retorna CF=1 (`C00535EE`). No se observa asignación, lectura de respaldo ni una PTE presente para este origen; la copia no se reanuda.

Como control, la escritura original a `80181000h` parte de PTE `00EE0206h`. Su máscara produce `200h`; se toma la ruta de recuperación y `C0006844: MOV [EDX],EAX` instala `00225227h`. La copia se reanuda en 558 instrucciones. No se considera un fallo de Windows: es paginación recuperada. Las trazas terminales retienen 8192 instrucciones y declaran el total y el truncamiento; no se afirma que documenten toda la actividad posterior de disco.

## XBTS: excepción deliberada conservada

La secuencia histórica descrita por [Geoff Chappell](https://geoffchappell.com/studies/windows/km/cpu/precpuid.htm) utiliza XBTS para distinguir steppings iniciales. La captura real del Am386 muestra `06DD:118A`, `0F A6 CA`, EAX=`F0000000h`, ECX=`FF00h`, EDX=0. El manejador propio en `06DD:11AA` suma 3 al IP guardado y vuelve a `118Dh`, sin cambiar esos registros. La rama devuelve AX=`00B1h`; el llamador acepta el resultado y continúa a la prueba histórica de MUL, que se conserva.

En esta compilación, las cuatro combinaciones de tamaño de las tablas 386_0f y 486_0f marcan A6 como ILLEGAL. La ROM USE16 independiente confirma #UD en ambos modelos. El Cx486DLC no ejecuta el sondeo de Windows: toma antes la rama por AC y lo omite. No se implementó XBTS ni se sustituyó la excepción de Windows. Los flags crudos del intérprete son lazy; las ramas se acreditan mediante los PCs efectivamente ejecutados.

## Instrumental y resultados inválidos

El localizador anterior consultaba una dirección lineal bajo el proceso/CR3 activo y podía omitir el buzón real. `instrumentation-reclassification.json` conserva 15 registros y reclasifica esas esperas como inválidas o pendientes, sin borrar pantallas o excepciones independientes. El localizador actual busca RAM física, valida una firma de 128 bits por ejecución, sello escrito por el invitado y avance de heartbeat; exige una única instancia viva y no escribe desafíos de descubrimiento. VirtualLock devolvió 1 en los controles completados.

Once regresiones cubren cambios de CR3/proceso, copias residuales, imagen pasiva de archivo, buzones congelados, ambigüedad, fase incorrecta, reutilización de marco y wrap del contador. Son regresiones del controlador; no se presentan como once ensayos de Windows completos. Los controles reales completaron ocho fases en Cirrus original y VGA. Las firmas impiden reutilizar una ejecución; cualquier error de localización o timeout queda pendiente, no como fallo del SO.

## Evidencia y continuación

Los registros completos están en `memory-differential-analysis.json`, `memory-differential/*/PF-events.json`, `PTE-changes.jsonl.gz`, las trazas del manejador y `memory-pointer/*/*history.jsonl.gz`. El informe separado `FASTLOAD-ES.md` contiene la reconstrucción, comparación de bytes, constructor, auditoría entre sistemas y las limitaciones restantes. No se modificaron ISO, discos estrictos ni proyectos NT.
