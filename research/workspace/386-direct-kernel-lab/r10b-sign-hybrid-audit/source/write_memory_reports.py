from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent
analysis=json.loads((O/'memory-differential-analysis.json').read_text())
history=analysis['dlc-modified']['target_events'][0]['PTE_history']
hist='\n'.join(f"| {r['serial']} | `{r['old']}` → `{r['new']}` | {r['role']} | `{r['previous_instruction']}` |" for r in history)
es=f'''# R10b: investigación diferencial de XBTS, #PF y fastload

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
{hist}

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
'''
en=f'''# R10b: differential investigation of XBTS, #PF and fastload

The read fault at `801EAFF0h` is an NE-loader copy whose source lies outside DIBENG R3's declared fastload area. The same signature occurs on Am386 DX-40 and Cx486DLC. No PTE was artificially repaired and no exception was suppressed. A later initialization defect remains separate; no ISO has been promoted.

## Reproduction and first relevant divergence

Private hidden 86Box 7.0 interpreter runs use ASUS ISA-386C, 32 MB, Cirrus GD5422 ISA and the same seed installation. Per-run images contain unique test signatures. This is the earlier partial strict FE installation with an R3 DIBENG overlay, not a claimed complete R6e installation. There is no installed SE disk.

Stock DIBENG/Cx486DLC/Cirrus recovers all 123 observed copy faults and completes eight workloads at 640×480×8 with no API errors. R3/Cx486DLC recovers 70/71; R3/Am386/Cirrus recovers 72/73 and also produces an independently observed fatal exception. Am386/VGA completes eight phases at 4 bpp, with eight errors in the unsupported 16-bpp DIB phase; its different allocation layout does not make an out-of-buffer read valid.

The first 70 Cirrus/Cx486DLC copy-fault signatures match in CS/base/IP/CR2/CR3/error and recover. Next, stock faults recoverably on a destination write while R3 faults on an invalid source read. These are loader-copy PF records, not an exhaustive trace of every system instruction or page fault.

## Instruction and source provenance

Stock KRNL386.EXE segment 1:14F9 is `F3 66 A5`, REP MOVSD, at `013F:14F9` with CS.base=87A0h, limit=D1FFh, linear IP=9C99h. Operand size is 32; address size is 16. AX=E51Ch, CX=3947h, ESI=1A000000h, EDI=0: **SI=0** supplies the offset. DS.base=801EAFF0h; ES.base=80181000h.

The loader reads segment 5 sector 3183h and NE:32h=4. `0147:1588/158A` shifts BX/DX four times, obtaining 00031830h. `0147:158E/1591` subtracts 620h, producing 31210h for the far call to `013F:52DB`. `013F:14E4` loads DS; 14E6 already observes its invalid base; 14EC/14EE clear SI/DI.

Three independent 64-byte windows match DIBENG's file fastload contents at buffer base 801B9DE0h. The declared buffer is `[801B9DE0h,801DA760h)`. Base plus `(31830h−620h)` is exactly 801EAFF0h, **10890h beyond its end**. The intended object is DIBENG's fastload buffer; the referenced page is outside it. A separate resident owner is not invented from software bits in an absent PTE. The first dword occupies 801EAFF0h..801EAFF3h and does not cross 801EB000h.

## Full paging entries and lifetime

CR2=801EAFF0h, CR3=006B7000h, PF error=4 (user/read/not-present). Physical PDE 006B7800h contains **0101D267h**; physical PTE 0101D7A8h contains **0006A000h**. Both remain identical at handler entry, the observed later path and final capture; neighboring E9/EB entries are also 0006A000h. With P=0, remaining bits are software-owned, not evidence of a physical frame. [Intel paging reference](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s05_02.htm).

| Serial | Full entry transition | Role | Previously observed instruction |
|---:|---|---:|---|
{hist}

Role 1 means the active PDE selects the expected table page; role 0 is untyped RAM evidence. These transitions span two boot epochs. A previous boot's present allocation is not the current owner. In the failing boot, bulk initialization at C024A52C writes 0006A000h and no subsequent present transition occurs in this cell before or during the fault. The paging-disabled RAM clear is not called a Windows unmap. A/D-only transitions are distinguished from software writes; REP attribution can cover multiple cells.

## Windows handler decision

IDT[14] DWORDs `00281408 C0008E00` select `0028:C0001408`. The entry frame preserves error 4, IP14F9h, CS013Fh, EFLAGS, SP and SS. Dispatch reaches C0009718 (read CR2) and C000635A. C00063A5 reads the PTE through FFA007A8h; 63A7 masks A01h; 63AD compares 200h; 63B3 exits because the result is zero. C0009746 reads 0006A000h again; 974B skips the 800h route; 979F/97A5 repeat the A01h/200h check. A chained callback at C00535B8 tests mask47h, does not obtain 5, and returns CF=1 at C00535EE. No allocation/backing read/present PTE is observed for this source and the copy never resumes.

The stock destination-write control begins with PTE00EE0206h. Masking produces 200h; recovery installs 00225227h through `C0006844: MOV [EDX],EAX`, and the original instruction resumes after 558 instructions. This is successful paging, not a Windows failure. Terminal traces retain 8192 instructions and explicitly record their total/truncation; they do not claim to cover every later disk operation.

## Intentional XBTS probe

[Geoff Chappell](https://geoffchappell.com/studies/windows/km/cpu/precpuid.htm) describes this historical stepping test. Actual Am386 execution at 06DD:118A uses 0FA6CA with EAX=F0000000h, ECX=FF00h, EDX=0. Windows' handler at 06DD:11AA adds3 to saved IP, resumes118Dh, preserves those registers and returns AX00B1h. The caller accepts it and proceeds to the historical MUL diagnostic, which is preserved.

All four size combinations of this build's 386_0f and 486_0f opcode tables mark A6 ILLEGAL; the isolated USE16 ROM confirms #UD on both CPU models. Actual Cx486DLC Windows execution takes the earlier AC branch and skips the probe. XBTS was neither emulated nor replaced. Raw lazy interpreter flags are not treated as canonical flags; executed PCs establish the branches.

## Harness correction

The old controller queried a linear address under the current process/CR3 and could miss a live mailbox. Fifteen legacy wait results are additively reclassified invalid/pending in instrumentation-reclassification.json; independent guest exception witnesses remain valid. Discovery now reads physical RAM, checks a unique128-bit execution ID, a guest-written runtime seal and heartbeat progress, and requires exactly one live candidate. Discovery performs zero RAM writes. VirtualLock returned1 in the successful controls.

Eleven controller regressions cover CR3/process changes, residual images, passive file data, frozen mailboxes, ambiguity, wrong phases, frame reuse and heartbeat wrap. They are controller regressions, not eleven complete Windows trials. Real stock-Cirrus and VGA runs completed eight workloads. IDs cannot be reused for another execution; discovery errors and timeouts remain pending rather than OS failures.

## Evidence

Full contexts, entries, physical changes and handler histories are preserved in memory-differential-analysis.json, memory-differential/*/PF-events.json, PTE-changes.jsonl.gz and memory-pointer/*/*history.jsonl.gz. FASTLOAD-EN.md documents reconstruction, byte comparisons, the gated constructor, cross-system audit and remaining limits. ISO files, strict disks and NT projects remain unchanged.
'''
for name,text in [('MEMORY-ES.md',es),('MEMORY-EN.md',en)]:
    (O/name).write_text(text,encoding='utf-8')
print('Wrote bilingual differential-memory reports',flush=True)
